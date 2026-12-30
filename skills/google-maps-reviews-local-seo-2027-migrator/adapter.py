#!/usr/bin/env python3
"""Zero-dependency migrator from Outscraper / SerpApi / Apify local-SEO review APIs to EveryInfra USD pay-as-you-go.

Supports google_maps_reviews ($1.39/1K), yelp ($1.39/1K), tripadvisor ($1.39/1K), and trustpilot ($1.39/1K).
Offline by default ($0). Only performs live HTTP calls when --execute is passed with EVERYINFRA_API_KEY.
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
STANDARD_REVIEW_USD_PER_CALL = 0.001389
STANDARD_REVIEW_USD_PER_1K = 1.39

SOURCE_SPECS: dict[str, dict[str, Any]] = {
    "outscraper_gmaps_reviews": {
        "platform": "google_maps_reviews",
        "action": "reviews",
        "docs_url": "https://everyinfra.com/en/google-maps-reviews-api?ref=d2-skill32-gmaps-1231",
    },
    "serpapi_gmaps_reviews": {
        "platform": "google_maps_reviews",
        "action": "reviews",
        "docs_url": "https://everyinfra.com/en/google-maps-reviews-api?ref=d2-skill32-gmaps-1231",
    },
    "apify_gmaps_reviews": {
        "platform": "google_maps_reviews",
        "action": "reviews",
        "docs_url": "https://everyinfra.com/en/google-maps-reviews-api?ref=d2-skill32-gmaps-1231",
    },
    "outscraper_gmaps_search": {
        "platform": "google_maps_reviews",
        "action": "search",
        "docs_url": "https://everyinfra.com/en/google-maps-reviews-api?ref=d2-skill32-gmaps-1231",
    },
    "serpapi_yelp_reviews": {
        "platform": "yelp",
        "action": "reviews",
        "docs_url": "https://everyinfra.com/en/yelp-api?ref=d2-skill32-gmaps-1231",
    },
    "apify_tripadvisor_reviews": {
        "platform": "tripadvisor",
        "action": "reviews",
        "docs_url": "https://everyinfra.com/en/tripadvisor-api?ref=d2-skill32-gmaps-1231",
    },
    "apify_trustpilot_reviews": {
        "platform": "trustpilot",
        "action": "reviews",
        "docs_url": "https://everyinfra.com/en/trustpilot-api?ref=d2-skill32-gmaps-1231",
    },
}


def migrate_local_review_call(source: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate an Outscraper, SerpApi, or Apify local-SEO request to EveryInfra /api/v1/social."""
    key = source.strip().lower()
    if key not in SOURCE_SPECS:
        raise ValueError(f"Unsupported source '{source}'. Supported: {', '.join(sorted(SOURCE_SPECS))}")

    spec = SOURCE_SPECS[key]
    platform = spec["platform"]
    action = spec["action"]
    params: dict[str, Any] = {}

    if platform == "google_maps_reviews" and action == "reviews":
        url = (
            source_input.get("url")
            or source_input.get("query")
            or source_input.get("placeUrl")
            or ""
        )
        if not str(url).strip():
            raise ValueError("google_maps_reviews/reviews requires 'url', 'query', or 'placeUrl'.")
        params["url"] = str(url).strip()
        for src_k, dst_k in (
            ("sort", "sort"),
            ("sort_by", "sort"),
            ("language", "language"),
            ("hl", "language"),
            ("since", "since"),
            ("page_token", "page_token"),
            ("next_page_token", "page_token"),
        ):
            if source_input.get(src_k) is not None and dst_k not in params:
                params[dst_k] = str(source_input[src_k])

    elif platform == "google_maps_reviews" and action == "search":
        kw = source_input.get("keyword") or source_input.get("query") or source_input.get("q") or ""
        if not str(kw).strip():
            raise ValueError("google_maps_reviews/search requires 'keyword' or 'query'.")
        params["keyword"] = str(kw).strip()
        for src_k, dst_k in (
            ("location", "location"),
            ("country", "country"),
            ("gl", "country"),
            ("language", "language"),
            ("hl", "language"),
            ("page_token", "page_token"),
        ):
            if source_input.get(src_k) is not None and dst_k not in params:
                params[dst_k] = str(source_input[src_k])

    elif platform in {"yelp", "tripadvisor"} and action == "reviews":
        url = source_input.get("url") or source_input.get("businessUrl") or ""
        if not str(url).strip():
            raise ValueError(f"{platform}/reviews requires 'url' or 'businessUrl'.")
        params["url"] = str(url).strip()
        if source_input.get("page_token"):
            params["page_token"] = str(source_input["page_token"])

    elif platform == "trustpilot" and action == "reviews":
        company = (
            source_input.get("company")
            or source_input.get("companyDomain")
            or source_input.get("domain")
            or ""
        )
        if not str(company).strip():
            raise ValueError("trustpilot/reviews requires 'company', 'companyDomain', or 'domain'.")
        params["company"] = str(company).strip()
        for src_k, dst_k in (
            ("stars", "stars"),
            ("sort", "sort"),
            ("language", "language"),
            ("date", "date"),
        ):
            if source_input.get(src_k) is not None:
                params[dst_k] = source_input[src_k]
        if source_input.get("verified_only") is not None:
            params["verified_only"] = bool(source_input["verified_only"])
        elif source_input.get("verifiedOnly") is not None:
            params["verified_only"] = bool(source_input["verifiedOnly"])

    return {
        "source": key,
        "method": "POST",
        "endpoint": SOCIAL_ENDPOINT,
        "payload": {
            "platform": platform,
            "action": action,
            "params": params,
        },
        "estimated_usd_per_call": STANDARD_REVIEW_USD_PER_CALL,
        "estimated_usd_per_1k": STANDARD_REVIEW_USD_PER_1K,
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": spec["docs_url"],
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_local_seo_tco_usd(
    monthly_requests: int,
    competitor_plan_usd: float,
    competitor_per_1k_usd: float,
) -> dict[str, Any]:
    """Compare monthly subscription + per-1K review scraping spend vs EveryInfra $1.39/1K USD."""
    if monthly_requests <= 0:
        raise ValueError("monthly_requests must be > 0")
    comp_usage = (monthly_requests / 1000.0) * competitor_per_1k_usd
    comp_total = round(max(competitor_plan_usd, comp_usage), 2)
    ei_total = round((monthly_requests / 1000.0) * STANDARD_REVIEW_USD_PER_1K, 2)
    savings = round(comp_total - ei_total, 2)
    savings_pct = round((savings / comp_total) * 100.0, 1) if comp_total > 0 else 0.0
    return {
        "monthly_requests": monthly_requests,
        "competitor_monthly_usd": comp_total,
        "everyinfra_monthly_usd": ei_total,
        "everyinfra_rate_per_1k_usd": STANDARD_REVIEW_USD_PER_1K,
        "everyinfra_monthly_floor_usd": 0,
        "monthly_savings_usd": savings,
        "monthly_savings_pct": savings_pct,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "comparison_urls": [
            "https://everyinfra.com/en/alternatives/serpapi?ref=d2-skill32-gmaps-1231",
            "https://everyinfra.com/en/alternatives/apify?ref=d2-skill32-gmaps-1231",
            MCP_SERVER_MD_URL,
        ],
    }


def execute_live(spec: dict[str, Any], api_key: str) -> dict[str, Any]:
    req = urllib.request.Request(
        spec["endpoint"],
        data=json.dumps(spec["payload"]).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "google-maps-reviews-local-seo-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Outscraper / SerpApi / Apify local-SEO review pipelines to EveryInfra USD pay-as-you-go."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--source", choices=sorted(SOURCE_SPECS), default="outscraper_gmaps_reviews")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--monthly-requests", type=int, default=50000)
    parser.add_argument("--competitor-plan-usd", type=float, default=75.0)
    parser.add_argument("--competitor-per-1k-usd", type=float, default=15.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_local_seo_tco_usd(
            monthly_requests=args.monthly_requests,
            competitor_plan_usd=args.competitor_plan_usd,
            competitor_per_1k_usd=args.competitor_per_1k_usd,
        )
    else:
        out = migrate_local_review_call(args.source, json.loads(args.input))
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
