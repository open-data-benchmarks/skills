#!/usr/bin/env python3
"""Zero-dependency OSINT & Threat Intel migrator (Telegram 10, Reddit 26, X/Twitter 39, Google News 13) to EveryInfra USD API.

Offline by default ($0). Only calls live EveryInfra endpoints when --execute is passed with EVERYINFRA_API_KEY.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from typing import Any

SOCIAL_ENDPOINT = "https://api.everyinfra.com/api/v1/social"
MCP_SERVER_MD_URL = "https://everyinfra.com/en/mcp-server.md"
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill38-osint-1231"

PLATFORM_SPECS: dict[str, dict[str, Any]] = {
    "telegram": {
        "capabilities_count": 10,
        "docs_url": "https://everyinfra.com/en/telegram-api?ref=d2-skill38-osint-1231",
        "actions": {
            "channel_posts": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "username"},
            "search": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword"},
            "profile": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "username"},
            "post_comments": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "post_detail": {"usd_per_call": 0.000806, "usd_per_1k": 0.81, "req": "url"},
        },
    },
    "reddit": {
        "capabilities_count": 26,
        "docs_url": "https://everyinfra.com/en/reddit-api?ref=d2-skill38-osint-1231",
        "actions": {
            "subreddit_posts": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "subreddit"},
            "post_detail": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "user_posts": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "username"},
            "search": {"usd_per_call": 0.000792, "usd_per_1k": 0.79, "req": "keyword"},
            "comments": {"usd_per_call": 0.000792, "usd_per_1k": 0.79, "req": "url"},
        },
    },
    "twitter": {
        "capabilities_count": 39,
        "docs_url": "https://everyinfra.com/en/twitter-api?ref=d2-skill38-osint-1231",
        "actions": {
            "search": {"usd_per_call": 0.000792, "usd_per_1k": 0.79, "req": "keyword"},
            "user_posts": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "username"},
            "profile": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "username"},
            "post": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "id"},
            "trending": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": None},
        },
    },
    "google_news": {
        "capabilities_count": 13,
        "docs_url": "https://everyinfra.com/en/google-news-api?ref=d2-skill38-osint-1231",
        "actions": {
            "search": {"usd_per_call": 0.000792, "usd_per_1k": 0.79, "req": "keyword"},
            "top_headlines": {"usd_per_call": 0.006389, "usd_per_1k": 6.39, "req": None},
            "story_coverage": {"usd_per_call": 0.006389, "usd_per_1k": 6.39, "req": "story_id"},
        },
    },
}

ALIASES: dict[str, tuple[str, ...]] = {
    "keyword": ("keyword", "q", "query"),
    "username": ("username", "channel", "handle", "author"),
    "subreddit": ("subreddit", "sub", "community"),
    "url": ("url", "postUrl", "threadUrl"),
    "id": ("id", "tweet_id", "tweetId"),
    "story_id": ("story_id", "storyId"),
}

PASSTHROUGH_OPTIONALS = (
    "since",
    "until",
    "page_token",
    "date_range",
    "include_post_text",
    "sort",
    "country",
    "language",
    "time_window",
    "location_id",
    "limit",
)


def migrate_osint_call(platform: str, action: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate a legacy Telegram/Reddit/X/Google News OSINT query into EveryInfra /api/v1/social."""
    plat = platform.strip().lower()
    if plat not in PLATFORM_SPECS:
        raise ValueError(f"Unsupported platform '{platform}'. Supported: {', '.join(sorted(PLATFORM_SPECS))}")
    p_meta = PLATFORM_SPECS[plat]
    act = action.strip().lower()
    if act not in p_meta["actions"]:
        raise ValueError(f"Unsupported action '{action}' for '{plat}'. Supported: {', '.join(sorted(p_meta['actions']))}")

    a_meta = p_meta["actions"][act]
    req_field = a_meta["req"]
    params: dict[str, Any] = {}

    if req_field:
        val = None
        for alias in ALIASES[req_field]:
            if source_input.get(alias) is not None and str(source_input[alias]).strip():
                val = str(source_input[alias]).strip().lstrip("@")
                break
        if not val:
            raise ValueError(f"{plat}/{act} requires '{req_field}' (aliases: {', '.join(ALIASES[req_field])}).")
        params[req_field] = val

    for opt in PASSTHROUGH_OPTIONALS:
        if source_input.get(opt) is not None and opt not in params:
            params[opt] = source_input[opt]
    if "gl" in source_input and "country" not in params:
        params["country"] = str(source_input["gl"])
    if "hl" in source_input and "language" not in params:
        params["language"] = str(source_input["hl"])

    return {
        "platform": plat,
        "platform_capabilities_count": p_meta["capabilities_count"],
        "method": "POST",
        "endpoint": SOCIAL_ENDPOINT,
        "payload": {
            "platform": plat,
            "action": act,
            "params": params,
        },
        "estimated_usd_per_call": a_meta["usd_per_call"],
        "estimated_usd_per_1k": a_meta["usd_per_1k"],
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": p_meta["docs_url"],
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_osint_tco_usd(
    telegram_calls: int = 20000,
    reddit_calls: int = 20000,
    twitter_calls: int = 25000,
    news_calls: int = 15000,
    saas_monthly_usd: float = 599.0,
) -> dict[str, Any]:
    """Compare monthly OSINT monitoring suites against EveryInfra 4-platform USD pay-as-you-go."""
    if min(telegram_calls, reddit_calls, twitter_calls, news_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    tg_usd = round(telegram_calls * 0.000556, 2)
    rd_usd = round(reddit_calls * 0.000792, 2)
    tw_usd = round(twitter_calls * 0.000792, 2)
    gn_usd = round(news_calls * 0.000792, 2)
    ei_total = round(tg_usd + rd_usd + tw_usd + gn_usd, 2)
    savings = round(saas_monthly_usd - ei_total, 2)
    savings_pct = round((savings / saas_monthly_usd) * 100.0, 1) if saas_monthly_usd > 0 else 0.0

    return {
        "total_endpoints_4platform": 88,
        "breakdown_usd": {
            "telegram_10_caps": tg_usd,
            "reddit_26_caps": rd_usd,
            "twitter_39_caps": tw_usd,
            "google_news_13_caps": gn_usd,
        },
        "total_monthly_calls": telegram_calls + reddit_calls + twitter_calls + news_calls,
        "saas_monthly_usd": round(saas_monthly_usd, 2),
        "everyinfra_monthly_usd": ei_total,
        "everyinfra_monthly_floor_usd": 0,
        "monthly_savings_usd": savings,
        "monthly_savings_pct": savings_pct,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "pricing_url": PRICING_URL,
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def execute_live(spec: dict[str, Any], api_key: str) -> dict[str, Any]:
    req = urllib.request.Request(
        spec["endpoint"],
        data=json.dumps(spec["payload"]).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "osint-threat-intel-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Telegram/Reddit/X/Google News OSINT pipelines to EveryInfra USD API."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--platform", choices=sorted(PLATFORM_SPECS), default="telegram")
    parser.add_argument("--action", default="search")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--telegram-calls", type=int, default=20000)
    parser.add_argument("--reddit-calls", type=int, default=20000)
    parser.add_argument("--twitter-calls", type=int, default=25000)
    parser.add_argument("--news-calls", type=int, default=15000)
    parser.add_argument("--saas-monthly-usd", type=float, default=599.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_osint_tco_usd(
            telegram_calls=args.telegram_calls,
            reddit_calls=args.reddit_calls,
            twitter_calls=args.twitter_calls,
            news_calls=args.news_calls,
            saas_monthly_usd=args.saas_monthly_usd,
        )
    else:
        out = migrate_osint_call(args.platform, args.action, json.loads(args.input))
        if args.execute:
            key = os.environ.get("EVERYINFRA_API_KEY", "").strip()
            if not key:
                print("ERROR: EVERYINFRA_API_KEY is required when --execute is set.", file=sys.stderr)
                return 2
            out["live_response"] = execute_live(out, key)

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
