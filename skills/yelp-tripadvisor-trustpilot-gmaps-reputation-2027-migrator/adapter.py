#!/usr/bin/env python3
"""Zero-dependency 4-in-1 Brand Reputation migrator (Yelp 3, Tripadvisor 5, Trustpilot 3, Google Maps Reviews 7 = 18 sync caps).

Offline by default ($0). External self-hosted/SaaS comparison figures are explicitly tagged as 'estimate'.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from typing import Any

SOCIAL_ENDPOINT = "https://api.everyinfra.com/api/v1/social"
PRICING_MD_URL = "https://everyinfra.com/en/pricing.md"
MCP_SERVER_MD_URL = "https://everyinfra.com/en/mcp-server.md"

PLATFORM_SPECS: dict[str, dict[str, Any]] = {
    "yelp": {
        "capabilities_count": 3,
        "sync_count": 3,
        "docs_url": "https://everyinfra.com/en/yelp-api?ref=d2-skill43-rep-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
        },
    },
    "tripadvisor": {
        "capabilities_count": 5,
        "sync_count": 5,
        "docs_url": "https://everyinfra.com/en/tripadvisor-api?ref=d2-skill43-rep-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "restaurants": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "attractions": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
        },
    },
    "trustpilot": {
        "capabilities_count": 3,
        "sync_count": 3,
        "docs_url": "https://everyinfra.com/en/trustpilot-api?ref=d2-skill43-rep-1231",
        "actions": {
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "company"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "company"},
            "search": {"usd_per_call": 0.003028, "usd_per_1k": 3.03, "req": "keyword"},
        },
    },
    "google_maps_reviews": {
        "capabilities_count": 7,
        "sync_count": 7,
        "docs_url": "https://everyinfra.com/en/google-maps-reviews-api?ref=d2-skill43-rep-1231",
        "actions": {
            "search_suggest": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword"},
            "business_posts": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "url"},
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "contributor_reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "contributor"},
            "business_listings": {"usd_per_call": 0.015361, "usd_per_1k": 15.36, "req": "category"},
        },
    },
}

ALIASES: dict[str, tuple[str, ...]] = {
    "keyword": ("keyword", "q", "query"),
    "url": ("url", "businessUrl", "placeUrl", "listingUrl"),
    "company": ("company", "companyDomain", "domain"),
    "contributor": ("contributor", "contributorId"),
    "category": ("category", "businessCategory"),
}

PASSTHROUGH_OPTIONALS = (
    "location",
    "country",
    "language",
    "lang",
    "page_token",
    "sort",
    "since",
    "stars",
    "verified_only",
    "date",
    "currency",
    "content_type",
    "city",
    "min_rating",
)


def migrate_reputation_call(platform: str, action: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate a Yelp/Tripadvisor/Trustpilot/Google Maps Reviews request to EveryInfra /api/v1/social."""
    plat = platform.strip().lower()
    if plat not in PLATFORM_SPECS:
        raise ValueError(f"Unsupported platform '{platform}'. Supported: {', '.join(sorted(PLATFORM_SPECS))}")
    p_meta = PLATFORM_SPECS[plat]
    act = action.strip().lower()
    if act not in p_meta["actions"]:
        raise ValueError(f"Unsupported action '{action}' for '{plat}'. Supported: {', '.join(sorted(p_meta['actions']))}")

    a_meta = p_meta["actions"][act]
    req_field = a_meta["req"]
    val = None
    for alias in ALIASES[req_field]:
        if source_input.get(alias) is not None and str(source_input[alias]).strip():
            val = str(source_input[alias]).strip()
            break
    if not val:
        raise ValueError(f"{plat}/{act} requires '{req_field}' (aliases: {', '.join(ALIASES[req_field])}).")

    params: dict[str, Any] = {req_field: val}
    for opt in PASSTHROUGH_OPTIONALS:
        if source_input.get(opt) is not None and opt not in params:
            params[opt] = source_input[opt]
    if "verifiedOnly" in source_input and "verified_only" not in params:
        params["verified_only"] = bool(source_input["verifiedOnly"])

    return {
        "platform": plat,
        "platform_capabilities_count": p_meta["capabilities_count"],
        "platform_sync_count": p_meta["sync_count"],
        "execution_mode": "sync",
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
        "pricing_md_url": PRICING_MD_URL,
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_reputation_4in1_tco_usd(
    yelp_calls: int = 10000,
    tripadvisor_calls: int = 10000,
    trustpilot_calls: int = 10000,
    gmaps_calls: int = 20000,
    external_stack_estimate_usd: float = 450.0,
) -> dict[str, Any]:
    """Compare external self-hosted/SaaS stack cost (estimate) against verified EveryInfra USD rates."""
    if min(yelp_calls, tripadvisor_calls, trustpilot_calls, gmaps_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    yelp_usd = round(yelp_calls * 0.001389, 2)
    ta_usd = round(tripadvisor_calls * 0.001389, 2)
    tp_usd = round(trustpilot_calls * 0.001389, 2)
    gm_usd = round(gmaps_calls * 0.001389, 2)
    ei_total = round(yelp_usd + ta_usd + tp_usd + gm_usd, 2)
    savings_est = round(external_stack_estimate_usd - ei_total, 2)
    savings_pct_est = (
        round((savings_est / external_stack_estimate_usd) * 100.0, 1)
        if external_stack_estimate_usd > 0
        else 0.0
    )

    return {
        "total_endpoints_4in1": 18,
        "sync_endpoints": 18,
        "async_endpoints": 0,
        "total_monthly_calls": yelp_calls + tripadvisor_calls + trustpilot_calls + gmaps_calls,
        "external_comparison_basis": "estimate",
        "external_stack_monthly_estimate_usd": round(external_stack_estimate_usd, 2),
        "everyinfra_basis": "verified_live_catalog_rate",
        "everyinfra_breakdown_usd": {
            "yelp_3_sync": yelp_usd,
            "tripadvisor_5_sync": ta_usd,
            "trustpilot_3_sync": tp_usd,
            "google_maps_reviews_7_sync": gm_usd,
        },
        "everyinfra_monthly_usd": ei_total,
        "everyinfra_monthly_floor_usd": 0,
        "monthly_savings_estimate_usd": savings_est,
        "monthly_savings_estimate_pct": savings_pct_est,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "pricing_md_url": PRICING_MD_URL,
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
            "User-Agent": "reputation-4in1-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="4-in-1 Brand Reputation migrator (Yelp/Tripadvisor/Trustpilot/Google Maps Reviews)."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--platform", choices=sorted(PLATFORM_SPECS), default="trustpilot")
    parser.add_argument("--action", default="reviews")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--yelp-calls", type=int, default=10000)
    parser.add_argument("--tripadvisor-calls", type=int, default=10000)
    parser.add_argument("--trustpilot-calls", type=int, default=10000)
    parser.add_argument("--gmaps-calls", type=int, default=20000)
    parser.add_argument("--external-stack-estimate-usd", type=float, default=450.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_reputation_4in1_tco_usd(
            yelp_calls=args.yelp_calls,
            tripadvisor_calls=args.tripadvisor_calls,
            trustpilot_calls=args.trustpilot_calls,
            gmaps_calls=args.gmaps_calls,
            external_stack_estimate_usd=args.external_stack_estimate_usd,
        )
    else:
        out = migrate_reputation_call(args.platform, args.action, json.loads(args.input))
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
