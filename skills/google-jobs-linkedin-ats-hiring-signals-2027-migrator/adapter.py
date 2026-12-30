#!/usr/bin/env python3
"""Zero-dependency 3-in-1 Hiring Signals migrator (google_jobs 2, linkedin 18, ats_jobs 17) to EveryInfra USD API.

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
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill36-jobs-1231"

PLATFORM_SPECS: dict[str, dict[str, Any]] = {
    "google_jobs": {
        "capabilities_count": 2,
        "docs_url": "https://everyinfra.com/en/google-jobs-api?ref=d2-skill36-jobs-1231",
        "actions": {
            "search": {"usd_per_call": 0.000597, "usd_per_1k": 0.60, "req": "keyword"},
            "job_detail": {"usd_per_call": 0.000597, "usd_per_1k": 0.60, "req": "job_id"},
        },
    },
    "linkedin": {
        "capabilities_count": 18,
        "docs_url": "https://everyinfra.com/en/linkedin-api?ref=d2-skill36-jobs-1231",
        "actions": {
            "jobs": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword"},
            "company_profile": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "company"},
            "profile_search": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "keyword"},
            "person_profile": {"usd_per_call": 0.000778, "usd_per_1k": 0.78, "req": "username"},
            "employees": {"usd_per_call": 0.000792, "usd_per_1k": 0.79, "req": "company"},
        },
    },
    "ats_jobs": {
        "capabilities_count": 17,
        "docs_url": "https://everyinfra.com/en/ats-jobs-api?ref=d2-skill36-jobs-1231",
        "actions": {
            "job_detail": {"usd_per_call": 0.000556, "usd_per_1k": 0.56, "req": "job_id"},
            "employers": {"usd_per_call": 0.003000, "usd_per_1k": 3.00, "req": None},
            "company_stats": {"usd_per_call": 0.006000, "usd_per_1k": 6.00, "req": "company"},
            "company_jobs": {"usd_per_call": 0.011194, "usd_per_1k": 11.19, "req": "company"},
            "compensation": {"usd_per_call": 0.011194, "usd_per_1k": 11.19, "req": "company"},
            "search": {"usd_per_call": 0.011194, "usd_per_1k": 11.19, "req": "keyword"},
            "recent_jobs": {"usd_per_call": 0.011194, "usd_per_1k": 11.19, "req": None},
        },
    },
}

ALIASES: dict[str, tuple[str, ...]] = {
    "keyword": ("keyword", "q", "query", "title"),
    "job_id": ("job_id", "jobId", "id"),
    "company": ("company", "companySlug", "company_name", "employer"),
    "username": ("username", "handle", "publicIdentifier"),
}

PASSTHROUGH_OPTIONALS = (
    "country",
    "language",
    "location",
    "page_token",
    "posted_within",
    "remote_only",
    "employment_type",
    "seniority",
    "current_company",
    "ats",
    "department",
    "workplace_type",
    "category",
    "companies",
    "since_days",
    "currency",
    "min_salary",
    "keyword",
)


def migrate_hiring_signal_call(platform: str, action: str, source_input: dict[str, Any]) -> dict[str, Any]:
    """Translate a legacy Google Jobs / LinkedIn / ATS scraper call to EveryInfra /api/v1/social."""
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


def estimate_hiring_signals_tco_usd(
    google_jobs_calls: int = 20000,
    linkedin_calls: int = 20000,
    ats_company_calls: int = 2000,
    ats_detail_calls: int = 5000,
    saas_monthly_usd: float = 499.0,
) -> dict[str, Any]:
    """Compare GTM hiring-signal SaaS subscriptions against EveryInfra 3-in-1 USD pay-as-you-go."""
    if min(google_jobs_calls, linkedin_calls, ats_company_calls, ats_detail_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    gj_usd = round(google_jobs_calls * 0.000597, 2)
    li_usd = round(linkedin_calls * 0.000556, 2)
    ats_co_usd = round(ats_company_calls * 0.011194, 2)
    ats_det_usd = round(ats_detail_calls * 0.000556, 2)
    ei_total = round(gj_usd + li_usd + ats_co_usd + ats_det_usd, 2)
    savings = round(saas_monthly_usd - ei_total, 2)
    savings_pct = round((savings / saas_monthly_usd) * 100.0, 1) if saas_monthly_usd > 0 else 0.0

    return {
        "total_endpoints_3in1": 37,
        "breakdown_usd": {
            "google_jobs_2_caps": gj_usd,
            "linkedin_18_caps": li_usd,
            "ats_jobs_company_queries": ats_co_usd,
            "ats_jobs_detail_queries": ats_det_usd,
        },
        "total_monthly_calls": google_jobs_calls + linkedin_calls + ats_company_calls + ats_detail_calls,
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
            "User-Agent": "hiring-signals-3in1-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Google Jobs + LinkedIn + ATS Jobs hiring-signal pipelines to EveryInfra USD API."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--platform", choices=sorted(PLATFORM_SPECS), default="google_jobs")
    parser.add_argument("--action", default="search")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--google-jobs-calls", type=int, default=20000)
    parser.add_argument("--linkedin-calls", type=int, default=20000)
    parser.add_argument("--ats-company-calls", type=int, default=2000)
    parser.add_argument("--ats-detail-calls", type=int, default=5000)
    parser.add_argument("--saas-monthly-usd", type=float, default=499.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_hiring_signals_tco_usd(
            google_jobs_calls=args.google_jobs_calls,
            linkedin_calls=args.linkedin_calls,
            ats_company_calls=args.ats_company_calls,
            ats_detail_calls=args.ats_detail_calls,
            saas_monthly_usd=args.saas_monthly_usd,
        )
    else:
        out = migrate_hiring_signal_call(args.platform, args.action, json.loads(args.input))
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
