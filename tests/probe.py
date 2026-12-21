"""Host-adapter acceptance with a deterministic GitHub transport; no model or API key."""
import asyncio
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import httpx
from qwenpaw.plugins.testing import PluginTestHost

PLUGIN = Path(__file__).resolve().parents[1] / "github-pr-inbox"
NAME = "github_pr_inbox"
H = "a" * 40
OLD = "b" * 40


async def acceptance(root):
    phase = "baseline"
    calls = 0

    def route(request):
        nonlocal calls
        calls += 1
        assert request.method == "GET"
        assert request.url.host == "api.github.com"
        assert "authorization" not in request.headers
        path = request.url.path
        if phase == "timed-limit":
            return httpx.Response(429, headers={"retry-after": "90"})
        if phase == "limited":
            return httpx.Response(403, headers={"x-ratelimit-remaining":"0"})
        if path == "/search/issues":
            return httpx.Response(200, json={"total_count":1,"items":[{"number":1,
                "repository_url":"https://api.github.com/repos/openclaw/openclaw"}]})
        if "/pulls/" in path:
            return httpx.Response(200, json={"state":"open","head":{"sha":OLD if phase == "new-head" else H},"mergeable":True})
        if path.endswith("/actions/runs"):
            if phase in {"partial", "new-head"}:
                return httpx.Response(503)
            return httpx.Response(200, json={"total_count":2,"workflow_runs":[
                {"id":2,"name":"CI","head_sha":H,"event":"pull_request","status":"completed",
                 "conclusion":"action_required" if phase=="baseline" else "failure"},
                {"id":3,"name":"check-nix","head_sha":H,"event":"pull_request","status":"completed",
                 "conclusion":"success"}]})
        if path.endswith("/comments"):
            body = "**Reviewed head:** `" + H + "`"
            if phase != "baseline":
                body = f"<!-- clawsweeper-review-status:stale item=1 reviewed_sha={OLD} current_sha={H} reason=stale_head -->"
            return httpx.Response(200, json=[
                {"id":4,"updated_at":"2026-12-01","user":{"type":"Bot","login":"clawsweeper[bot]"},"body":body},
                {"id":5,"updated_at":"2026-12-02","user":{"type":"User","login":"not-a-bot"},
                 "body":f"**Reviewed head:** `{H}`"},
            ])
        raise AssertionError(path)

    base = httpx.AsyncClient
    def client(*args, **kwargs):
        if kwargs.get("headers", {}).get("User-Agent") == "qwenpaw-github-pr-inbox":
            kwargs["transport"] = httpx.MockTransport(route)
        return base(*args, **kwargs)

    async def invoke(host, action, username="Example-User"):
        result = await host.call_tool(NAME, {"username": username, "action": action})
        return result, "\n".join(block.text for block in result.content if block.type == "text")

    async def web(host, action, username="Example-User", actor="alice", workspace="test"):
        r = await host.request("POST", "/api/github-pr-inbox/inbox",
            json={"username": username, "action": action}, user_id=actor, workspace_id=workspace)
        assert r.headers.get("cache-control") == "no-store", r
        return r.status, r.json()

    with patch.object(httpx, "AsyncClient", client):
        async with PluginTestHost(root) as host:
            await host.load(PLUGIN)
            _, text = await invoke(host,"cached")
            assert "No cached scan" in text and calls == 0, text
            _, text = await invoke(host,"refresh")
            assert "CI waiting for action" in text and "Unread changes: 0" in text, text
            assert "bot review is for current commit" in text and "/actions/runs/2" in text, text
            print("PASS 1: approval pending (not failed), exact-head review, no passive HTTP")
            phase = "failure"
            _, text = await invoke(host,"refresh")
            assert "Unread changes: 1" in text and "CI failed" in text and "bot reviewed an older commit" in text, text
            assert "#issuecomment-4" in text, text
            _, text = await invoke(host,"refresh")
            assert "Unread changes: 1" in text, text
            print("PASS 2: stale bot review, failure distinct from approval, no duplicate unread")
            phase = "limited"
            result, text = await invoke(host,"refresh")
            assert result.is_error and "rate_limited" in text, text
            _, text = await invoke(host,"cached")
            assert "Unread changes: 1" in text and "CI failed" in text, text
            _, text = await invoke(host,"cached", "other-user")
            assert "No cached scan" in text, text
        async with PluginTestHost(root) as host:
            await host.load(PLUGIN)
            _, text = await invoke(host,"cached")
            assert "Unread changes: 1" in text, text
            await invoke(host,"mark_all_read")
            _, text = await invoke(host,"cached")
            assert "Unread changes: 0" in text, text
            print("PASS 3: rate limit retained state; account isolation; host reopen and mark-read")
            phase = "baseline"
            status, data = await web(host, "cached")
            assert status == 200 and data["last_scan"] is None
            status, first = await web(host, "refresh")
            key = "openclaw/openclaw#1"
            assert status == 200 and first["rows"][key]["ci"] == "approval_required" and not first["unread"]
            for kwargs in ({"actor":"bob"}, {"username":"other-user"}, {"workspace":"other"}):
                assert (await web(host, "cached", **kwargs))[1]["last_scan"] is None
            phase = "failure"
            _, changed = await web(host, "refresh")
            assert changed["rows"][key]["ci"] == "failed"
            assert changed["rows"][key]["review"] == "stale"
            assert list(changed["unread"]) == [key]
            assert list((await web(host, "refresh"))[1]["unread"]) == [key]
            assert changed["rows"][key]["reviewed_head"] == OLD
            phase = "partial"
            _, partial = await web(host, "refresh")
            row = partial["rows"][key]
            assert row["ci"] == "unknown" and "ci" not in row["checked_at"]
            assert row["last_known"]["ci"]["value"] == "failed"
            assert partial["unread"].keys() == changed["unread"].keys()
            phase = "new-head"
            _, advanced = await web(host, "refresh")
            assert advanced["rows"][key]["head"] == OLD
            assert "ci" not in advanced["rows"][key].get("last_known", {})
            phase = "failure"
            await web(host, "refresh")
            phase = "limited"
            status, preserved = await web(host, "refresh")
            assert status == 429 and preserved["error"] == "rate_limited" and list(preserved["unread"]) == [key]
            assert (await web(host, "not-an-action"))[0] == 400
            assert (await web(host, "cached"))[1]["rows"] == preserved["rows"]
            phase = "timed-limit"
            status, timed = await web(host, "refresh")
            assert status == 429 and timed["retry_at"] > 0 and timed["rows"] == preserved["rows"]
            after_limit = calls
            assert (await web(host, "refresh")) == (429, timed)
            assert calls == after_limit
            print("PASS 5: same-head history timestamp, new-head isolation, SHA provenance and cooldown")
        async with PluginTestHost(root) as host:
            await host.load(PLUGIN)
            assert list((await web(host, "cached"))[1]["unread"]) == [key]
            assert not (await web(host, "mark_all_read"))[1]["unread"]
            print("PASS 4: real SDK app HTTP route; blank baseline, CI states, idempotent unread, 429 and user/account/workspace isolation, reopen")




async def partial_list_acceptance(root):
    """Exercise two-row refresh, cooldown and merge-base changes through the app route."""
    phase = "baseline"
    calls = 0
    key_a, key_b = "openclaw/openclaw#1", "openclaw/openclaw#2"
    base_x, base_y = "c" * 40, "d" * 40

    def route(request):
        nonlocal calls
        calls += 1
        assert request.method == "GET" and request.url.host == "api.github.com"
        assert "authorization" not in request.headers
        path = request.url.path
        if path == "/search/issues":
            return httpx.Response(200, json={"total_count":2,"items":[
                {"number":n, "title":f"Letter {n}", "repository_url":"https://api.github.com/repos/openclaw/openclaw"}
                for n in (1,2)]})
        if "/pulls/" in path:
            n = int(path.rsplit("/", 1)[-1])
            if phase == "mixed" and n == 2:
                return httpx.Response(429, headers={"Retry-After":"90"})
            if phase == "closed" and n == 2:
                return httpx.Response(200, json={"state":"closed"})
            moved = n == 1 and phase in {"base-unknown", "base-conflict", "closed"}
            return httpx.Response(200, json={"state":"open", "title":f"Letter {n}",
                "head":{"sha":H if n == 1 else OLD}, "base":{"sha":base_y if moved else base_x},
                "mergeable":None if moved and phase == "base-unknown" else not moved})
        if path.endswith("/actions/runs"):
            sha = request.url.params.get("head_sha")
            return httpx.Response(200, json={"workflow_runs":[{"id":9,"name":"CI","head_sha":sha,
                "event":"pull_request","status":"completed",
                "conclusion":"failure" if sha == OLD and phase != "baseline" else "success"}]})
        if path.endswith("/comments"):
            if phase == "base-unknown":
                return httpx.Response(503)
            return httpx.Response(200, json=[{"id":12,"user":{"type":"Bot","login":"clawsweeper[bot]"},
                "body":f"**Reviewed head:** `{H if '/issues/1/' in path else OLD}`"}])
        raise AssertionError(path)

    base = httpx.AsyncClient
    def client(*args, **kwargs):
        if kwargs.get("headers", {}).get("User-Agent") == "qwenpaw-github-pr-inbox":
            kwargs["transport"] = httpx.MockTransport(route)
        return base(*args, **kwargs)

    async def web(host, action):
        res = await host.request("POST", "/api/github-pr-inbox/inbox",
                json={"username":"example-user","action":action}, user_id="alice", workspace_id="test")
        return res.status, res.json()

    with patch.object(httpx, "AsyncClient", client):
        async with PluginTestHost(root) as host:
            await host.load(PLUGIN)
            _, start = await web(host, "refresh")
            assert start["rows"][key_a]["conflict"] == "clear" and not start["unread"]
            phase = "unread"
            _, changed = await web(host, "refresh")
            assert list(changed["unread"]) == [key_b]
            phase = "mixed"
            status, mixed = await web(host, "refresh")
            assert status == 200 and list(mixed["unread"]) == [key_b]
            row = mixed["rows"][key_b]
            assert row["listed_only"] and row["title"] == "Letter 2" and row["head"] is None
            assert all(row[field] == "unknown" for field in ("ci", "conflict", "review"))
            assert not row["checked_at"] and "last_known" not in row
            count = calls
            assert (await web(host,"refresh"))[0] == 429
            assert calls == count
            assert (await web(host,"cached"))[1]["rows"] == mixed["rows"]

        async with PluginTestHost(root / "base-change") as host:
            await host.load(PLUGIN)
            phase = "baseline"
            _, baseline = await web(host, "refresh")
            assert baseline["rows"][key_a]["checked_at"]["conflict"]
            phase = "base-unknown"
            _, pending = await web(host, "refresh")
            row = pending["rows"][key_a]
            assert row["head"] == H and row["base"] == base_y and row["conflict"] == "unknown"
            assert "conflict" not in row["last_known"] and row["last_known"]["review"]["value"] == "current"
            phase = "base-conflict"
            _, failed = await web(host, "refresh")
            assert failed["rows"][key_a]["conflict"] == "conflicting"
            assert any("merge conflict" in change for change in failed["unread"][key_a])
            phase = "closed"
            _, closed = await web(host, "refresh")
            assert key_b not in closed["rows"] and key_b not in closed["unread"]
    print("PASS 6: mixed refresh retains unverified unread card during cooldown; merge evidence follows base")


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        asyncio.run(acceptance(Path(directory)))
    with TemporaryDirectory() as directory:
        asyncio.run(partial_list_acceptance(Path(directory)))
