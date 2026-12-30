#!/usr/bin/env python3
"""Zero-dependency Ad Creative & Social Video migrator (Facebook 21, TikTok 48, Instagram 40, YouTube 32) to EveryInfra USD API.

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
JOBS_BASE_URL = "https://api.everyinfra.com/api/v1/jobs"
MCP_SERVER_MD_URL = "https://everyinfra.com/en/mcp-server.md"
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill37-adsvid-1231"
IG_ASYNC_THRESHOLD_SEC = 60

PLATFORM_SPECS: dict[str, dict[str, Any]] = {
    "facebook": {
        "capabilities_count": 21,
        "docs_url": "https://everyinfra.com/en/facebook-api?ref=d2-skill37-adsvid-1231",
        "actions": {
            "ads": {"usd_per_call": 0.011792, "usd_per_1k": 11.79, "req": "keyword"},
            "post": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "comment_replies": {"usd_per_call": 0.000944, "usd_per_1k": 0.94, "req": "url"},
            "comments": {"usd_per_call": 0.002778, "usd_per_1k": 2.78, "req": "url"},
        },
    },
    "tiktok": {
        "capabilities_count": 48,
        "docs_url": "https://everyinfra.com/en/tiktok-api?ref=d2-skill37-adsvid-1231",
        "actions": {
            "comments": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "transcript": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "search": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword"},
            "video": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "user_videos": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "username"},
        },
    },
    "instagram": {
        "capabilities_count": 40,
        "docs_url": "https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-skill37-adsvid-1231",
        "actions": {
            "post_transcript": {"usd_per_call": 0.000931, "usd_per_1k": 0.93, "req": "url"},
            "comments": {"usd_per_call": 0.000792, "usd_per_1k": 0.79, "req": "url"},
            "reels": {"usd_per_call": 0.001194, "usd_per_1k": 1.19, "req": "username"},
            "user_posts": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "username"},
        },
    },
    "youtube": {
        "capabilities_count": 32,
        "docs_url": "https://everyinfra.com/en/youtube-api?ref=d2-skill37-adsvid-1231",
        "actions": {
            "transcript": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "comments": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "video": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "search": {"usd_per_call": 0.000778, "usd_per_1k": 0.78, "req": "keyword"},
        },
    },
}

ALIASES: dict[str, tuple[str, ...]] = {
    "keyword": ("keyword", "q", "query", "search_term"),
    "url": ("url", "videoUrl", "reelUrl", "postUrl"),
    "username": ("username", "handle", "author"),
}

PASSTHROUGH_OPTIONALS = (
    "country",
    "status",
    "page_token",
    "content_type",
    "extract",
    "preset",
    "language",
    "sort",
    "since",
    "until",
    "min_likes",
)


def migrate_ad_video_call(platform: str, action: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate a legacy ad-spy or social-video scraper request into EveryInfra /api/v1/social."""
    plat = platform.strip().lower()
    if plat not in PLATFORM_SPECS:
        raise ValueError(f"Unsupported platform '{platform}'. Supported: {', '.join(sorted(PLATFORM_SPECS))}")
    p_meta = PLATFORM_SPECS[plat]
    act = action.strip().lower()
    if act not in p_meta["actions"]:
        raise ValueError(f"Unsupported action '{action}' for '{plat}'. Supported: {', '.join(sorted(p_meta['actions']))}")

    a_meta = p_meta["actions"][act]
    req_field = a_meta["req"]
    req_val = None
    for alias in ALIASES[req_field]:
        if source_input.get(alias) is not None and str(source_input[alias]).strip():
            req_val = str(source_input[alias]).strip()
            break
    if not req_val:
        raise ValueError(f"{plat}/{act} requires '{req_field}' (aliases: {', '.join(ALIASES[req_field])}).")

    params: dict[str, Any] = {req_field: req_val}
    for opt in PASSTHROUGH_OPTIONALS:
        if source_input.get(opt) is not None and opt not in params:
            params[opt] = source_input[opt]

    payload: dict[str, Any] = {
        "platform": plat,
        "action": act,
        "params": params,
    }

    duration_sec = source_input.get("duration_sec")
    use_async = (
        plat == "instagram"
        and act == "post_transcript"
        and (
            bool(source_input.get("force_async"))
            or (duration_sec is not None and int(duration_sec) > IG_ASYNC_THRESHOLD_SEC)
        )
    )
    if use_async:
        payload["mode"] = "async"

    return {
        "platform": plat,
        "platform_capabilities_count": p_meta["capabilities_count"],
        "method": "POST",
        "endpoint": SOCIAL_ENDPOINT,
        "execution_mode": "async" if use_async else "sync",
        "expected_http_status": 202 if use_async else 200,
        "poll_endpoint_template": f"{JOBS_BASE_URL}/{{job_id}}" if use_async else None,
        "payload": payload,
        "estimated_usd_per_call": a_meta["usd_per_call"],
        "estimated_usd_per_1k": a_meta["usd_per_1k"],
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": p_meta["docs_url"],
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_ad_video_tco_usd(
    fb_ads_calls: int = 1500,
    tiktok_calls: int = 25000,
    ig_transcript_calls: int = 10000,
    youtube_calls: int = 15000,
    saas_monthly_usd: float = 399.0,
) -> dict[str, Any]:
    """Compare creative-intelligence SaaS subscriptions against EveryInfra 4-platform USD pay-as-you-go."""
    if min(fb_ads_calls, tiktok_calls, ig_transcript_calls, youtube_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    fb_usd = round(fb_ads_calls * 0.011792, 2)
    tt_usd = round(tiktok_calls * 0.000556, 2)
    ig_usd = round(ig_transcript_calls * 0.000931, 2)
    yt_usd = round(youtube_calls * 0.000556, 2)
    ei_total = round(fb_usd + tt_usd + ig_usd + yt_usd, 2)
    savings = round(saas_monthly_usd - ei_total, 2)
    savings_pct = round((savings / saas_monthly_usd) * 100.0, 1) if saas_monthly_usd > 0 else 0.0

    return {
        "total_endpoints_4platform": 141,
        "breakdown_usd": {
            "facebook_21_caps_ads": fb_usd,
            "tiktok_48_caps_comments_transcript": tt_usd,
            "instagram_40_caps_post_transcript": ig_usd,
            "youtube_32_caps_transcript_comments": yt_usd,
        },
        "total_monthly_calls": fb_ads_calls + tiktok_calls + ig_transcript_calls + youtube_calls,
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
            "User-Agent": "ad-creative-social-video-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Facebook/TikTok/Instagram/YouTube ad-creative & video pipelines to EveryInfra USD API."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--platform", choices=sorted(PLATFORM_SPECS), default="facebook")
    parser.add_argument("--action", default="ads")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--fb-ads-calls", type=int, default=1500)
    parser.add_argument("--tiktok-calls", type=int, default=25000)
    parser.add_argument("--ig-transcript-calls", type=int, default=10000)
    parser.add_argument("--youtube-calls", type=int, default=15000)
    parser.add_argument("--saas-monthly-usd", type=float, default=399.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_ad_video_tco_usd(
            fb_ads_calls=args.fb_ads_calls,
            tiktok_calls=args.tiktok_calls,
            ig_transcript_calls=args.ig_transcript_calls,
            youtube_calls=args.youtube_calls,
            saas_monthly_usd=args.saas_monthly_usd,
        )
    else:
        out = migrate_ad_video_call(args.platform, args.action, json.loads(args.input))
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
