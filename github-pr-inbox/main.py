"""QwenPaw public SDK entry point."""
import asyncio
from collections import defaultdict
from datetime import datetime, timezone
from time import time

import httpx
from qwenpaw.plugins import PluginContext
from qwenpaw.plugins.apps import AppContext, HttpRequest, HttpResponse, PawApp
from qwenpaw.plugins.tools import ToolContext, ToolResult, ToolSpec

from .inbox import GitHubError, fetch_inbox, login, report, update
from .workbench import Workbench


class Plugin:
    def __init__(self):
        self.locks = defaultdict(asyncio.Lock)
        self.app = PawApp("尺素", app_id="github-pr-inbox")
        self.app.route("/inbox", methods=("POST",), max_body_bytes=2048)(self.http_inbox)
        self.workbench = Workbench(self.locks)
        self.workbench.register(self.app)

    async def scan(self, call, args):
        if not isinstance(args, dict) or set(args) - {"username", "action"}:
            return 400, {"error": "invalid_request"}
        action = args.get("action", "refresh")
        if action not in ("refresh", "cached", "mark_all_read"):
            return 400, {"error": "invalid_action"}
        try:
            username = login(args.get("username"))
        except ValueError:
            return 400, {"error": "invalid_username"}

        def snapshot(state, error=None):
            visible = state.get("observed", {})
            return dict(username=username, rows=visible,
                        unread={k: v for k, v in state.get("unread", {}).items() if k in visible},
                        warnings=state.get("warnings", []),
                        total=state.get("total", 0), last_scan=state.get("last_scan"),
                        retry_at=state.get("retry_at"), error=error)

        store = f"inbox-{username}.json"
        async with self.locks[call.workspace_id]:
            call.check_cancelled()
            state = await call.storage.aread_json(store, {}) or {}
            if action == "mark_all_read":
                if state.get("unread"):
                    state["unread"] = {}
                    await call.storage.awrite_json(store, state)
                return 200, snapshot(state)
            if action == "cached":
                return 200, snapshot(state)
            if self.workbench.cooldown > time()*1000:
                state["retry_at"] = self.workbench.cooldown / 1000
                return 429, snapshot(state, "rate_limited")
            if state.get("retry_at") and state["retry_at"] > time():
                return 429, snapshot(state, "rate_limited")

            async def limited(retry_at):
                if retry_at is not None:
                    call.check_cancelled()
                    state["retry_at"] = retry_at
                    self.workbench.cooldown=max(self.workbench.cooldown,retry_at*1000)
                    await call.storage.awrite_json(store, state)
                return 429, snapshot(state, "rate_limited")

            try:
                async with asyncio.timeout(45):
                    async with httpx.AsyncClient(
                        headers={"Accept": "application/vnd.github+json", "User-Agent": "qwenpaw-github-pr-inbox"},
                        timeout=httpx.Timeout(7), follow_redirects=False,
                    ) as client:
                        rows, warnings, total, retry_at, unverified = await fetch_inbox(client, username)
            except (GitHubError, TimeoutError) as exc:
                reason = exc.kind if isinstance(exc, GitHubError) else "timeout"
                if reason == "rate_limited":
                    return await limited(exc.retry_at)
                return 503, snapshot(state, reason)
            call.check_cancelled()
            if not rows and ("partial" in warnings or "rate_limited" in warnings):
                if "rate_limited" in warnings:
                    return await limited(retry_at)
                return 503, snapshot(state, "partial")
            state = update(state, rows, unverified)
            state.update(warnings=sorted(warnings), total=total, retry_at=retry_at)
            await call.storage.awrite_json(store, state)
            return 200, snapshot(state)

    async def http_inbox(self, call: AppContext, request: HttpRequest):
        try:
            args = request.json()
        except (ValueError, UnicodeError):
            args = None
        status, data = await self.scan(call, args)
        return HttpResponse(data, status=status, headers={"Cache-Control": "no-store"})

    async def inbox(self, call: ToolContext, args: dict) -> ToolResult:
        status, data = await self.scan(call, args)
        if status != 200:
            retry_at = data.get("retry_at")
            eta = (f" Retry after {datetime.fromtimestamp(retry_at, timezone.utc).isoformat()}."
                   if retry_at and retry_at > time() else "")
            return ToolResult.text(
                f"GitHub refresh did not complete ({data['error']}). Cached state and unread changes were kept.{eta}",
                is_error=True)
        if args.get("action") == "mark_all_read":
            return ToolResult.text(f"Marked @{data['username']}'s inbox as read in this workspace.")
        if not data.get("last_scan"):
            return ToolResult.text("No cached scan yet. Run refresh once.")
        output = report(data["username"], data["rows"], data["warnings"], data["total"], data)
        if args.get("action") == "cached":
            output = "Cached snapshot; not live. " + data["last_scan"] + "\n\n" + output
        return ToolResult.text(output)

    def register(self, context: PluginContext):
        self.app.register(context)
        context.register_tool(ToolSpec(
            name="github_pr_inbox",
            description=("Read public open PRs authored by a GitHub user across repositories. "
                         "Return current observed CI, conflicts, ClawSweeper freshness, and unread changes. "
                         "No GitHub writes. Use cached when the user does not request a network refresh."),
            input_schema={"type": "object", "properties": {
                "username": {"type": "string", "minLength": 1, "maxLength": 39},
                "action": {"type": "string", "enum": ["refresh", "cached", "mark_all_read"]},
            }, "required": ["username"], "additionalProperties": False},
            handler=self.inbox, enabled=True, timeout=55,
        ))


plugin = Plugin()
