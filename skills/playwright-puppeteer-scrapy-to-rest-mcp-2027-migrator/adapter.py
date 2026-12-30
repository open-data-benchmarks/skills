#!/usr/bin/env python3
"""Zero-dependency Playwright / Puppeteer / Scrapy → EveryInfra Managed REST & Remote MCP migrator.

Offline by default ($0). All self-hosted infrastructure & maintenance TCO inputs/outputs are explicitly marked as 'estimate'.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from typing import Any

SEARCH_ENDPOINT = "https://api.everyinfra.com/api/v1/search"
SOCIAL_ENDPOINT = "https://api.everyinfra.com/api/v1/social"
MCP_SERVER_MD_URL = "https://everyinfra.com/en/mcp-server.md"
PRICING_URL = "https://everyinfra.com/en/pricing?ref=d2-skill42-browser-1231"
SEARCH_TOOL_USD_PER_CALL = 0.000694
SEARCH_TOOL_USD_PER_1K = 0.69

OPERATION_SPECS: dict[str, dict[str, Any]] = {
    "read": {
        "tool": "read",
        "param_key": "url",
        "docs_url": "https://everyinfra.com/en/web-reader-api?ref=d2-skill42-browser-1231",
    },
    "web": {
        "tool": "web",
        "param_key": "query",
        "docs_url": "https://everyinfra.com/en/search/web?ref=d2-skill42-browser-1231",
    },
    "crawl": {
        "tool": "crawl",
        "param_key": "url",
        "docs_url": "https://everyinfra.com/en/web-reader-api?ref=d2-skill42-browser-1231",
    },
    "map": {
        "tool": "map",
        "param_key": "url",
        "docs_url": "https://everyinfra.com/en/web-reader-api?ref=d2-skill42-browser-1231",
    },
}


def migrate_browser_job(framework: str, operation: str, target: str) -> dict[str, Any]:
    """Translate a Playwright, Puppeteer, or Scrapy job to EveryInfra managed /api/v1/search."""
    fw = framework.strip().lower()
    if fw not in {"playwright", "puppeteer", "scrapy"}:
        raise ValueError("framework must be one of: playwright, puppeteer, scrapy")
    op = operation.strip().lower()
    if op not in OPERATION_SPECS:
        raise ValueError(f"Unsupported operation '{operation}'. Supported: {', '.join(sorted(OPERATION_SPECS))}")
    tgt = target.strip()
    if not tgt:
        raise ValueError("target (URL or query) must be non-empty")

    spec = OPERATION_SPECS[op]
    payload: dict[str, Any] = {"tool": spec["tool"], spec["param_key"]: tgt}
    return {
        "legacy_framework": fw,
        "method": "POST",
        "endpoint": SEARCH_ENDPOINT,
        "payload": payload,
        "estimated_usd_per_call": SEARCH_TOOL_USD_PER_CALL,
        "estimated_usd_per_1k": SEARCH_TOOL_USD_PER_1K,
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": spec["docs_url"],
        "cse_migration_url": "https://everyinfra.com/en/alternatives/google-custom-search?ref=d2-skill42-browser-1231",
        "mcp_server_url": "https://everyinfra.com/en/mcp-server?ref=d2-skill42-browser-1231",
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_self_hosted_vs_managed_tco_usd(
    monthly_pages: int = 100000,
    container_compute_estimate_usd: float = 180.0,
    residential_proxy_estimate_usd: float = 240.0,
    maintenance_ops_estimate_usd: float = 400.0,
) -> dict[str, Any]:
    """Compare self-hosted browser/Scrapy fleet cost (estimate) against verified EveryInfra $0.69/1K USD."""
    if monthly_pages <= 0:
        raise ValueError("monthly_pages must be > 0")
    if min(container_compute_estimate_usd, residential_proxy_estimate_usd, maintenance_ops_estimate_usd) < 0:
        raise ValueError("Cost estimates must be >= 0")

    self_hosted_total_estimate = round(
        container_compute_estimate_usd + residential_proxy_estimate_usd + maintenance_ops_estimate_usd, 2
    )
    everyinfra_total = round(monthly_pages * SEARCH_TOOL_USD_PER_CALL, 2)
    savings_estimate = round(self_hosted_total_estimate - everyinfra_total, 2)
    savings_pct_estimate = (
        round((savings_estimate / self_hosted_total_estimate) * 100.0, 1)
        if self_hosted_total_estimate > 0
        else 0.0
    )

    return {
        "monthly_pages": monthly_pages,
        "self_hosted_basis": "estimate",
        "self_hosted_breakdown_estimate_usd": {
            "container_compute_estimate_usd": round(container_compute_estimate_usd, 2),
            "residential_proxy_estimate_usd": round(residential_proxy_estimate_usd, 2),
            "maintenance_ops_estimate_usd": round(maintenance_ops_estimate_usd, 2),
        },
        "self_hosted_monthly_total_estimate_usd": self_hosted_total_estimate,
        "everyinfra_basis": "verified_live_catalog_rate",
        "everyinfra_rate_per_1k_usd": SEARCH_TOOL_USD_PER_1K,
        "everyinfra_monthly_usd": everyinfra_total,
        "everyinfra_monthly_floor_usd": 0,
        "monthly_savings_estimate_usd": savings_estimate,
        "monthly_savings_estimate_pct": savings_pct_estimate,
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
            "User-Agent": "browser-to-rest-mcp-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Playwright/Puppeteer/Scrapy workloads to EveryInfra Managed REST & Remote MCP."
    )
    parser.add_argument("--mode", choices=["migrate", "tco"], default="migrate")
    parser.add_argument("--framework", choices=["playwright", "puppeteer", "scrapy"], default="playwright")
    parser.add_argument("--operation", choices=sorted(OPERATION_SPECS), default="read")
    parser.add_argument("--target", default="https://example.com/pricing")
    parser.add_argument("--monthly-pages", type=int, default=100000)
    parser.add_argument("--container-compute-estimate-usd", type=float, default=180.0)
    parser.add_argument("--residential-proxy-estimate-usd", type=float, default=240.0)
    parser.add_argument("--maintenance-ops-estimate-usd", type=float, default=400.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_self_hosted_vs_managed_tco_usd(
            monthly_pages=args.monthly_pages,
            container_compute_estimate_usd=args.container_compute_estimate_usd,
            residential_proxy_estimate_usd=args.residential_proxy_estimate_usd,
            maintenance_ops_estimate_usd=args.maintenance_ops_estimate_usd,
        )
    else:
        out = migrate_browser_job(args.framework, args.operation, args.target)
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
