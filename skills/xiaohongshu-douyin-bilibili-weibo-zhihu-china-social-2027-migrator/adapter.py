#!/usr/bin/env python3
"""Zero-dependency China Social 5-in-1 migrator (Xiaohongshu 23, Douyin 64, Bilibili 47, Weibo 65, Zhihu 33 = 232 caps).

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
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill39-cnsoc-1231"

PLATFORM_SPECS: dict[str, dict[str, Any]] = {
    "xiaohongshu": {
        "capabilities_count": 23,
        "docs_url": "https://everyinfra.com/en/xiaohongshu-api?ref=d2-skill39-cnsoc-1231",
        "md_url": "https://everyinfra.com/en/xiaohongshu-api.md",
        "actions": {
            "search": {"usd_per_call": 0.005556, "usd_per_1k": 5.56, "req": "keyword"},
            "note": {"usd_per_call": 0.005556, "usd_per_1k": 5.56, "req": "url"},
            "profile": {"usd_per_call": 0.005556, "usd_per_1k": 5.56, "req": "user_id"},
            "user_posts": {"usd_per_call": 0.005556, "usd_per_1k": 5.56, "req": "user_id"},
            "video": {"usd_per_call": 0.005556, "usd_per_1k": 5.56, "req": "url"},
        },
    },
    "douyin": {
        "capabilities_count": 64,
        "docs_url": "https://everyinfra.com/en/douyin-api?ref=d2-skill39-cnsoc-1231",
        "md_url": "https://everyinfra.com/en/douyin-api.md",
        "actions": {
            "video": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "profile": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "user_id"},
            "user_posts": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "user_id"},
            "search": {"usd_per_call": 0.008333, "usd_per_1k": 8.33, "req": "keyword"},
            "video_stats": {"usd_per_call": 0.010000, "usd_per_1k": 10.00, "req": "url"},
        },
    },
    "bilibili": {
        "capabilities_count": 47,
        "docs_url": "https://everyinfra.com/en/bilibili-api?ref=d2-skill39-cnsoc-1231",
        "md_url": "https://everyinfra.com/en/bilibili-api.md",
        "actions": {
            "search": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword"},
            "video": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "comments": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "profile": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "user_id"},
            "user_posts": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "user_id"},
        },
    },
    "weibo": {
        "capabilities_count": 65,
        "docs_url": "https://everyinfra.com/en/weibo-api?ref=d2-skill39-cnsoc-1231",
        "md_url": "https://everyinfra.com/en/weibo-api.md",
        "actions": {
            "trending": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": None},
            "profile": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "user_id"},
            "comments": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "search": {"usd_per_call": 0.000806, "usd_per_1k": 0.81, "req": "keyword"},
            "post_detail": {"usd_per_call": 0.000806, "usd_per_1k": 0.81, "req": "url"},
        },
    },
    "zhihu": {
        "capabilities_count": 33,
        "docs_url": "https://everyinfra.com/en/zhihu-api?ref=d2-skill39-cnsoc-1231",
        "md_url": "https://everyinfra.com/en/zhihu-api.md",
        "actions": {
            "search": {"usd_per_call": 0.000792, "usd_per_1k": 0.79, "req": "keyword"},
            "content_detail": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "content_comments": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "profile": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
        },
    },
}

ALIASES: dict[str, tuple[str, ...]] = {
    "keyword": ("keyword", "q", "query"),
    "url": ("url", "noteUrl", "videoUrl", "postUrl", "questionUrl"),
    "user_id": ("user_id", "userId", "uid", "mid", "sec_uid"),
}

PASSTHROUGH_OPTIONALS = (
    "content_type",
    "date_range",
    "page_token",
    "sort",
    "publish_time",
    "include_recent",
    "since",
    "until",
    "board",
)


def migrate_china_social_call(platform: str, action: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate a legacy Xiaohongshu/Douyin/Bilibili/Weibo/Zhihu request to EveryInfra /api/v1/social."""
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
                val = str(source_input[alias]).strip()
                break
        if not val:
            raise ValueError(f"{plat}/{act} requires '{req_field}' (aliases: {', '.join(ALIASES[req_field])}).")
        params[req_field] = val

    for opt in PASSTHROUGH_OPTIONALS:
        if source_input.get(opt) is not None and opt not in params:
            params[opt] = source_input[opt]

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
        "native_md_url": p_meta["md_url"],
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_china_social_tco_usd(
    xhs_calls: int = 5000,
    douyin_calls: int = 15000,
    bilibili_calls: int = 15000,
    weibo_calls: int = 15000,
    zhihu_calls: int = 10000,
    saas_monthly_usd: float = 499.0,
) -> dict[str, Any]:
    """Compare cross-border China social SaaS subscriptions against EveryInfra 5-in-1 USD pay-as-you-go."""
    if min(xhs_calls, douyin_calls, bilibili_calls, weibo_calls, zhihu_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    xhs_usd = round(xhs_calls * 0.005556, 2)
    dy_usd = round(douyin_calls * 0.000556, 2)
    bili_usd = round(bilibili_calls * 0.000556, 2)
    wb_usd = round(weibo_calls * 0.000806, 2)
    zh_usd = round(zhihu_calls * 0.000792, 2)
    ei_total = round(xhs_usd + dy_usd + bili_usd + wb_usd + zh_usd, 2)
    savings = round(saas_monthly_usd - ei_total, 2)
    savings_pct = round((savings / saas_monthly_usd) * 100.0, 1) if saas_monthly_usd > 0 else 0.0

    return {
        "total_endpoints_5in1": 232,
        "breakdown_usd": {
            "xiaohongshu_23_caps": xhs_usd,
            "douyin_64_caps": dy_usd,
            "bilibili_47_caps": bili_usd,
            "weibo_65_caps": wb_usd,
            "zhihu_33_caps": zh_usd,
        },
        "total_monthly_calls": xhs_calls + douyin_calls + bilibili_calls + weibo_calls + zhihu_calls,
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
            "User-Agent": "china-social-5in1-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Xiaohongshu/Douyin/Bilibili/Weibo/Zhihu pipelines to EveryInfra USD API."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--platform", choices=sorted(PLATFORM_SPECS), default="xiaohongshu")
    parser.add_argument("--action", default="search")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--xhs-calls", type=int, default=5000)
    parser.add_argument("--douyin-calls", type=int, default=15000)
    parser.add_argument("--bilibili-calls", type=int, default=15000)
    parser.add_argument("--weibo-calls", type=int, default=15000)
    parser.add_argument("--zhihu-calls", type=int, default=10000)
    parser.add_argument("--saas-monthly-usd", type=float, default=499.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_china_social_tco_usd(
            xhs_calls=args.xhs_calls,
            douyin_calls=args.douyin_calls,
            bilibili_calls=args.bilibili_calls,
            weibo_calls=args.weibo_calls,
            zhihu_calls=args.zhihu_calls,
            saas_monthly_usd=args.saas_monthly_usd,
        )
    else:
        out = migrate_china_social_call(args.platform, args.action, json.loads(args.input))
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
