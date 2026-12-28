---
name: hosted-mcp-setup
description: Configure Hosted HTTP MCP (https://api.everyinfra.com/mcp) and zero-key offline stdio MCP servers in 30 seconds for Claude Code, Cursor, Cline, Windsurf, Codex, and OpenClaw with budget guardrails.
---

# Hosted & Local MCP Quick Setup (`hosted-mcp-setup`)

Use this skill to wire EveryInfra Hosted HTTP MCP or Open Data Benchmarks zero-key local MCP tools into any MCP-compatible AI agent.

## 1. Hosted HTTP MCP (Zero Local Dependencies · 182 Platforms / 1,842 data capabilities)

### Claude Code
```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp \
  --header "Authorization: Bearer $EVERYINFRA_API_KEY"
```

### Cursor / Cline / Windsurf (`mcp.json`)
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

## 2. Zero-Key Offline Local MCP Tools (`npx` / `uvx`)
```bash
# AI Visibility & GEO Audit (6 engines)
claude mcp add ai-visibility-geo-audit -- npx -y ai-visibility-geo-audit mcp

# Anti-bot / 403 / 429 Diagnostics
claude mcp add scraper-antibot-diagnose -- npx -y scraper-antibot-diagnose-mcp mcp

# Apify Actor Migrator & TCO Auditor
claude mcp add apify-migrator -- npx -y apify-to-everyinfra-migrator mcp
```

Get a pay-as-you-go API key (`$0` monthly floor, per-key caps & transparent pay-as-you-go): `https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227`.

## Instant No-Signup API Key (`/en/prepaid`)
- Buy a non-expiring pay-as-you-go Bearer API key from `$10` USD with zero account registration at [`everyinfra.com/en/prepaid`](https://everyinfra.com/en/prepaid?ref=d2-pf-skills-b1) (agent payment spec: [`auth.md`](https://everyinfra.com/auth.md); Failed synchronous calls are not charged).
- Live catalog & pricing stats: `GET https://api.everyinfra.com/api/v1/stats.json`
- Get API Key (10s): https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227

<!-- g1-44-transcript-guides -->
## Related Transcript & MCP Architecture Guides

- Multi-Platform Video Transcript MCP: https://everyinfra.com/en/blog/multi-platform-video-transcript-mcp?ref=d2-skills-pack-b1
- Supadata Alternative (Pay-As-You-Go USD): https://everyinfra.com/en/blog/supadata-alternative?ref=d2-skills-pack-b1

<!-- g1-wave8-mcp-guides -->
## Framework & Model Integration Guides

- Gemini Helium Remote MCP: https://everyinfra.com/en/blog/gemini-helium-remote-mcp-parallel-data-tools?ref=d2-skills-w8-b1
- GPT Live 1.2 Voice/Video Agent Social Data: https://everyinfra.com/en/blog/gpt-live-1-2-voice-video-agent-social-data?ref=d2-skills-w8-b1
- PydanticAI + MCP Guide: https://everyinfra.com/en/blog/pydanticai-everyinfra-mcp-guide?ref=d2-skills-w8-b1

- **1-Click API Key Dashboard (`/app`, `$0/mo`, per-key caps & transparent pay-as-you-go)**: https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227

## Instant No-Signup Key Provisioning

- **Browser checkout (no signup, from `$10` USD):** [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=d2-pf-skills-b1)
- **Autonomous agent spec (no email/login):** [`https://everyinfra.com/auth.md`](https://everyinfra.com/auth.md)
- **Account console (multi-key management):** [everyinfra.com/en/mcp-server](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)
