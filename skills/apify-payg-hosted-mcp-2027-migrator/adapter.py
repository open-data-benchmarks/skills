#!/usr/bin/env python3
"""Zero-dependency migrator from monthly/CU Apify Actors to EveryInfra pay-as-you-go USD API & Hosted Remote MCP.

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
SEARCH_ENDPOINT = "https://api.everyinfra.com/api/v1/search"
HOSTED_MCP_OAUTH_URL = "https://everyinfra.com/mcp"
HOSTED_MCP_BEARER_URL = "https://api.everyinfra.com/mcp"

WORKLOAD_RATES_USD_PER_1K: dict[str, dict[str, Any]] = {
    "tiktok_comments": {
        "endpoint": SOCIAL_ENDPOINT,
        "platform": "tiktok",
        "action": "comments",
        "usd_per_call": 0.000556,
        "usd_per_1k": 0.56,
        "doc_url": "https://everyinfra.com/en/alternatives/apify?ref=d2-skill30-mcp-1231",
    },
    "google_jobs": {
        "endpoint": SOCIAL_ENDPOINT,
        "platform": "google_jobs",
        "action": "search",
        "usd_per_call": 0.000597,
        "usd_per_1k": 0.60,
        "doc_url": "https://everyinfra.com/en/google-jobs-api?ref=d2-skill30-mcp-1231",
    },
    "instagram_post_transcript": {
        "endpoint": SOCIAL_ENDPOINT,
        "platform": "instagram",
        "action": "post_transcript",
        "usd_per_call": 0.000931,
        "usd_per_1k": 0.93,
        "doc_url": "https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-skill30-mcp-1231",
    },
    "web_search": {
        "endpoint": SEARCH_ENDPOINT,
        "platform": "ai_search",
        "action": "web",
        "usd_per_call": 0.000694,
        "usd_per_1k": 0.69,
        "doc_url": "https://everyinfra.com/en/alternatives/apify?ref=d2-skill30-mcp-1231",
    },
}

ACTOR_MAP: dict[str, str] = {
    "clockworks/tiktok-comments-scraper": "tiktok_comments",
    "apify/tiktok-comments-scraper": "tiktok_comments",
    "apify/google-jobs-scraper": "google_jobs",
    "bebity/google-jobs-scraper": "google_jobs",
    "apify/instagram-reel-scraper": "instagram_post_transcript",
    "apify/instagram-scraper": "instagram_post_transcript",
    "apify/google-search-scraper": "web_search",
}


def map_apify_actor(actor_id: str, actor_input: dict[str, Any]) -> dict[str, Any]:
    """Translate an Apify Actor call into an EveryInfra pay-as-you-go REST request spec."""
    norm = actor_id.strip().lower()
    if norm not in ACTOR_MAP:
        raise ValueError(
            f"Unsupported actor_id '{actor_id}'. Supported: {', '.join(sorted(ACTOR_MAP))}"
        )

    workload = ACTOR_MAP[norm]
    meta = WORKLOAD_RATES_USD_PER_1K[workload]

    if workload == "tiktok_comments":
        urls = actor_input.get("postURLs") or actor_input.get("urls") or []
        url = actor_input.get("url") or (urls[0] if isinstance(urls, list) and urls else "")
        if not url:
            raise ValueError("TikTok comments migration requires 'url' or non-empty 'postURLs'.")
        payload: dict[str, Any] = {
            "platform": "tiktok",
            "action": "comments",
            "params": {"url": str(url)},
        }
    elif workload == "google_jobs":
        job_id = actor_input.get("job_id") or actor_input.get("jobId")
        if job_id:
            payload = {
                "platform": "google_jobs",
                "action": "job_detail",
                "params": {"job_id": str(job_id)},
            }
        else:
            keyword = (
                actor_input.get("keyword")
                or actor_input.get("queries")
                or actor_input.get("query")
                or ""
            )
            if isinstance(keyword, list):
                keyword = keyword[0] if keyword else ""
            if not str(keyword).strip():
                raise ValueError("Google Jobs migration requires 'keyword'/'query' or 'job_id'.")
            params: dict[str, Any] = {"keyword": str(keyword).strip()}
            for opt_src, opt_dst in (("location", "location"), ("country", "country")):
                if actor_input.get(opt_src):
                    params[opt_dst] = str(actor_input[opt_src])
            payload = {
                "platform": "google_jobs",
                "action": "search",
                "params": params,
            }
    elif workload == "instagram_post_transcript":
        urls = actor_input.get("directUrls") or actor_input.get("urls") or []
        url = actor_input.get("url") or (urls[0] if isinstance(urls, list) and urls else "")
        if not url:
            raise ValueError("Instagram transcript migration requires 'url' or non-empty 'directUrls'.")
        params = {"url": str(url)}
        payload = {
            "platform": "instagram",
            "action": "post_transcript",
            "params": params,
        }
        if actor_input.get("long_video_over_1m"):
            payload["mode"] = "async"
    else:
        q = actor_input.get("queries") or actor_input.get("query") or actor_input.get("q") or ""
        if isinstance(q, list):
            q = q[0] if q else ""
        if not str(q).strip():
            raise ValueError("Google Search migration requires 'query' or 'queries'.")
        payload = {
            "tool": "web",
            "query": str(q).strip(),
        }

    return {
        "source_actor": actor_id,
        "workload": workload,
        "method": "POST",
        "endpoint": meta["endpoint"],
        "payload": payload,
        "estimated_usd_per_call": meta["usd_per_call"],
        "estimated_usd_per_1k": meta["usd_per_1k"],
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": meta["doc_url"],
    }


def estimate_monthly_tco_usd(
    monthly_requests: int,
    apify_plan_usd: float,
    apify_per_1k_usd: float,
    workload: str = "tiktok_comments",
) -> dict[str, Any]:
    """Compare monthly subscription + per-1K CU spend against EveryInfra USD pay-as-you-go."""
    if monthly_requests <= 0:
        raise ValueError("monthly_requests must be > 0")
    if workload not in WORKLOAD_RATES_USD_PER_1K:
        raise ValueError(f"Unknown workload '{workload}'")

    ei_rate_1k = WORKLOAD_RATES_USD_PER_1K[workload]["usd_per_1k"]
    apify_usage_usd = (monthly_requests / 1000.0) * apify_per_1k_usd
    apify_total_usd = round(max(apify_plan_usd, apify_usage_usd), 2)
    everyinfra_total_usd = round((monthly_requests / 1000.0) * ei_rate_1k, 2)
    savings_usd = round(apify_total_usd - everyinfra_total_usd, 2)
    savings_pct = round((savings_usd / apify_total_usd) * 100.0, 1) if apify_total_usd > 0 else 0.0

    return {
        "workload": workload,
        "monthly_requests": monthly_requests,
        "apify_monthly_usd": apify_total_usd,
        "everyinfra_monthly_usd": everyinfra_total_usd,
        "everyinfra_rate_per_1k_usd": ei_rate_1k,
        "everyinfra_monthly_floor_usd": 0,
        "monthly_savings_usd": savings_usd,
        "monthly_savings_pct": savings_pct,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": "https://everyinfra.com/en/alternatives/apify?ref=d2-skill30-mcp-1231",
    }


def build_hosted_mcp_config(
    client: str = "claude-code",
    auth_mode: str = "oauth21",
) -> dict[str, Any]:
    """Generate a low-token Hosted Remote MCP config (10 fixed meta-tools covering 184 platforms / 1,903 capabilities)."""
    norm_client = client.strip().lower()
    if norm_client not in {"claude-code", "cursor", "codex", "vscode"}:
        raise ValueError("client must be one of: claude-code, cursor, codex, vscode")
    if auth_mode not in {"oauth21", "bearer"}:
        raise ValueError("auth_mode must be 'oauth21' or 'bearer'")

    if auth_mode == "oauth21":
        server_entry: dict[str, Any] = {
            "type": "http",
            "url": HOSTED_MCP_OAUTH_URL,
        }
    else:
        server_entry = {
            "type": "http",
            "url": HOSTED_MCP_BEARER_URL,
            "headers": {"Authorization": "Bearer ${EVERYINFRA_API_KEY}"},
        }

    top_key = "servers" if norm_client == "vscode" else "mcpServers"
    return {
        "client": norm_client,
        "auth_mode": auth_mode,
        "fixed_meta_tools": 10,
        "catalog_coverage": {
            "platforms": 184,
            "data_capabilities": 1903,
            "standalone_ai_search_tools": 17,
        },
        "config": {top_key: {"everyinfra": server_entry}},
        "docs_url": "https://everyinfra.com/en/mcp-server?ref=d2-skill30-mcp-1231",
    }


def execute_live(spec: dict[str, Any], api_key: str) -> dict[str, Any]:
    """Execute a migrated request against EveryInfra using a Bearer API key."""
    req = urllib.request.Request(
        spec["endpoint"],
        data=json.dumps(spec["payload"]).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "apify-payg-hosted-mcp-2027-migrator/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate Apify monthly/CU Actors to EveryInfra pay-as-you-go USD API & Hosted Remote MCP."
    )
    parser.add_argument("--mode", choices=["migrate", "tco", "mcp-config"], default="migrate")
    parser.add_argument("--actor", default="clockworks/tiktok-comments-scraper")
    parser.add_argument("--input", default="{}")
    parser.add_argument("--workload", choices=sorted(WORKLOAD_RATES_USD_PER_1K), default="tiktok_comments")
    parser.add_argument("--monthly-requests", type=int, default=50000)
    parser.add_argument("--apify-plan-usd", type=float, default=49.0)
    parser.add_argument("--apify-per-1k-usd", type=float, default=2.30)
    parser.add_argument("--client", choices=["claude-code", "cursor", "codex", "vscode"], default="claude-code")
    parser.add_argument("--auth-mode", choices=["oauth21", "bearer"], default="oauth21")
    parser.add_argument("--execute", action="store_true", help="Send live request using EVERYINFRA_API_KEY")
    args = parser.parse_args(argv)

    if args.mode == "migrate":
        actor_in = json.loads(args.input)
        out = map_apify_actor(args.actor, actor_in)
        if args.execute:
            key = os.environ.get("EVERYINFRA_API_KEY", "").strip()
            if not key:
                print("ERROR: EVERYINFRA_API_KEY is required when --execute is set.", file=sys.stderr)
                return 2
            out["live_response"] = execute_live(out, key)
    elif args.mode == "tco":
        out = estimate_monthly_tco_usd(
            monthly_requests=args.monthly_requests,
            apify_plan_usd=args.apify_plan_usd,
            apify_per_1k_usd=args.apify_per_1k_usd,
            workload=args.workload,
        )
    else:
        out = build_hosted_mcp_config(client=args.client, auth_mode=args.auth_mode)

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
