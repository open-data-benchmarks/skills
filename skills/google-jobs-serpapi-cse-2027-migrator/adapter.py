#!/usr/bin/env python3
"""Zero-dependency migration adapter for Google Jobs (SerpApi -> EveryInfra google_jobs)
and Google Custom Search JSON API (2027-01-01 shutdown -> EveryInfra /api/v1/search).

Standard library only. Defaults to deterministic offline dry-run; pass --live with
EVERYINFRA_API_KEY to send a real request.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from typing import Any

SOCIAL_ENDPOINT = "https://api.everyinfra.com/api/v1/social"
SEARCH_ENDPOINT = "https://api.everyinfra.com/api/v1/search"
GOOGLE_JOBS_PER_1K_USD = 0.60  # $0.000597/call live catalog verified 2026-12-31
SERPAPI_BENCHMARK_PER_1K_USD = 15.00
SEARCH_PER_1K_USD = 0.6944  # $0.000694/call
GOOGLE_CSE_PER_1K_USD = 5.00
REF_CODE = "d2-skill29-jobs-1231"


def build_google_jobs_search_request(
    keyword: str,
    location: str | None = None,
    gl: str | None = None,
    hl: str | None = None,
    monthly_calls: int = 10_000,
) -> dict[str, Any]:
    if not keyword or not keyword.strip():
        raise ValueError("keyword is required for google_jobs/search")
    params: dict[str, Any] = {"keyword": keyword.strip()}
    if location:
        params["location"] = location.strip()
    if gl:
        params["gl"] = gl.strip().lower()
    if hl:
        params["hl"] = hl.strip().lower()
    ei_usd = round((monthly_calls / 1000.0) * GOOGLE_JOBS_PER_1K_USD, 2)
    serpapi_usd = round((monthly_calls / 1000.0) * SERPAPI_BENCHMARK_PER_1K_USD, 2)
    return {
        "endpoint": SOCIAL_ENDPOINT,
        "method": "POST",
        "payload": {"platform": "google_jobs", "action": "search", "params": params},
        "tco_estimate_usd": {
            "monthly_calls": monthly_calls,
            "everyinfra_usd": ei_usd,
            "serpapi_reference_usd": serpapi_usd,
            "monthly_savings_usd": round(serpapi_usd - ei_usd, 2),
            "cost_ratio": "25x cheaper ($0.60/1K vs $15.00/1K)",
            "billing_note": "USD pay-as-you-go, $0/mo subscription. Failed synchronous calls are not charged.",
        },
        "docs_url": f"https://everyinfra.com/en/google-jobs-api?ref={REF_CODE}",
    }


def build_google_jobs_detail_request(job_id: str) -> dict[str, Any]:
    if not job_id or not job_id.strip():
        raise ValueError("job_id is required for google_jobs/job_detail")
    return {
        "endpoint": SOCIAL_ENDPOINT,
        "method": "POST",
        "payload": {
            "platform": "google_jobs",
            "action": "job_detail",
            "params": {"job_id": job_id.strip()},
        },
        "rate_usd_per_1k": GOOGLE_JOBS_PER_1K_USD,
        "billing_note": "USD pay-as-you-go, $0/mo subscription. Failed synchronous calls are not charged.",
        "docs_url": f"https://everyinfra.com/en/google-jobs-api?ref={REF_CODE}",
    }


def build_cse_migration_request(
    query: str,
    num: int = 10,
    site_search: str | None = None,
    monthly_calls: int = 50_000,
) -> dict[str, Any]:
    if not query or not query.strip():
        raise ValueError("query is required for Google CSE migration")
    q = query.strip()
    if site_search and f"site:{site_search.strip()}" not in q:
        q = f"site:{site_search.strip()} {q}"
    clamped_num = max(1, min(int(num), 100))
    ei_usd = round((monthly_calls / 1000.0) * SEARCH_PER_1K_USD, 2)
    cse_usd = round((monthly_calls / 1000.0) * GOOGLE_CSE_PER_1K_USD, 2)
    return {
        "endpoint": SEARCH_ENDPOINT,
        "method": "POST",
        "payload": {"tool": "web", "params": {"query": q, "num": clamped_num}},
        "tco_estimate_usd": {
            "monthly_calls": monthly_calls,
            "everyinfra_usd": ei_usd,
            "google_cse_legacy_usd": cse_usd,
            "monthly_savings_usd": round(cse_usd - ei_usd, 2),
            "daily_cap": "None (replaces Google CSE 10,000 queries/day hard limit)",
            "billing_note": "USD pay-as-you-go, $0/mo subscription. Failed synchronous calls are not charged.",
        },
        "docs_url": f"https://everyinfra.com/en/alternatives/google-custom-search?ref={REF_CODE}",
    }


def execute_live(request_plan: dict[str, Any], api_key: str | None = None) -> dict[str, Any]:
    key = (api_key or os.environ.get("EVERYINFRA_API_KEY", "")).strip()
    if not key:
        raise RuntimeError(
            f"EVERYINFRA_API_KEY is required for --live mode. Get a no-signup prepaid key from $10 USD: https://everyinfra.com/en/prepaid?ref={REF_CODE}"
        )
    req = urllib.request.Request(
        request_plan["endpoint"],
        data=json.dumps(request_plan["payload"]).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return {"http_status": resp.status, "response": json.loads(resp.read().decode("utf-8"))}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Google Jobs & Google CSE 2027 migration adapter (offline dry-run by default).")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_js = sub.add_parser("jobs-search", help="Translate SerpApi google_jobs search params")
    p_js.add_argument("--q", "--keyword", dest="keyword", required=True)
    p_js.add_argument("--location", default=None)
    p_js.add_argument("--gl", default=None)
    p_js.add_argument("--hl", default=None)
    p_js.add_argument("--monthly-calls", type=int, default=10_000)
    p_js.add_argument("--live", action="store_true")

    p_jd = sub.add_parser("jobs-detail", help="Build google_jobs/job_detail request by job_id")
    p_jd.add_argument("--job-id", required=True)
    p_jd.add_argument("--live", action="store_true")

    p_cse = sub.add_parser("cse-migrate", help="Translate Google CSE customsearch/v1 query")
    p_cse.add_argument("--q", "--query", dest="query", required=True)
    p_cse.add_argument("--num", type=int, default=10)
    p_cse.add_argument("--site-search", default=None)
    p_cse.add_argument("--monthly-calls", type=int, default=50_000)
    p_cse.add_argument("--live", action="store_true")

    ns = ap.parse_args(argv)
    if ns.cmd == "jobs-search":
        plan = build_google_jobs_search_request(ns.keyword, ns.location, ns.gl, ns.hl, ns.monthly_calls)
    elif ns.cmd == "jobs-detail":
        plan = build_google_jobs_detail_request(ns.job_id)
    else:
        plan = build_cse_migration_request(ns.query, ns.num, ns.site_search, ns.monthly_calls)

    out = execute_live(plan) if ns.live else {"mode": "dry-run", **plan}
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
