#!/usr/bin/env python3
"""Zero-dependency VC/PE Deal Sourcing 5-in-1 migrator (70 endpoints: 69 sync + 1 async linkedin/comments).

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
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill41-vcdeal-1231"

PLATFORM_SPECS: dict[str, dict[str, Any]] = {
    "linkedin": {
        "capabilities_count": 18,
        "sync_count": 17,
        "async_actions": ["comments"],
        "docs_url": "https://everyinfra.com/en/linkedin-api?ref=d2-skill41-vcdeal-1231",
        "actions": {
            "company_profile": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "company", "mode": "sync"},
            "jobs": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword", "mode": "sync"},
            "profile_search": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword", "mode": "sync"},
            "person_profile": {"usd_per_call": 0.000778, "usd_per_1k": 0.78, "req": "username", "mode": "sync"},
            "employees": {"usd_per_call": 0.000792, "usd_per_1k": 0.79, "req": "company", "mode": "sync"},
            "comments": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url", "mode": "async"},
        },
    },
    "ats_jobs": {
        "capabilities_count": 17,
        "sync_count": 17,
        "async_actions": [],
        "docs_url": "https://everyinfra.com/en/ats-jobs-api?ref=d2-skill41-vcdeal-1231",
        "actions": {
            "job_detail": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "job_id", "mode": "sync"},
            "company_stats": {"usd_per_call": 0.006000, "usd_per_1k": 6.00, "req": "company", "mode": "sync"},
            "company_jobs": {"usd_per_call": 0.011194, "usd_per_1k": 11.19, "req": "company", "mode": "sync"},
            "compensation": {"usd_per_call": 0.011194, "usd_per_1k": 11.19, "req": "company", "mode": "sync"},
        },
    },
    "google_jobs": {
        "capabilities_count": 2,
        "sync_count": 2,
        "async_actions": [],
        "docs_url": "https://everyinfra.com/en/google-jobs-api?ref=d2-skill41-vcdeal-1231",
        "actions": {
            "search": {"usd_per_call": 0.000597, "usd_per_1k": 0.60, "req": "keyword", "mode": "sync"},
            "job_detail": {"usd_per_call": 0.000597, "usd_per_1k": 0.60, "req": "job_id", "mode": "sync"},
        },
    },
    "app_store": {
        "capabilities_count": 13,
        "sync_count": 13,
        "async_actions": [],
        "docs_url": "https://everyinfra.com/en/app-store-api?ref=d2-skill41-vcdeal-1231",
        "actions": {
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "app_id", "mode": "sync"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "app_id", "mode": "sync"},
            "top_chart": {"usd_per_call": 0.003194, "usd_per_1k": 3.19, "req": None, "mode": "sync"},
            "bulk_metrics": {"usd_per_call": 0.011514, "usd_per_1k": 11.51, "req": "app_ids", "mode": "sync"},
        },
    },
    "google_play": {
        "capabilities_count": 20,
        "sync_count": 20,
        "async_actions": [],
        "docs_url": "https://everyinfra.com/en/google-play-api?ref=d2-skill41-vcdeal-1231",
        "actions": {
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "app_id", "mode": "sync"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "app_id", "mode": "sync"},
            "games": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": None, "mode": "sync"},
            "bulk_metrics": {"usd_per_call": 0.011514, "usd_per_1k": 11.51, "req": "app_ids", "mode": "sync"},
        },
    },
}

ALIASES: dict[str, tuple[str, ...]] = {
    "company": ("company", "companySlug", "employer"),
    "keyword": ("keyword", "q", "query", "title"),
    "username": ("username", "handle", "publicIdentifier"),
    "url": ("url", "postUrl"),
    "job_id": ("job_id", "jobId", "id"),
    "app_id": ("app_id", "appId", "packageName", "trackId"),
    "app_ids": ("app_ids", "appIds"),
}

PASSTHROUGH_OPTIONALS = (
    "location",
    "country",
    "language",
    "page_token",
    "sort",
    "ats",
    "department",
    "workplace_type",
    "remote_only",
    "chart",
    "limit",
)


def migrate_vc_signal_call(platform: str, action: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate a legacy VC/PE startup-signal query into EveryInfra /api/v1/social."""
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
            if source_input.get(alias) is not None:
                cand = source_input[alias]
                if isinstance(cand, list) and cand:
                    val = cand
                    break
                if str(cand).strip():
                    val = str(cand).strip()
                    break
        if val is None:
            raise ValueError(f"{plat}/{act} requires '{req_field}' (aliases: {', '.join(ALIASES[req_field])}).")
        params[req_field] = val

    for opt in PASSTHROUGH_OPTIONALS:
        if source_input.get(opt) is not None and opt not in params:
            params[opt] = source_input[opt]

    return {
        "platform": plat,
        "platform_capabilities_count": p_meta["capabilities_count"],
        "platform_sync_count": p_meta["sync_count"],
        "execution_mode": a_meta["mode"],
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


def estimate_quarterly_50k_vc_tco_usd(
    linkedin_calls: int = 18000,
    ats_calls: int = 2000,
    google_jobs_calls: int = 10000,
    app_store_calls: int = 10000,
    google_play_calls: int = 10000,
    terminal_quarterly_usd: float = 4500.0,
) -> dict[str, Any]:
    """Compare a quarterly VC/PE alternative-data terminal license against EveryInfra 5-in-1 pay-as-you-go USD."""
    if min(linkedin_calls, ats_calls, google_jobs_calls, app_store_calls, google_play_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    li_usd = round(linkedin_calls * 0.000792, 2)
    ats_usd = round(ats_calls * 0.006000, 2)
    gj_usd = round(google_jobs_calls * 0.000597, 2)
    as_usd = round(app_store_calls * 0.001389, 2)
    gp_usd = round(google_play_calls * 0.001389, 2)
    ei_total = round(li_usd + ats_usd + gj_usd + as_usd + gp_usd, 2)
    savings = round(terminal_quarterly_usd - ei_total, 2)
    savings_pct = round((savings / terminal_quarterly_usd) * 100.0, 1) if terminal_quarterly_usd > 0 else 0.0

    return {
        "total_endpoints_5in1": 70,
        "sync_endpoints": 69,
        "async_endpoints": 1,
        "quarterly_total_calls": linkedin_calls + ats_calls + google_jobs_calls + app_store_calls + google_play_calls,
        "breakdown_quarterly_usd": {
            "linkedin_18_caps": li_usd,
            "ats_jobs_17_caps": ats_usd,
            "google_jobs_2_caps": gj_usd,
            "app_store_13_caps": as_usd,
            "google_play_20_caps": gp_usd,
        },
        "terminal_quarterly_usd": round(terminal_quarterly_usd, 2),
        "everyinfra_quarterly_usd": ei_total,
        "everyinfra_monthly_floor_usd": 0,
        "quarterly_savings_usd": savings,
        "quarterly_savings_pct": savings_pct,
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
            "User-Agent": "vc-pe-deal-sourcing-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="VC/PE Deal Sourcing 5-in-1 migrator (70 endpoints) & quarterly 50K USD TCO calculator."
    )
    parser.add_argument("--mode", choices=["migrate", "tco-quarterly"], default="tco-quarterly")
    parser.add_argument("--platform", choices=sorted(PLATFORM_SPECS), default="linkedin")
    parser.add_argument("--action", default="employees")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--linkedin-calls", type=int, default=18000)
    parser.add_argument("--ats-calls", type=int, default=2000)
    parser.add_argument("--google-jobs-calls", type=int, default=10000)
    parser.add_argument("--app-store-calls", type=int, default=10000)
    parser.add_argument("--google-play-calls", type=int, default=10000)
    parser.add_argument("--terminal-quarterly-usd", type=float, default=4500.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco-quarterly":
        out = estimate_quarterly_50k_vc_tco_usd(
            linkedin_calls=args.linkedin_calls,
            ats_calls=args.ats_calls,
            google_jobs_calls=args.google_jobs_calls,
            app_store_calls=args.app_store_calls,
            google_play_calls=args.google_play_calls,
            terminal_quarterly_usd=args.terminal_quarterly_usd,
        )
    else:
        out = migrate_vc_signal_call(args.platform, args.action, json.loads(args.input))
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
