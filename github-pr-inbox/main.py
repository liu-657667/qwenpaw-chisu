"""QwenPaw public SDK entry point."""
import asyncio
from collections import defaultdict

import httpx
from qwenpaw.plugins import PluginContext
from qwenpaw.plugins.apps import AppContext, HttpRequest, HttpResponse, PawApp
from qwenpaw.plugins.tools import ToolContext, ToolResult, ToolSpec

from .inbox import GitHubError, fetch_inbox, login, report, update


class Plugin:
    def __init__(self):
        self.locks = defaultdict(asyncio.Lock)
        self.app = PawApp("尺素", app_id="github-pr-inbox")
        self.app.route("/inbox", methods=("POST",), max_body_bytes=2048)(self.http_inbox)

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
            return dict(username=username, rows=state.get("observed", {}),
                        unread=state.get("unread", {}), warnings=state.get("warnings", []),
                        total=state.get("total", 0), last_scan=state.get("last_scan"), error=error)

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
            try:
                async with asyncio.timeout(45):
                    async with httpx.AsyncClient(
                        headers={"Accept": "application/vnd.github+json", "User-Agent": "qwenpaw-github-pr-inbox"},
                        timeout=httpx.Timeout(7), follow_redirects=False,
                    ) as client:
                        rows, warnings, total = await fetch_inbox(client, username)
            except (GitHubError, TimeoutError) as exc:
                reason = exc.kind if isinstance(exc, GitHubError) else "timeout"
                return (429 if reason == "rate_limited" else 503), snapshot(state, reason)
            call.check_cancelled()
            if not rows and ("partial" in warnings or "rate_limited" in warnings):
                return (429 if "rate_limited" in warnings else 503), snapshot(
                    state, "rate_limited" if "rate_limited" in warnings else "partial")
            state = update(state, rows)
            state.update(observed=rows, warnings=sorted(warnings), total=total)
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
            return ToolResult.text(
                f"GitHub refresh did not complete ({data['error']}). Cached state and unread changes were kept.",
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
