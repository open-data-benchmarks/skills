#!/usr/bin/env python3
"""Zero-dependency STR & Real Estate migrator (Airbnb 5, Booking 4, Zillow 6, Tripadvisor 5) to EveryInfra USD API.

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
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill35-str-1231"

PLATFORM_SPECS: dict[str, dict[str, Any]] = {
    "airbnb": {
        "capabilities_count": 5,
        "docs_url": "https://everyinfra.com/en/airbnb-api?ref=d2-skill35-str-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "property_detail": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "host": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "calendar": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
        },
    },
    "booking": {
        "capabilities_count": 4,
        "docs_url": "https://everyinfra.com/en/booking-api?ref=d2-skill35-str-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "prices": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
        },
    },
    "zillow": {
        "capabilities_count": 6,
        "docs_url": "https://everyinfra.com/en/zillow-api?ref=d2-skill35-str-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "zip_search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "zip"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "property_detail": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "agents": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "agent_detail": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
        },
    },
    "tripadvisor": {
        "capabilities_count": 5,
        "docs_url": "https://everyinfra.com/en/tripadvisor-api?ref=d2-skill35-str-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "restaurants": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "attractions": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
        },
    },
}

ALIASES: dict[str, tuple[str, ...]] = {
    "keyword": ("keyword", "q", "query", "location", "destination"),
    "url": ("url", "listingUrl", "propertyUrl", "hotelUrl", "agentUrl"),
    "zip": ("zip", "zipcode", "zip_code", "postalCode"),
}

PASSTHROUGH_OPTIONALS = (
    "currency",
    "lang",
    "locale",
    "min_price",
    "max_price",
    "page_token",
    "check_in",
    "check_out",
    "start_date",
    "end_date",
    "since",
    "until",
    "limit",
    "sort",
    "adults",
    "rooms",
    "days",
    "property_type",
    "star_rating",
    "sold",
    "for_rent",
    "for_sale_by_agent",
    "for_sale_by_owner",
    "days_on_zillow",
    "category",
    "content_type",
    "city",
    "brokerage",
    "min_rating",
)


def migrate_str_call(platform: str, action: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate a legacy Airbnb/Booking/Zillow/Tripadvisor request into EveryInfra /api/v1/social."""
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


def estimate_str_realestate_tco_usd(
    airbnb_calls: int = 10000,
    booking_calls: int = 10000,
    zillow_calls: int = 15000,
    tripadvisor_calls: int = 5000,
    saas_monthly_usd: float = 349.0,
) -> dict[str, Any]:
    """Compare monthly STR/proptech SaaS subscriptions against EveryInfra 4-platform pay-as-you-go USD."""
    if min(airbnb_calls, booking_calls, zillow_calls, tripadvisor_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    ab_usd = round(airbnb_calls * 0.001389, 2)
    bk_usd = round(booking_calls * 0.001389, 2)
    zl_usd = round(zillow_calls * 0.001389, 2)
    ta_usd = round(tripadvisor_calls * 0.001389, 2)
    ei_total = round(ab_usd + bk_usd + zl_usd + ta_usd, 2)
    savings = round(saas_monthly_usd - ei_total, 2)
    savings_pct = round((savings / saas_monthly_usd) * 100.0, 1) if saas_monthly_usd > 0 else 0.0

    return {
        "total_endpoints_4platform": 20,
        "breakdown_usd": {
            "airbnb_5_caps": ab_usd,
            "booking_4_caps": bk_usd,
            "zillow_6_caps": zl_usd,
            "tripadvisor_5_caps": ta_usd,
        },
        "total_monthly_calls": airbnb_calls + booking_calls + zillow_calls + tripadvisor_calls,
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
            "User-Agent": "str-realestate-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Airbnb/Booking/Zillow/Tripadvisor STR & real-estate pipelines to EveryInfra USD API."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--platform", choices=sorted(PLATFORM_SPECS), default="airbnb")
    parser.add_argument("--action", default="calendar")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--airbnb-calls", type=int, default=10000)
    parser.add_argument("--booking-calls", type=int, default=10000)
    parser.add_argument("--zillow-calls", type=int, default=15000)
    parser.add_argument("--tripadvisor-calls", type=int, default=5000)
    parser.add_argument("--saas-monthly-usd", type=float, default=349.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_str_realestate_tco_usd(
            airbnb_calls=args.airbnb_calls,
            booking_calls=args.booking_calls,
            zillow_calls=args.zillow_calls,
            tripadvisor_calls=args.tripadvisor_calls,
            saas_monthly_usd=args.saas_monthly_usd,
        )
    else:
        out = migrate_str_call(args.platform, args.action, json.loads(args.input))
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
