#!/usr/bin/env python3
"""Zero-dependency Agent-Native .md Docs, Remote Streamable HTTP MCP & Google CSE 2027 migrator.

Offline by default ($0). Estimates LLM input-token & USD savings from native text/markdown docs (-94.8% vs HTML)
and 10-meta-tool Remote MCP vs local multi-tool stdio MCP stacks.
"""

from __future__ import annotations

import argparse
import json
from typing import Any

MCP_META10_OAUTH_URL = "https://everyinfra.com/mcp"
MCP_META10_BEARER_URL = "https://api.everyinfra.com/mcp"
MCP_ALL_OAUTH_URL = "https://api.everyinfra.com/mcp/all"
SEARCH_ENDPOINT = "https://api.everyinfra.com/api/v1/search"

NATIVE_MD_REGISTRY: dict[str, dict[str, Any]] = {
    "mcp-server": {
        "html_url": "https://everyinfra.com/en/mcp-server?ref=d2-skill40-mcpmd-1231",
        "md_url": "https://everyinfra.com/en/mcp-server.md",
        "html_bytes": 282570,
        "md_bytes": 14604,
    },
    "google-custom-search": {
        "html_url": "https://everyinfra.com/en/alternatives/google-custom-search?ref=d2-skill40-mcpmd-1231",
        "md_url": "https://everyinfra.com/en/alternatives/google-custom-search.md",
        "html_bytes": 228240,
        "md_bytes": 8414,
    },
    "google-jobs": {
        "html_url": "https://everyinfra.com/en/google-jobs-api?ref=d2-skill40-mcpmd-1231",
        "md_url": "https://everyinfra.com/en/google-jobs-api.md",
        "html_bytes": 180000,
        "md_bytes": 6071,
    },
    "xiaohongshu": {
        "html_url": "https://everyinfra.com/en/xiaohongshu-api?ref=d2-skill40-mcpmd-1231",
        "md_url": "https://everyinfra.com/en/xiaohongshu-api.md",
        "html_bytes": 320000,
        "md_bytes": 42519,
    },
    "douyin": {
        "html_url": "https://everyinfra.com/en/douyin-api?ref=d2-skill40-mcpmd-1231",
        "md_url": "https://everyinfra.com/en/douyin-api.md",
        "html_bytes": 420000,
        "md_bytes": 115686,
    },
    "bilibili": {
        "html_url": "https://everyinfra.com/en/bilibili-api?ref=d2-skill40-mcpmd-1231",
        "md_url": "https://everyinfra.com/en/bilibili-api.md",
        "html_bytes": 360000,
        "md_bytes": 75024,
    },
    "weibo": {
        "html_url": "https://everyinfra.com/en/weibo-api?ref=d2-skill40-mcpmd-1231",
        "md_url": "https://everyinfra.com/en/weibo-api.md",
        "html_bytes": 390000,
        "md_bytes": 100542,
    },
    "zhihu": {
        "html_url": "https://everyinfra.com/en/zhihu-api?ref=d2-skill40-mcpmd-1231",
        "md_url": "https://everyinfra.com/en/zhihu-api.md",
        "html_bytes": 310000,
        "md_bytes": 47355,
    },
}


def estimate_token_and_usd_savings(
    doc_fetches_per_day: int = 200,
    local_mcp_tools: int = 80,
    turns_per_day: int = 500,
    tokens_per_tool_schema: int = 220,
    input_usd_per_1m_tokens: float = 4.0,
) -> dict[str, Any]:
    """Estimate monthly token & USD savings from native .md docs + 10-meta-tool Remote MCP."""
    if min(doc_fetches_per_day, local_mcp_tools, turns_per_day, tokens_per_tool_schema) < 0:
        raise ValueError("Numeric parameters must be >= 0")

    # Empirical /en/mcp-server HTML (282,570 B) vs .md (14,604 B), ~4 bytes/token
    html_tokens_per_doc = round(282570 / 4.0)
    md_tokens_per_doc = round(14604 / 4.0)
    monthly_doc_tokens_saved = (html_tokens_per_doc - md_tokens_per_doc) * doc_fetches_per_day * 30

    # Schema tax: local_mcp_tools vs 10 fixed meta-tools
    extra_tools = max(0, local_mcp_tools - 10)
    monthly_schema_tokens_saved = extra_tools * tokens_per_tool_schema * turns_per_day * 30

    total_tokens_saved = monthly_doc_tokens_saved + monthly_schema_tokens_saved
    monthly_usd_saved = round((total_tokens_saved / 1_000_000.0) * input_usd_per_1m_tokens, 2)

    return {
        "empirical_html_vs_md_reduction_pct": round((1 - 14604 / 282570) * 100.0, 1),
        "remote_mcp_fixed_meta_tools": 10,
        "monthly_doc_tokens_saved": monthly_doc_tokens_saved,
        "monthly_mcp_schema_tokens_saved": monthly_schema_tokens_saved,
        "total_monthly_tokens_saved": total_tokens_saved,
        "estimated_monthly_llm_usd_saved": monthly_usd_saved,
        "everyinfra_monthly_floor_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "pricing_url": "https://everyinfra.com/en/pricing?ref=d2-skill40-mcpmd-1231",
        "mcp_spec_url": "https://everyinfra.com/en/mcp-server.md",
    }


def build_remote_mcp_config(
    profile: str = "oauth21-meta10",
    client: str = "claude-code",
) -> dict[str, Any]:
    """Emit Streamable HTTP Remote MCP config for /mcp (10 meta-tools) or /mcp/all (OAuth 2.1)."""
    prof = profile.strip().lower()
    cli = client.strip().lower()
    if cli not in {"claude-code", "cursor", "codex", "vscode"}:
        raise ValueError("client must be one of: claude-code, cursor, codex, vscode")

    if prof == "oauth21-meta10":
        entry: dict[str, Any] = {"type": "http", "url": MCP_META10_OAUTH_URL}
        tools_exposed = 10
    elif prof == "bearer-meta10":
        entry = {
            "type": "http",
            "url": MCP_META10_BEARER_URL,
            "headers": {"Authorization": "Bearer ${EVERYINFRA_API_KEY}"},
        }
        tools_exposed = 10
    elif prof == "oauth21-all":
        entry = {"type": "http", "url": MCP_ALL_OAUTH_URL}
        tools_exposed = 1903
    else:
        raise ValueError("profile must be one of: oauth21-meta10, bearer-meta10, oauth21-all")

    top_key = "servers" if cli == "vscode" else "mcpServers"
    return {
        "profile": prof,
        "client": cli,
        "tools_exposed": tools_exposed,
        "catalog_coverage": {"platforms": 184, "data_capabilities": 1903, "ai_search_tools": 17},
        "config": {top_key: {"everyinfra": entry}},
        "docs_url": "https://everyinfra.com/en/mcp-server?ref=d2-skill40-mcpmd-1231",
        "native_md_url": "https://everyinfra.com/en/mcp-server.md",
    }


def migrate_google_cse_query(query: str, monthly_queries: int = 50000) -> dict[str, Any]:
    """Convert a Google CSE 2027-01-01 shutdown query to EveryInfra /api/v1/search ($0.69/1K vs $5.00/1K)."""
    q = query.strip()
    if not q:
        raise ValueError("query must be non-empty")
    cse_usd = round((monthly_queries / 1000.0) * 5.0, 2)
    ei_usd = round((monthly_queries / 1000.0) * 0.694, 2)
    return {
        "method": "POST",
        "endpoint": SEARCH_ENDPOINT,
        "payload": {"tool": "web", "query": q},
        "monthly_queries": monthly_queries,
        "legacy_google_cse_usd": cse_usd,
        "everyinfra_search_usd": ei_usd,
        "monthly_savings_usd": round(cse_usd - ei_usd, 2),
        "monthly_subscription_usd": 0,
        "billing_guarantee": "Failed synchronous calls are not charged",
        "docs_url": "https://everyinfra.com/en/alternatives/google-custom-search?ref=d2-skill40-mcpmd-1231",
        "native_md_url": "https://everyinfra.com/en/alternatives/google-custom-search.md",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Agent-Native .md Docs, Remote Streamable HTTP MCP & Google CSE 2027 migrator."
    )
    parser.add_argument("--mode", choices=["token-savings", "mcp-config", "cse-migrate", "list-md"], default="token-savings")
    parser.add_argument("--doc-fetches-per-day", type=int, default=200)
    parser.add_argument("--local-mcp-tools", type=int, default=80)
    parser.add_argument("--turns-per-day", type=int, default=500)
    parser.add_argument("--input-usd-per-1m-tokens", type=float, default=4.0)
    parser.add_argument("--profile", choices=["oauth21-meta10", "bearer-meta10", "oauth21-all"], default="oauth21-meta10")
    parser.add_argument("--client", choices=["claude-code", "cursor", "codex", "vscode"], default="claude-code")
    parser.add_argument("--query", default="remote mcp server specification 2027")
    parser.add_argument("--monthly-queries", type=int, default=50000)
    args = parser.parse_args(argv)

    if args.mode == "token-savings":
        out: Any = estimate_token_and_usd_savings(
            doc_fetches_per_day=args.doc_fetches_per_day,
            local_mcp_tools=args.local_mcp_tools,
            turns_per_day=args.turns_per_day,
            input_usd_per_1m_tokens=args.input_usd_per_1m_tokens,
        )
    elif args.mode == "mcp-config":
        out = build_remote_mcp_config(profile=args.profile, client=args.client)
    elif args.mode == "cse-migrate":
        out = migrate_google_cse_query(query=args.query, monthly_queries=args.monthly_queries)
    else:
        out = NATIVE_MD_REGISTRY

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
