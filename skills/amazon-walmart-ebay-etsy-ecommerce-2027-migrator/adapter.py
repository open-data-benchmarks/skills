#!/usr/bin/env python3
"""Zero-dependency 4-in-1 e-commerce migrator (Amazon 20, Walmart 11, eBay 10, Etsy 6) to EveryInfra USD API.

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
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill33-ecom-1231"

MARKETPLACE_META: dict[str, dict[str, Any]] = {
    "amazon": {
        "capabilities_count": 20,
        "docs_url": "https://everyinfra.com/en/amazon-api?ref=d2-skill33-ecom-1231",
        "actions": {
            "search": {"usd_per_call": 0.002236, "usd_per_1k": 2.24, "req": "keyword"},
            "profile": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "bestsellers": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
        },
    },
    "walmart": {
        "capabilities_count": 11,
        "docs_url": "https://everyinfra.com/en/walmart-api?ref=d2-skill33-ecom-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "product_detail": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "seller_products": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "seller_id"},
        },
    },
    "ebay": {
        "capabilities_count": 10,
        "docs_url": "https://everyinfra.com/en/ebay-api?ref=d2-skill33-ecom-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "sold": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "product_detail": {"usd_per_call": 0.000958, "usd_per_1k": 0.96, "req": "url"},
            "seller_profile": {"usd_per_call": 0.000667, "usd_per_1k": 0.67, "req": "seller"},
        },
    },
    "etsy": {
        "capabilities_count": 6,
        "docs_url": "https://everyinfra.com/en/etsy-api?ref=d2-skill33-ecom-1231",
        "actions": {
            "search": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "keyword"},
            "product_detail": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "url"},
            "reviews": {"usd_per_call": 0.001389, "usd_per_1k": 1.39, "req": "shop"},
            "shop_listings": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "shop"},
        },
    },
}

ALIAS_KEYS: dict[str, tuple[str, ...]] = {
    "keyword": ("keyword", "q", "query", "search_term"),
    "url": ("url", "product_url", "item_url", "productUrl"),
    "seller_id": ("seller_id", "sellerId"),
    "seller": ("seller", "username", "store"),
    "shop": ("shop", "shop_name", "shopName"),
}

PASSTHROUGH_OPTIONALS = (
    "domain",
    "lang",
    "page_token",
    "limit",
    "sort",
    "days",
    "min_price",
    "max_price",
    "condition",
    "country",
    "currency",
    "sold_only",
    "site",
    "fast",
)


def migrate_ecommerce_call(
    marketplace: str,
    task: str,
    source_input: dict[str, Any],
) -> dict[str, Any]:
    """Translate a legacy single-platform e-commerce request into EveryInfra POST /api/v1/social."""
    mp = marketplace.strip().lower()
    if mp not in MARKETPLACE_META:
        raise ValueError(f"Unsupported marketplace '{marketplace}'. Supported: {', '.join(sorted(MARKETPLACE_META))}")
    mp_meta = MARKETPLACE_META[mp]
    act = task.strip().lower()
    if act not in mp_meta["actions"]:
        raise ValueError(f"Unsupported task '{task}' for '{mp}'. Supported: {', '.join(sorted(mp_meta['actions']))}")

    act_meta = mp_meta["actions"][act]
    req_field = act_meta["req"]
    req_val = None
    for alias in ALIAS_KEYS[req_field]:
        if source_input.get(alias) is not None and str(source_input[alias]).strip():
            req_val = str(source_input[alias]).strip()
            break
    if not req_val:
        raise ValueError(f"{mp}/{act} requires '{req_field}' (aliases: {', '.join(ALIAS_KEYS[req_field])}).")

    params: dict[str, Any] = {req_field: req_val}
    for opt in PASSTHROUGH_OPTIONALS:
        if source_input.get(opt) is not None and opt != req_field:
            params[opt] = source_input[opt]

    return {
        "marketplace": mp,
        "marketplace_capabilities_count": mp_meta["capabilities_count"],
        "method": "POST",
        "endpoint": SOCIAL_ENDPOINT,
        "payload": {
            "platform": mp,
            "action": act,
            "params": params,
        },
        "estimated_usd_per_call": act_meta["usd_per_call"],
        "estimated_usd_per_1k": act_meta["usd_per_1k"],
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": mp_meta["docs_url"],
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_4in1_tco_usd(
    amazon_calls: int = 20000,
    walmart_calls: int = 15000,
    ebay_calls: int = 15000,
    etsy_calls: int = 10000,
    vendor_subscriptions_usd: float = 297.0,
) -> dict[str, Any]:
    """Compare fragmented multi-vendor monthly subscriptions against EveryInfra 4-in-1 pay-as-you-go USD."""
    if min(amazon_calls, walmart_calls, ebay_calls, etsy_calls) < 0:
        raise ValueError("Call volumes must be >= 0")

    amazon_usd = round(amazon_calls * 0.001389, 2)
    walmart_usd = round(walmart_calls * 0.001389, 2)
    ebay_usd = round(ebay_calls * 0.000958, 2)
    etsy_usd = round(etsy_calls * 0.000556, 2)
    total_ei_usd = round(amazon_usd + walmart_usd + ebay_usd + etsy_usd, 2)
    savings_usd = round(vendor_subscriptions_usd - total_ei_usd, 2)
    savings_pct = (
        round((savings_usd / vendor_subscriptions_usd) * 100.0, 1)
        if vendor_subscriptions_usd > 0
        else 0.0
    )

    return {
        "total_endpoints_4in1": 47,
        "breakdown_usd": {
            "amazon_20_caps": amazon_usd,
            "walmart_11_caps": walmart_usd,
            "ebay_10_caps": ebay_usd,
            "etsy_6_caps": etsy_usd,
        },
        "total_monthly_calls": amazon_calls + walmart_calls + ebay_calls + etsy_calls,
        "multi_vendor_monthly_usd": round(vendor_subscriptions_usd, 2),
        "everyinfra_monthly_usd": total_ei_usd,
        "everyinfra_monthly_floor_usd": 0,
        "monthly_savings_usd": savings_usd,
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
            "User-Agent": "ecommerce-4in1-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Amazon/Walmart/eBay/Etsy scrapers to EveryInfra 4-in-1 USD pay-as-you-go API."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--marketplace", choices=sorted(MARKETPLACE_META), default="amazon")
    parser.add_argument("--task", default="reviews")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--amazon-calls", type=int, default=20000)
    parser.add_argument("--walmart-calls", type=int, default=15000)
    parser.add_argument("--ebay-calls", type=int, default=15000)
    parser.add_argument("--etsy-calls", type=int, default=10000)
    parser.add_argument("--vendor-subscriptions-usd", type=float, default=297.0)
    parser.add_argument("--execute", action="store_true", help="Run live call using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_4in1_tco_usd(
            amazon_calls=args.amazon_calls,
            walmart_calls=args.walmart_calls,
            ebay_calls=args.ebay_calls,
            etsy_calls=args.etsy_calls,
            vendor_subscriptions_usd=args.vendor_subscriptions_usd,
        )
    else:
        out = migrate_ecommerce_call(args.marketplace, args.task, json.loads(args.input))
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
