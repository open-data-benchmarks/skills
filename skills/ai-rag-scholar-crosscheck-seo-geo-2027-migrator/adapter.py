#!/usr/bin/env python3
"""Zero-dependency AI RAG Anti-Hallucination Search (17 tools) & SEO/GEO (20 platforms / 71 caps) migrator.

Offline by default ($0). External SaaS seat / self-hosted comparison costs are explicitly tagged as 'estimate'.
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
PRICING_MD_URL = "https://everyinfra.com/en/pricing.md"
MCP_SERVER_MD_URL = "https://everyinfra.com/en/mcp-server.md"
SEO_GEO_HUB_URL = "https://everyinfra.com/market/search-seo?ref=d2-skill44-raggeo-1231"

RAG_TOOL_SPECS: dict[str, dict[str, Any]] = {
    "scholar": {"usd_per_call": 0.000694, "usd_per_1k": 0.69, "param": "query"},
    "web": {"usd_per_call": 0.000694, "usd_per_1k": 0.69, "param": "query"},
    "news": {"usd_per_call": 0.000694, "usd_per_1k": 0.69, "param": "query"},
    "read": {"usd_per_call": 0.000694, "usd_per_1k": 0.69, "param": "url"},
    "semantic": {"usd_per_call": 0.000694, "usd_per_1k": 0.69, "param": "query"},
    "forum": {"usd_per_call": 0.000694, "usd_per_1k": 0.69, "param": "query"},
    "crosscheck": {"usd_per_call": 0.002778, "usd_per_1k": 2.78, "param": "query"},
}

SEO_GEO_SPECS: dict[str, dict[str, Any]] = {
    "keywords": {
        "docs_url": "https://everyinfra.com/en/keywords-api?ref=d2-skill44-raggeo-1231",
        "mode": "sync",
        "actions": {
            "ideas": {"usd_per_call": 0.040806, "req": "keyword"},
            "search_volume": {"usd_per_call": 0.153000, "req": "keyword"},
            "overview": {"usd_per_call": 0.163000, "req": "keyword"},
            "difficulty": {"usd_per_call": 0.224403, "req": "keyword"},
            "intent": {"usd_per_call": 0.224403, "req": "keyword"},
        },
    },
    "seo_domains": {
        "docs_url": "https://everyinfra.com/en/seo-domains-api?ref=d2-skill44-raggeo-1231",
        "mode": "sync",
        "actions": {
            "overview": {"usd_per_call": 0.020611, "req": "domain"},
            "ranked_keywords": {"usd_per_call": 0.040806, "req": "domain"},
            "competitors": {"usd_per_call": 0.040806, "req": "domain"},
            "keyword_intersection": {"usd_per_call": 0.040806, "req": "domain"},
        },
    },
    "backlinks": {
        "docs_url": "https://everyinfra.com/en/backlinks-api?ref=d2-skill44-raggeo-1231",
        "mode": "sync",
        "actions": {
            "summary": {"usd_per_call": 0.040875, "req": "target"},
            "list": {"usd_per_call": 0.047000, "req": "target"},
            "referring_domains": {"usd_per_call": 0.047000, "req": "target"},
            "bulk_counts": {"usd_per_call": 0.102000, "req": "targets"},
        },
    },
    "ai_answers": {
        "docs_url": SEO_GEO_HUB_URL,
        "mode": "async",
        "actions": {
            "answer": {"usd_per_call": 0.001250, "req": "prompt"},
        },
    },
}


def build_rag_search_call(tool: str, query_or_url: str) -> dict[str, Any]:
    """Build an EveryInfra /api/v1/search request for RAG grounding or crosscheck verification."""
    t = tool.strip().lower()
    if t not in RAG_TOOL_SPECS:
        raise ValueError(f"Unsupported RAG tool '{tool}'. Supported: {', '.join(sorted(RAG_TOOL_SPECS))}")
    val = query_or_url.strip()
    if not val:
        raise ValueError("query_or_url must be non-empty")

    meta = RAG_TOOL_SPECS[t]
    return {
        "ai_search_tools_total": 17,
        "execution_mode": "sync",
        "method": "POST",
        "endpoint": SEARCH_ENDPOINT,
        "payload": {"tool": t, meta["param"]: val},
        "estimated_usd_per_call": meta["usd_per_call"],
        "estimated_usd_per_1k": meta["usd_per_1k"],
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": "https://everyinfra.com/en/search/web?ref=d2-skill44-raggeo-1231",
        "pricing_md_url": PRICING_MD_URL,
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def build_seo_geo_call(platform: str, action: str, target: str) -> dict[str, Any]:
    """Build an EveryInfra /api/v1/social request for SEO/GEO visibility or AI answer monitoring."""
    plat = platform.strip().lower()
    if plat not in SEO_GEO_SPECS:
        raise ValueError(f"Unsupported SEO/GEO platform '{platform}'. Supported: {', '.join(sorted(SEO_GEO_SPECS))}")
    p_meta = SEO_GEO_SPECS[plat]
    act = action.strip().lower()
    if act not in p_meta["actions"]:
        raise ValueError(f"Unsupported action '{action}' for '{plat}'. Supported: {', '.join(sorted(p_meta['actions']))}")
    val = target.strip()
    if not val:
        raise ValueError("target must be non-empty")

    a_meta = p_meta["actions"][act]
    return {
        "seo_geo_catalog": {"platforms": 20, "capabilities": 71, "sync": 64, "async": 7},
        "execution_mode": p_meta["mode"],
        "method": "POST",
        "endpoint": SOCIAL_ENDPOINT,
        "payload": {
            "platform": plat,
            "action": act,
            "params": {a_meta["req"]: val},
        },
        "estimated_usd_per_call": a_meta["usd_per_call"],
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": p_meta["docs_url"],
        "seo_geo_hub_url": SEO_GEO_HUB_URL,
        "pricing_md_url": PRICING_MD_URL,
        "mcp_spec_url": MCP_SERVER_MD_URL,
    }


def estimate_rag_seo_geo_tco_usd(
    rag_search_calls: int = 30000,
    crosscheck_calls: int = 5000,
    ai_answer_calls: int = 10000,
    seo_domain_calls: int = 200,
    external_saas_estimate_usd: float = 598.0,
) -> dict[str, Any]:
    """Compare external RAG + SEO/GEO SaaS seats (estimate) against verified EveryInfra USD rates."""
    if min(rag_search_calls, crosscheck_calls, ai_answer_calls, seo_domain_calls) < 0:
        raise ValueError("Call counts must be >= 0")

    rag_usd = round(rag_search_calls * 0.000694, 2)
    cc_usd = round(crosscheck_calls * 0.002778, 2)
    ai_usd = round(ai_answer_calls * 0.001250, 2)
    dom_usd = round(seo_domain_calls * 0.040806, 2)
    ei_total = round(rag_usd + cc_usd + ai_usd + dom_usd, 2)
    savings_est = round(external_saas_estimate_usd - ei_total, 2)
    savings_pct_est = (
        round((savings_est / external_saas_estimate_usd) * 100.0, 1)
        if external_saas_estimate_usd > 0
        else 0.0
    )

    return {
        "ai_search_tools_total": 17,
        "seo_geo_platforms": 20,
        "seo_geo_capabilities": 71,
        "seo_geo_sync": 64,
        "seo_geo_async": 7,
        "external_comparison_basis": "estimate",
        "external_saas_monthly_estimate_usd": round(external_saas_estimate_usd, 2),
        "everyinfra_basis": "verified_live_catalog_rate",
        "everyinfra_breakdown_usd": {
            "rag_search_tools_069_per_1k": rag_usd,
            "crosscheck_278_per_1k": cc_usd,
            "ai_answers_async_125_per_1k": ai_usd,
            "seo_domains_sync": dom_usd,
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
            "User-Agent": "rag-crosscheck-seo-geo-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="AI RAG Anti-Hallucination Search (17 tools) & SEO/GEO (20/71) migrator."
    )
    parser.add_argument("--mode", choices=["rag", "seo-geo", "tco"], default="tco")
    parser.add_argument("--tool", choices=sorted(RAG_TOOL_SPECS), default="crosscheck")
    parser.add_argument("--query", default="Google Custom Search JSON API sunset date 2027")
    parser.add_argument("--platform", choices=sorted(SEO_GEO_SPECS), default="seo_domains")
    parser.add_argument("--action", default="overview")
    parser.add_argument("--target", default="everyinfra.com")
    parser.add_argument("--rag-search-calls", type=int, default=30000)
    parser.add_argument("--crosscheck-calls", type=int, default=5000)
    parser.add_argument("--ai-answer-calls", type=int, default=10000)
    parser.add_argument("--seo-domain-calls", type=int, default=200)
    parser.add_argument("--external-saas-estimate-usd", type=float, default=598.0)
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "tco":
        out = estimate_rag_seo_geo_tco_usd(
            rag_search_calls=args.rag_search_calls,
            crosscheck_calls=args.crosscheck_calls,
            ai_answer_calls=args.ai_answer_calls,
            seo_domain_calls=args.seo_domain_calls,
            external_saas_estimate_usd=args.external_saas_estimate_usd,
        )
    elif args.mode == "rag":
        out = build_rag_search_call(args.tool, args.query)
        if args.execute:
            key = os.environ.get("EVERYINFRA_API_KEY", "").strip()
            if not key:
                print("ERROR: EVERYINFRA_API_KEY is required when --execute is set.", file=sys.stderr)
                return 2
            out["live_response"] = execute_live(out, key)
    else:
        out = build_seo_geo_call(args.platform, args.action, args.target)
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
