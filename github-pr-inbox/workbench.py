"""QwenPaw's scoped host adapter for the vendored Silkletter 1.0 core.

The only fixed executable is the bundled bridge launched with Node 22+; it
accepts typed operations, never commands. HTTP stays in the host's httpx client.
"""
import asyncio
from contextlib import suppress
import json
import os
import re
import shutil
import uuid
from pathlib import Path
from time import time
from urllib.parse import urlsplit
from datetime import datetime, timezone

import httpx
from qwenpaw.plugins.apps import HttpResponse
from .inbox import login, pr_key, SHA

ROOT = Path(__file__).resolve().parent / "workbench"
KEYS = {"dsh-github-pr-report:inbox:v1": 3_000_000,
        "dsh-github-pr-report:workbench:v1": 2_000_000,
        "dsh-github-pr-report:workbench:language:v1": 2}
CACHE = "silkletter-workbench-v1.json"


def response(data, status=200):
    return HttpResponse(data, status=status, headers={"Cache-Control": "no-store"})


def millis():
    return int(time() * 1000)


def safe_int(n):
    return type(n) is int and 0 < n < 2**53


def valid_target(body):
    try:
        pr_key(body.get("repo"), body.get("number"))
        return True
    except ValueError:
        return False


def valid_operation(op, body):
    if not isinstance(body, dict): return False
    if op in ("scan", "legacy"):
        login(body.get("login")); return set(body) == {"login"}
    if op == "weekly":
        login(body.get("login")); return set(body) <= {"login", "end"}
    if op == "repositories":
        a = body.get("action")
        if a == "local": return set(body) == {"action"}
        login(body.get("login"))
        return (a == "list" and set(body) == {"action", "login"}) or (a == "compare" and set(body) == {"action", "login", "repo"} and isinstance(body.get("repo"), str) and re.fullmatch(r"[a-zA-Z0-9_.-]{1,100}", body["repo"]) is not None and body["repo"] not in (".", ".."))
    if op == "ci":
        if not valid_target(body): return False
        a = body.get("action")
        return (a == "summary" and set(body) == {"action", "repo", "number"}) or (a == "jobs" and set(body) == {"action", "repo", "number", "runId", "head"} and safe_int(body.get("runId")) and isinstance(body.get("head"), str) and SHA.fullmatch(body["head"]) is not None)
    return False


def configured_roots(call):
    # Remote console users must never inherit the host owner's local Git roots.
    if not (os.environ.get("QWENPAW_CHISU_LOCAL_USER") and os.environ.get("QWENPAW_CHISU_LOCAL_WORKSPACE")
            and call.user_id == os.environ["QWENPAW_CHISU_LOCAL_USER"]
            and call.workspace_id == os.environ["QWENPAW_CHISU_LOCAL_WORKSPACE"]):
        return []
    try: roots = json.loads(os.environ.get("QWENPAW_CHISU_REPOSITORIES", "[]"))
    except ValueError: return []
    return list(dict.fromkeys(p for p in roots if isinstance(p, str) and os.path.isabs(p) and "\0" not in p))[:12] if isinstance(roots,list) else []


async def run_core(op, body, cooldown, roots, call, client_factory=None):
    client_factory = client_factory or httpx.AsyncClient
    node = shutil.which("node")
    if not node: return 503, {"error": "Silkletter workbench requires Node.js 22+ on the QwenPaw host."}, cooldown
    env = {k: os.environ[k] for k in ("PATH", "HOME", "LANG", "LC_ALL", "SystemRoot", "WINDIR", "USERPROFILE") if k in os.environ}
    # No inherited GitHub/LLM/API credential variables or NODE_OPTIONS.
    proc = await asyncio.create_subprocess_exec(node, str(ROOT / "bridge.mjs"), cwd=ROOT, env=env,
                  stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.DEVNULL, limit=8_500_000)
    async def send(msg):
        proc.stdin.write((json.dumps(msg, ensure_ascii=False, separators=(",", ":"))+"\n").encode())
        await proc.stdin.drain()
    try:
        await send({"op":op,"body":body,"cooldownUntil":cooldown,"roots":roots})
        async with asyncio.timeout(95), client_factory(headers={"Accept":"application/vnd.github+json","User-Agent":"qwenpaw-silkletter"},timeout=httpx.Timeout(12),follow_redirects=False) as client:
            for _ in range(350):
                call.check_cancelled()
                line=await proc.stdout.readline()
                if not line:break
                item=json.loads(line)
                if item.get("kind")=="result":
                    return item["status"], item["data"], max(cooldown, item.get("cooldown",0))
                if item.get("kind")!="get" or not safe_int(item.get("id")):break
                url=item.get("url",""); parts=urlsplit(url)
                if (parts.scheme!="https" or parts.netloc!="api.github.com" or not parts.path.startswith(("/repos/","/users/","/search/")) or parts.fragment):
                    await send({"id":item["id"],"error":True});continue
                try:
                    async with client.stream("GET", url) as r:
                        data=bytearray()
                        async for chunk in r.aiter_bytes():
                            data.extend(chunk)
                            if len(data)>2_000_000: raise ValueError("response too large")
                        headers={k:r.headers[k] for k in ("retry-after","x-ratelimit-reset","x-ratelimit-remaining") if k in r.headers}
                        await send({"id":item["id"],"status":r.status_code,"headers":headers,"text":data.decode("utf-8",errors="replace")})
                except (httpx.HTTPError,ValueError,UnicodeError): await send({"id":item["id"],"error":True})
            return 503,{"error":"Workbench runtime unavailable"},cooldown
    except (TimeoutError, ValueError, BrokenPipeError, ConnectionResetError):
        return 503,{"error":"Workbench request did not complete; saved data retained"},cooldown
    finally:
        if proc.returncode is None:
            with suppress(ProcessLookupError): proc.kill()
        await proc.wait()


class Workbench:
    def __init__(self, locks):
        self.locks=locks
        self.cooldown=0
        self.network=asyncio.Lock()

    def register(self,app):
        app.route("/workbench", methods=("POST",), max_body_bytes=2048)(self.handle)
        app.route("/workbench/cache", methods=("POST",), max_body_bytes=8_500_000)(self.cache)

    async def cache(self,call,request):
        try: args=request.json()
        except (ValueError,UnicodeError):return response({"error":"Invalid cache request"},400)
        if not isinstance(args,dict):return response({"error":"Invalid cache request"},400)
        async with self.locks[call.workspace_id]:
            call.check_cancelled()
            state=await call.storage.aread_json(CACHE,{}) or {}
            if args=={"action":"read"}:
                if not state.get("scope"):
                    state={"scope":uuid.uuid4().hex,"revision":0,"items":{}}
                    await call.storage.awrite_json(CACHE,state)
                # Restore verified retry deadline from isolated persisted views.
                for key in ["dsh-github-pr-report:inbox:v1","dsh-github-pr-report:workbench:v1"]:
                    try:
                        retry=json.loads(state.get("items",{}).get(key,"{}")).get("retryAt",0)
                        if type(retry) in (int,float) and millis()<retry<=millis()+7*86400*1000:self.cooldown=max(self.cooldown,retry)
                    except (ValueError,TypeError,AttributeError):pass
                return response(state)
            if set(args)!={"action","scope","revision","key","value"} or args.get("action")!="write" or args.get("key") not in KEYS or not isinstance(args.get("value"),str):return response({"error":"Invalid cache write"},400)
            if args["scope"]!=state.get("scope") or args["revision"]!=state.get("revision"):
                return response({"error":"Cache changed; reopen workbench"},409)
            k,v=args["key"],args["value"]
            if len(v.encode("utf-16-le"))//2>KEYS[k]:return response({"error":"Cache size limit"},413)
            if KEYS[k]==2:
                if v not in ("zh","en"):return response({"error":"Invalid language"},400)
            else:
                try: parsed=json.loads(v)
                except ValueError:return response({"error":"Invalid cache JSON"},400)
                if not isinstance(parsed,dict) or parsed.get("version",1)!=1:return response({"error":"Invalid cache version"},400)
            state["items"][k]=v;state["revision"]+=1
            call.check_cancelled();await call.storage.awrite_json(CACHE,state)
            return response({"revision":state["revision"]})

    async def handle(self,call,request):
        try:
            args=request.json()
            if not isinstance(args,dict) or set(args)!={"op","body"} or not valid_operation(args["op"],args["body"]): raise ValueError()
        except (ValueError,KeyError,UnicodeError):return response({"error":"Invalid workbench request"},400)
        op,body=args["op"],args["body"]
        if op=="legacy":
            user=login(body["login"])
            async with self.locks[call.workspace_id]:
                state=await call.storage.aread_json(f"inbox-{user}.json",{}) or {}
            # Existing v0.2.x read-only data; never claim old evidence is current.
            return response({"login":user,"legacy":state})
        local=op=="repositories" and body.get("action")=="local"
        if not local and isinstance(body.get("login"),str):
            async with self.locks[call.workspace_id]:
                old=await call.storage.aread_json(f"inbox-{login(body['login'])}.json",{}) or {}
            retry=old.get("retry_at")
            if type(retry) in (int,float) and millis()<retry*1000<=millis()+7*86400*1000:self.cooldown=max(self.cooldown,retry*1000)
        if not local and self.cooldown>millis(): return response({"error":"GitHub API cooldown","retryAt":self.cooldown},429)
        if self.network.locked():return response({"error":"Another module is checking"},409)
        async with self.network:
            call.check_cancelled()
            status,data,self.cooldown=await run_core(op,body,self.cooldown,configured_roots(call) if local else [],call)
        if op=="scan" and status==200:
            async with self.locks[call.workspace_id]:
                data["legacy"]=await call.storage.aread_json(f"inbox-{login(body['login'])}.json",{}) or {}
        return response(data,status)
