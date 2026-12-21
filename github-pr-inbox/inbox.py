"""Read-only public GitHub PR status and workspace-local inbox state."""
import asyncio
import re
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from math import ceil
from time import time

USER = re.compile(r"[a-z\d](?:[a-z\d-]{0,37}[a-z\d])?", re.ASCII | re.I)
REPO = re.compile(r"[a-z\d][a-z\d-]{0,38}/[a-z\d_.-]{1,100}", re.ASCII | re.I)
SHA = re.compile(r"[a-f\d]{40}", re.ASCII)
LIMIT = 8
UNKNOWN = "unknown"
STALE = re.compile(
    r"clawsweeper-review-status:stale item=(\d+) reviewed_sha=([a-f0-9]{40}) "
    r"current_sha=([a-f0-9]{40})(?:\s|-->)"
)
REVIEWED = re.compile(r"^\*\*Reviewed head:\*\* `([a-f\d]{40})`", re.M)


def login(value):
    if not isinstance(value, str) or not USER.fullmatch(value) or "--" in value:
        raise ValueError("Enter a valid GitHub username.")
    return value.lower()


def pr_key(repo, number):
    if not isinstance(repo, str) or not REPO.fullmatch(repo):
        raise ValueError("Invalid repository.")
    if any(part in {".", ".."} for part in repo.split("/")):
        raise ValueError("Invalid repository.")
    if type(number) is not int or not 0 < number < 2**31:
        raise ValueError("Invalid PR number.")
    return f"{repo.lower()}#{number}"


def reset_time(headers, now=None):
    """Use the later applicable GitHub deadline; never invent an ETA."""
    now = time() if now is None else now
    deadlines = []
    retry = headers.get("retry-after", "")
    if retry.isascii() and retry.isdecimal() and len(retry) <= 10:
        deadlines.append(now + int(retry))
    elif retry:
        try:
            date = parsedate_to_datetime(retry)
            if date.tzinfo is not None:
                deadlines.append(date.timestamp())
        except (ValueError, TypeError, OverflowError):
            pass
    reset = headers.get("x-ratelimit-reset", "")
    if (headers.get("x-ratelimit-remaining") == "0"
            and reset.isascii() and reset.isdecimal() and len(reset) <= 11):
        deadlines.append(int(reset))
    return max((ceil(t) for t in deadlines if now < t < 253402300799), default=None)


class GitHubError(Exception):
    def __init__(self, kind, retry_at=None):
        self.kind = kind
        self.retry_at = retry_at
        super().__init__(kind)


async def read(client, path, **params):
    import httpx

    try:
        async with client.stream("GET", "https://api.github.com/" + path, params=params) as response:
            if response.status_code == 429 or (
                response.status_code == 403 and (
                    response.headers.get("x-ratelimit-remaining") == "0"
                    or "retry-after" in response.headers
                )
            ):
                raise GitHubError("rate_limited", reset_time(response.headers))
            if response.status_code != 200:
                raise GitHubError("unavailable")
            data = bytearray()
            async for chunk in response.aiter_bytes():
                data.extend(chunk)
                if len(data) > 2_000_000:
                    raise GitHubError("unavailable")
        import json
        return json.loads(data)
    except (httpx.HTTPError, ValueError):
        raise GitHubError("unavailable") from None


def ci_status(runs, head):
    eligible = [
        x for x in runs if x.get("head_sha") == head and x.get("event") == "pull_request"
        and type(x.get("id")) is int and (
            x.get("name", "").lower() == "ci"
            or re.fullmatch(r"(check|test|build|verify)([-_ ](test|tests|ci))?", x.get("name", "").lower())
        )
    ]
    primary = [x for x in eligible if x["name"].lower() == "ci"] or eligible
    latest = {}
    for run in sorted(primary, key=lambda r: r["id"], reverse=True):
        latest.setdefault(run["name"].lower(), run)
    runs = list(latest.values())
    if not runs:
        return UNKNOWN, None
    for status, match in [
        ("failed", lambda r: r.get("conclusion") in ("failure", "timed_out")),
        ("approval_required", lambda r: r.get("conclusion") == "action_required" or r.get("status") in ("waiting", "action_required")),
        ("running", lambda r: r.get("status") in ("queued", "in_progress", "pending", "requested")),
    ]:
        item = next((r for r in runs if match(r)), None)
        if item:
            return status, item["id"]
    if all(r.get("conclusion") == "success" for r in runs):
        return "passed_observed", runs[0]["id"]
    return UNKNOWN, runs[0]["id"]


def review_status(comments, head, number):
    for item in sorted(comments, key=lambda c: (c.get("updated_at", ""), c.get("id", 0)), reverse=True):
        actor = item.get("user") or {}
        if actor.get("login") != "clawsweeper[bot]" or actor.get("type") != "Bot":
            continue
        body = item.get("body") or ""
        stale = STALE.search(body)
        token = REVIEWED.search(body)
        if stale and int(stale[1]) == number and stale[3] == head and stale[2] != head:
            return "stale", item.get("id"), stale[2]
        if token:
            return ("current" if token[1] == head else "stale"), item.get("id"), token[1]
    return UNKNOWN, None, None


async def fetch_inbox(client, user):
    result = await read(client, "search/issues", q=f"author:{login(user)} is:pr is:open",
                        sort="updated", order="desc", per_page=LIMIT)
    items = result.get("items")
    total = result.get("total_count")
    if not isinstance(items, list) or type(total) is not int:
        raise GitHubError("unavailable")
    warnings = set()
    retry_at = None
    unverified = {}
    if result.get("incomplete_results") or total > LIMIT:
        warnings.add("limited_scope")
    sem = asyncio.Semaphore(3)

    async def inspect(item):
        repo_url = item.get("repository_url") or ""
        if not repo_url.startswith("https://api.github.com/repos/"):
            return None
        repo = repo_url.removeprefix("https://api.github.com/repos/")
        number = item.get("number")
        try:
            key = pr_key(repo, number)
        except ValueError:
            return None
        async with sem:
            pr = await attempt(f"repos/{repo}/pulls/{number}")
            if pr is not None and pr.get("state") == "closed":
                return None
            head = ((pr or {}).get("head") or {}).get("sha", "")
            if not pr or pr.get("state") != "open" or not isinstance(head, str) or not SHA.fullmatch(head):
                title = item.get("title")
                unverified[key] = title[:240] if isinstance(title, str) else ""
                warnings.add("partial")
                return None
            base = (pr.get("base") or {}).get("sha")
            base = base if isinstance(base, str) and SHA.fullmatch(base) else None
            conflict = "conflicting" if pr.get("mergeable") is False else "clear" if pr.get("mergeable") is True else UNKNOWN
            ci, run = UNKNOWN, None
            review, comment, reviewed_head = UNKNOWN, None, None
            checked_at = {"conflict": stamp()} if conflict != UNKNOWN else {}
            workflows = await attempt(f"repos/{repo}/actions/runs", event="pull_request", head_sha=head, per_page=25)
            if workflows:
                entries = workflows.get("workflow_runs", [])
                if workflows.get("total_count", len(entries)) <= len(entries):
                    ci, run = ci_status(entries, head)
                    if ci != UNKNOWN:
                        checked_at["ci"] = stamp()
                else:
                    warnings.add("partial")
            if repo.lower() == "openclaw/openclaw":
                comments = await attempt(f"repos/{repo}/issues/{number}/comments", per_page=100)
                if comments is not None and len(comments) < 100:
                    review, comment, reviewed_head = review_status(comments, head, number)
                    if review != UNKNOWN:
                        checked_at["review"] = stamp()
                elif comments is not None:
                    warnings.add("partial")
            title = pr.get("title")
            return key, {"title": title[:240] if isinstance(title, str) else "", "head": head, "ci": ci, "workflow": run, "review": review,
                         "comment": comment, "conflict": conflict, "checked_at": checked_at,
                         "reviewed_head": reviewed_head, "base": base}

    async def attempt(path, **params):
        nonlocal retry_at
        if "rate_limited" in warnings:
            return None
        try:
            return await read(client, path, **params)
        except GitHubError as exc:
            if exc.retry_at is not None:
                retry_at = max(retry_at or 0, exc.retry_at)
            warnings.add(exc.kind)
            warnings.add("partial")
            return None

    inspected = await asyncio.gather(*(inspect(x) for x in items[:LIMIT]))
    return dict(x for x in inspected if x), warnings, total, retry_at, unverified


def stamp():
    return datetime.now(timezone.utc).isoformat()


FIELDS = ("ci", "review", "conflict")
LABELS = {"failed": "CI failed", "approval_required": "CI waiting for action",
          "running": "CI running", "passed_observed": "observed CI passed",
          "current": "bot review is for current commit", "stale": "bot reviewed an older commit",
          "conflicting": "merge conflict", "clear": "no merge conflict", UNKNOWN: "unknown"}


def evidence_matches(old, current, field):
    return old.get("head") == current.get("head") and (
        field != "conflict" or (bool(current.get("base")) and old.get("base") == current["base"])
    )


def update(state, entries, unverified=None):
    """Separate observations from baselines; retain still-listed partial rows."""
    previous = state.get("rows", {})
    merged = dict(previous)
    observed = {}
    unread = dict(state.get("unread", {}))
    for key, current in entries.items():
        old = previous.get(key)
        row = dict(current)
        if old:
            changes = []
            last_known = {}
            for field in FIELDS:
                if row[field] == UNKNOWN:
                    if evidence_matches(old, row, field) and old[field] != UNKNOWN and old.get("checked_at", {}).get(field):
                        last_known[field] = {"value": old[field], "at": old["checked_at"][field]}
                elif row[field] != old[field]:
                    if old[field] != UNKNOWN or row[field] in {"failed", "stale", "conflicting"}:
                        changes.append(f"{field}: {LABELS[old[field]]} → {LABELS[row[field]]}")
            if changes:
                unread[key] = changes
            if last_known:
                row["last_known"] = last_known
        observed[key] = row
        # Keep an unchecked field only within the same verification scope.
        baseline = dict(row)
        baseline.pop("last_known", None)
        baseline["checked_at"] = dict(row.get("checked_at", {}))
        if old:
            for field in FIELDS:
                if baseline[field] == UNKNOWN and evidence_matches(old, baseline, field):
                    baseline[field] = old[field]
                    at = old.get("checked_at", {}).get(field)
                    if at:
                        baseline["checked_at"][field] = at
        merged.pop(key, None)
        merged[key] = baseline
    for key, title in (unverified or {}).items():
        if key not in observed:
            observed[key] = {"title": title or previous.get(key, {}).get("title", ""),
                             "head": None, "listed_only": True, "checked_at": {},
                             **dict.fromkeys(FIELDS, UNKNOWN)}
    # Protect file size; old missing items are not interpreted as closed.
    merged = dict(list(merged.items())[-40:])
    return {"rows": merged, "unread": {x: v for x, v in unread.items() if x in merged},
            "last_scan": stamp(), "observed": observed}


def report(user, rows, warnings, total, state):
    def sort_key(item):
        _, row = item
        return (row["ci"] != "failed", row["conflict"] != "conflicting",
                row["review"] != "stale", row["ci"] == "approval_required")
    verified = sum(not row.get("listed_only") for row in rows.values())
    out = [f"# GitHub PR Inbox · @{user}", f"Public open PRs found: {total}; PR details returned: {verified}.",
           f"Unread changes: {len(state.get('unread', {}))}."]
    if warnings:
        out.append("Coverage is limited or incomplete (" + ", ".join(sorted(warnings)) + "). Unknown does not mean passed; missing PRs are not assumed closed.")
    for key, row in sorted(rows.items(), key=sort_key):
        repo, number = key.split("#")
        url = f"https://github.com/{repo}/pull/{number}"
        status = f"[{key}]({url})"
        if row.get("listed_only"):
            out.append("- " + status + " · details unverified")
            continue
        for field in FIELDS:
            value = LABELS[row[field]]
            if field == "ci" and row.get("workflow"):
                value = f"[{value}](https://github.com/{repo}/actions/runs/{row['workflow']})"
            if field == "review" and type(row.get("comment")) is int:
                value = f"[{value}]({url}#issuecomment-{row['comment']})"
            at = row.get("checked_at", {}).get(field)
            old = row.get("last_known", {}).get(field)
            if at:
                value += f" (verified {at})"
            elif old:
                value += f" (last verified: {LABELS[old['value']]} at {old['at']})"
            status += f" · {field}: {value}"
        if row["review"] == "stale" and row.get("reviewed_head"):
            status += f" · reviewed `{row['reviewed_head'][:7]}` → head `{row['head'][:7]}`"
        out.append("- " + status)
    if state.get("unread"):
        out.append("\n## Unread")
        for key, changes in state["unread"].items():
            out.append(f"- {key}: " + "; ".join(changes))
    return "\n".join(out)
