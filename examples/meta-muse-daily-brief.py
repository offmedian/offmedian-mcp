#!/usr/bin/env python3
"""Zero-dependency Python 3 Secure VM brief generator for Meta Muse + OffMedian.

- Always reads the public zero-auth JSON Feed 1.1 (`/daily/feed.json`).
- When `OFFMEDIAN_API_KEY` (`om_live_...` from https://offmedian.com/agent) is set,
  also queries `GET /api/v1/hot-posts` (ranked by outlier multiplier) and
  `GET /api/v1/topics` (filtering `data.signalLag` for `status == "en_leading"`).
- Preserves `null` / missing metrics honestly without fabricating zeros.

Guide: https://offmedian.com/guides/automate-x-research-meta-muse-bot
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

BASE_URL = "https://offmedian.com"
USER_AGENT = "offmedian-mcp-meta-muse-brief/1.0"


def fetch_json(path: str, api_key: str | None = None) -> dict[str, Any]:
    headers = {
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(f"{BASE_URL}{path}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fmt_multiplier(value: Any) -> str:
    if isinstance(value, (int, float)):
        return f"{value:.2f}x"
    return "null (insufficient baseline)"


def fmt_bookmark_rate(value: Any) -> str:
    if isinstance(value, (int, float)):
        return f"{value * 100:.2f}%"
    return "null"


def fmt_lag_hours(value: Any) -> str:
    if isinstance(value, (int, float)):
        sign = "+" if value >= 0 else ""
        return f"{sign}{value:.1f}h"
    return "null"


def pick_title(text_obj: Any) -> str:
    if isinstance(text_obj, dict):
        return str(text_obj.get("en") or text_obj.get("zh") or "")
    return str(text_obj or "")


def build_brief(window: str, domain: str, limit: int, api_key: str | None) -> dict[str, Any]:
    daily_feed = fetch_json("/daily/feed.json")
    latest_issues = daily_feed.get("items", [])[:3]

    result: dict[str, Any] = {
        "mode": "authenticated" if api_key else "zero_auth",
        "window": window,
        "domain": domain,
        "dailyDigest": [
            {
                "title": item.get("title"),
                "url": item.get("url"),
                "date_published": item.get("date_published"),
                "summary": item.get("summary"),
            }
            for item in latest_issues
        ],
        "hotPosts": None,
        "enLeadingSignals": None,
    }

    if not api_key:
        return result

    hot_query = urllib.parse.urlencode(
        {
            "window": window,
            "domain": domain,
            "sort": "outlier",
            "limit": str(limit),
        }
    )
    hot_resp = fetch_json(f"/api/v1/hot-posts?{hot_query}", api_key=api_key)
    hot_items = hot_resp.get("data", {}).get("items", [])

    topics_query = urllib.parse.urlencode({"window": window, "domain": "all"})
    topics_resp = fetch_json(f"/api/v1/topics?{topics_query}", api_key=api_key)
    signal_lag = topics_resp.get("data", {}).get("signalLag", [])
    en_leading = [
        item for item in signal_lag if item.get("status") == "en_leading"
    ]
    en_leading.sort(
        key=lambda item: (
            item.get("signedLagHours") is not None,
            item.get("signedLagHours") or float("-inf"),
        ),
        reverse=True,
    )

    result["hotPosts"] = [
        {
            "authorHandle": post.get("authorHandle"),
            "domain": post.get("domain"),
            "views": (post.get("metrics") or {}).get("views"),
            "outlierMultiplier": post.get("outlierMultiplier"),
            "bookmarkRate": post.get("bookmarkRate"),
            "url": post.get("url"),
            "summary": pick_title(post.get("summary")),
        }
        for post in hot_items
    ]
    result["enLeadingSignals"] = [
        {
            "topic": pick_title(entry.get("title")),
            "domain": entry.get("domain"),
            "signedLagHours": entry.get("signedLagHours"),
            "enPostCount": entry.get("enPostCount"),
            "zhPostCount": entry.get("zhPostCount"),
            "leadEnPostUrl": (entry.get("leadEnPost") or {}).get("url"),
        }
        for entry in en_leading
    ]
    return result


def render_markdown(brief: dict[str, Any]) -> str:
    lines: list[str] = [
        f"# OffMedian Meta Muse Daily Brief ({brief['window']} · domain={brief['domain']})",
        "",
        "## Latest UTC Daily Digests (`/daily/feed.json`)",
    ]
    for issue in brief["dailyDigest"]:
        lines.append(
            f"- [{issue['title']}]({issue['url']}) ({issue.get('date_published') or 'unknown date'})"
        )

    if brief["mode"] == "zero_auth":
        lines.extend(
            [
                "",
                "> Set `OFFMEDIAN_API_KEY` (`om_live_...` from https://offmedian.com/agent) "
                "to include `/api/v1/hot-posts` outlier metrics and `/api/v1/topics` EN-to-ZH `en_leading` clusters.",
            ]
        )
        return "\n".join(lines)

    lines.extend(["", "## Breakout X Posts (`/api/v1/hot-posts`)"])
    hot_posts = brief["hotPosts"] or []
    if not hot_posts:
        lines.append("- No posts returned for the selected window and domain.")
    for post in hot_posts:
        handle = post.get("authorHandle") or "unknown"
        views = post.get("views")
        views_label = f"{views:,}" if isinstance(views, int) else "null"
        lines.append(
            f"- `@{handle}` ({post.get('domain')}) · {fmt_multiplier(post.get('outlierMultiplier'))} · "
            f"views={views_label} · bookmarkRate={fmt_bookmark_rate(post.get('bookmarkRate'))} · {post.get('url')}"
        )

    lines.extend(["", "## EN-Leading Cross-Language Signals (`/api/v1/topics`)"])
    en_signals = brief["enLeadingSignals"] or []
    if not en_signals:
        lines.append("- No `en_leading` clusters in the current window.")
    for sig in en_signals:
        lead_url = sig.get("leadEnPostUrl") or "none"
        lines.append(
            f"- **{sig['topic']}** (`{sig.get('domain')}`) · lag={fmt_lag_hours(sig.get('signedLagHours'))} · "
            f"EN={sig.get('enPostCount')} vs ZH={sig.get('zhPostCount')} · lead: {lead_url}"
        )

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fetch an OffMedian daily X intelligence brief for Meta Muse Secure VM."
    )
    parser.add_argument("--window", choices=["24h", "7d", "30d"], default="24h")
    parser.add_argument(
        "--domain",
        choices=["all", "ai", "tech", "indie", "growth", "finance", "web3"],
        default="ai",
    )
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--json", action="store_true", help="Emit structured JSON instead of Markdown.")
    args = parser.parse_args()

    api_key = os.environ.get("OFFMEDIAN_API_KEY", "").strip() or None
    try:
        brief = build_brief(args.window, args.domain, args.limit, api_key)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"HTTP {exc.code} from OffMedian: {body}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Network error reaching OffMedian: {exc.reason}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(brief, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(brief))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
