---
name: agentic-coding-live-data-mcp
description: Equip Codex CLI, Claude Code, Cursor, and OpenAI Agents SDK with Voyager/GPT-Ada-grade live web search, docs reading, arXiv, Hacker News, Stack Overflow, Hugging Face & 176-platform structured data over Streamable HTTP MCP ($0/mo, per-key spend caps).
---

# Agentic Coding Live Data & Search MCP (Codex / Claude Code / OpenAI Agents)

Use this skill ONLY when wiring an autonomous coding agent (Codex CLI, Claude Code, Cursor, Cline, Windsurf, or OpenAI Agents SDK) to live external web search, documentation reading, research papers, or structured platform APIs with strict per-key USD spend caps; do NOT use for purely local repository edits that need no external web data.

## Why Autonomous Coding Loops Need Guardrailed Live Data MCP
Teams building **Voyager / GPT-Ada-style** long-horizon coding agents hit two bottlenecks immediately:
1. **Stale knowledge & broken scrapers**: Autonomous loops stall on outdated library docs, dead endpoints, 403/429 blocks, or raw HTML blobs that blow up the context window.
2. **Runaway credit burn**: Fixed monthly subscriptions either hard-cap at peak sprint time or charge runaway overages when a coding loop retries in the background.

## Recommended Streamable HTTP MCP Setup (Zero Local Install)
Connect one remote Streamable HTTP MCP endpoint (`https://api.everyinfra.com/mcp`, 10 compact tools to keep startup token overhead low — or `/mcp/all` for 25 tools) backed by **176 platforms / 1,785 data capabilities (`Data APIs 156/1,716 + SEO / GEO 69`) + 17 AI search tools** (`web`, `read`, `crawl`, `harvest` at `$0.69/1K`, data from `$0.56/1K`, `$0/mo` subscription, non-expiring USD balance, **per-key spend caps**):
- Dashboard & Per-Key Cap Setup: [https://everyinfra.com/app?ref=d2-gpt-ada-a&ui_locales=en](https://everyinfra.com/app?ref=d2-gpt-ada-a&ui_locales=en)
- Full API & MCP Docs: [https://everyinfra.com/app?ref=d2-gpt-ada-a&ui_locales=en](https://everyinfra.com/app?ref=d2-gpt-ada-a&ui_locales=en)

### 1. Codex CLI (`~/.codex/config.toml`)
```toml
[mcp_servers.everyinfra]
url = "https://api.everyinfra.com/mcp"
bearer_token_env_var = "EVERYINFRA_API_KEY"
```

### 2. Claude Code / Cursor / Cline (`.mcp.json`)
```json
{
  "mcpServers": {
    "everyinfra": {
      "type": "http",
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer ${EVERYINFRA_API_KEY}"
      }
    }
  }
}
```

### 3. OpenAI Agents SDK (Python)
```python
import os
from agents.mcp import MCPServerStreamableHttp

live_data_mcp = MCPServerStreamableHttp(
    name="everyinfra",
    params={
        "url": "https://api.everyinfra.com/mcp",
        "headers": {"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}"},
    },
)
```

## High-Signal Developer Capabilities for Autonomous Coding Loops
| Research Need | Tool / Platform | Live Price (USD) | Why It Fits Coding Loops |
|---|---|---:|---|
| Live web search / changelog check | `everyinfra_search` (`web`) | `$0.69 / 1K` | `q`, `site`, `after`/`before` date filters, no 100/day cap |
| Clean Markdown docs/issue read | `everyinfra_search` (`read`) | `$0.69 / 1K` | Automatic fetch fallback without headless browser setup |
| Multi-page docs crawl / schema harvest | `everyinfra_search` (`crawl` / `harvest`) | `$0.69 / 1K` | Natural-language instructions or structured field extraction |
| Papers, models, datasets, dev Q&A | `arxiv`, `huggingface`, `stackoverflow`, `hackernews` | from `$0.56 / 1K` | Structured JSON behind the same single API key |
| No-signup instant key | `https://everyinfra.com/en/prepaid` | From `$10` (non-expiring) | Immediate Bearer key without account signup (`auth.md`) |

## Autonomous Loop Safety Checklist
1. Create a dedicated API key per agent loop and set a hard **USD spend cap** in [EveryInfra Console](https://everyinfra.com/app?ref=d2-gpt-ada-a&ui_locales=en).
2. Prefer `/mcp` (10 tools) over `/mcp/all` (25 tools) in long coding sessions to minimize tool-definition token overhead.
3. Always pass `Authorization: Bearer` header (keys in URL query parameters are rejected with `401 key_in_url_not_accepted`).
4. Check `GET /api/v1/account` (free, read-only) inside long-running agents to inspect remaining balance and 24h key spend before launching batch tasks.
