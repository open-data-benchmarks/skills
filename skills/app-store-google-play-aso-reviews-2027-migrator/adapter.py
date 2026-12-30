#!/usr/bin/env python3
"""Zero-dependency App Store (13) & Google Play (20) ASO & Reviews migrator to EveryInfra USD pay-as-you-go API.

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
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill34-aso-1231"

STORE_SPECS: dict[str, dict[str, Any]] = {
    "app_store": {
        "capabilities_count": 13,
        "docs_url": "https://everyinfra.com/en/app-store-api?ref=d2-skill34-aso-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "app_id"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "app_id"},
            "top_chart": {"usd_per_call": 0.003194, "usd_per_1k": 3.19, "req": None},
            "keywords_for_app": {"usd_per_call": 0.011514, "usd_per_1k": 11.51, "req": "app_id"},
            "competitors": {"usd_per_call": 0.011514, "usd_per_1k": 11.51, "req": "app_id"},
            "bulk_metrics": {"usd_per_call": 0.011514, "usd_per_1k": 11.51, "req": "app_ids"},
        },
    },
    "google_play": {
        "capabilities_count": 20,
        "docs_url": "https://everyinfra.com/en/google-play-api?ref=d2-skill34-aso-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "app_id"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "app_id"},
            "games": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": None},
            "books": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword"},
            "keywords_for_app": {"usd_per_call": 0.011514, "usd_per_1k": 11.51, "req": "app_id"},
            "competitors": {"usd_per_call": 0.011514, "usd_per_1k": 11.51, "req": "app_id"},
            "bulk_metrics": {"usd_per_call": 0.011514, "usd_per_1k": 11.51, "req": "app_ids"},
        },
    },
}

ALIASES: dict[str, tuple[str, ...]] = {
    "keyword": ("keyword", "term", "q", "query"),
    "app_id": ("app_id", "appId", "product_id", "trackId", "packageName", "id"),
    "app_ids": ("app_ids", "appIds", "ids"),
}

PASSTHROUGH_OPTIONALS = (
    "country",
    "language",
    "page_token",
    "sort",
    "chart",
    "category",
    "category_id",
    "device",
    "limit",
    "keyword",
)


def migrate_aso_call(store: str, action: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate a legacy App Store / Google Play scraper or ASO call into EveryInfra /api/v1/social."""
    st = store.strip().lower()
    if st not in STORE_SPECS:
        raise ValueError(f"Unsupported store '{store}'. Supported: {', '.join(sorted(STORE_SPECS))}")
    st_meta = STORE_SPECS[st]
    act = action.strip().lower()
    if act not in st_meta["actions"]:
        raise ValueError(f"Unsupported action '{action}' for '{st}'. Supported: {', '.join(sorted(st_meta['actions']))}")

    act_meta = st_meta["actions"][act]
    req_field = act_meta["req"]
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
            raise ValueError(f"{st}/{act} requires '{req_field}' (aliases: {', '.join(ALIASES[req_field])}).")
        params[req_field] = val

    for opt in PASSTHROUGH_OPTIONALS:
        if source_input.get(opt) is not None and opt not in params:
            params[opt] = source_input[opt]
    if "gl" in source_input and "country" not in params:
        params["country"] = str(source_input["gl"])
    if "hl" in source_input and "language" not in params:
        params["language"] = str(source_input["hl"])

    return {
        "store": st,
        "store_capabilities_count": st_meta["capabilities_count"],
        "method": "POST",
        "endpoint": SOCIAL_ENDPOINT,
        "payload": {
            "platform": st,
            "action": act,
            "params": params,
        },
        "estimated_usd_per_call": act_meta["usd_per_call"],
        "estimated_usd_per_1k": act_meta["usd_per_1k"],
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": st_meta["docs_url"],
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_aso_tco_usd(
    review_calls: int = 20000,
    aso_keyword_calls: int = 500,
    chart_calls: int = 1000,
    saas_monthly_usd: float = 299.0,
) -> dict[str, Any]:
    """Compare monthly ASO SaaS subscriptions against EveryInfra dual-store USD pay-as-you-go."""
    if min(review_calls, aso_keyword_calls, chart_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    reviews_usd = round(review_calls * 0.001389, 2)
    aso_usd = round(aso_keyword_calls * 0.011514, 2)
    charts_usd = round(chart_calls * 0.003194, 2)
    ei_total = round(reviews_usd + aso_usd + charts_usd, 2)
    savings = round(saas_monthly_usd - ei_total, 2)
    savings_pct = round((savings / saas_monthly_usd) * 100.0, 1) if saas_monthly_usd > 0 else 0.0

    return {
        "dual_store_endpoints": 33,
        "app_store_endpoints": 13,
        "google_play_endpoints": 20,
        "breakdown_usd": {
            "reviews_profile_search": reviews_usd,
            "aso_keywords_competitors": aso_usd,
            "top_charts": charts_usd,
        },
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
            "User-Agent": "app-store-google-play-aso-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate App Store (13) & Google Play (20) ASO/Reviews to EveryInfra USD pay-as-you-go API."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--store", choices=sorted(STORE_SPECS), default="app_store")
    parser.add_argument("--action", default="reviews")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--review-calls", type=int, default=20000)
    parser.add_argument("--aso-keyword-calls", type=int, default=500)
    parser.add_argument("--chart-calls", type=int, default=1000)
    parser.add_argument("--saas-monthly-usd", type=float, default=299.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_aso_tco_usd(
            review_calls=args.review_calls,
            aso_keyword_calls=args.aso_keyword_calls,
            chart_calls=args.chart_calls,
            saas_monthly_usd=args.saas_monthly_usd,
        )
    else:
        out = migrate_aso_call(args.store, args.action, json.loads(args.input))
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
