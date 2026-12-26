---
name: keyword-research-without-google-ads-api
description: Dual-track AI keyword research workflow for developers blocked by Google Ads API Basic Access review, inactive ad spend, 1 QPS throttling, or missing SERP/KD/intent/backlinks/AI Overview data — combining optional Google Ads bulk volume with zero-approval pay-as-you-go REST/MCP endpoints ($0/mo USD).
---

# Keyword Research Without Google Ads API Approval Bottlenecks

Use this skill when building AI keyword research pipelines, programmatic SEO topic clusters, or competitor gap workflows — especially when hitting the four common **Google Ads API (`KeywordPlanIdeaService`)** roadblocks:

1. **Basic Access review rejections or multi-week approval queues** (developer token stuck in Test Account mode);
2. **No active Google Ads spend** (unspent accounts return coarse bucketed ranges like `1K–10K` instead of exact search volume);
3. **Strict `1 QPS` rate limit** (`RESOURCE_EXHAUSTED` errors on interactive agent loops);
4. **Missing SEO decision signals**: Google Ads API only returns paid search volume and bid ranges — it does **not** return live organic SERPs, Keyword Difficulty (`KD`), search intent classification, backlink referring-domain counts, competitor domain overlap, or Google AI Overview (`ai_overview_reference`) citations.

## 1. Dual-Track Architecture (Choose by Access Level)

| Track | Best For | Requirements | Limitations |
| --- | --- | --- | --- |
| **Track A: Google Ads `KeywordPlanIdeaService` (Optional)** | Teams that already hold an approved **Basic Access** developer token + active ad spend | Approved developer token, active Google Ads spend, client libraries | `1 QPS` cap; no SERP, no KD, no intent, no backlinks, no AI Overview citations |
| **Track B: Zero-Approval Structured SEO API (`/market/search-seo`)** | Instant agentic workflows, zero ad-account review, full SERP + KD + intent + domain gap + backlinks + AI Overview | Single Bearer API key (`$0/mo` subscription, USD pay-as-you-go, top-ups from `$10`) | Per-call USD pricing (`$0.021–$0.224/call`; Failed synchronous calls are not charged; async jobs billed once created) |

> **Hybrid pattern (highest ROI)**: If you already have Track A approved, pull raw 10K seed keyword volumes from `KeywordPlanIdeaService`, deduplicate locally, then enrich the top 50–200 candidate terms via Track B for `difficulty`, `intent`, `seo_domains` (`ai_overview_reference`), and `backlinks`. If you do **not** have Track A approved, run Track B end-to-end in 30 seconds with zero approval queue.

## 2. Exact Live Catalog Scope (Verified USD Pay-As-You-Go)

EveryInfra provides **176 platforms / 1,818 data capabilities (`Data APIs 156/1,749 + SEO / GEO 69`)** behind one Bearer API key, including:

- **`/market/search-seo` — `69` SEO / GEO capabilities** (SERP, keyword volume/ideas/KD/intent, competitor domains, `ai_overview_reference`, 2019+ backlink index, and 6-engine `ai_answers`);
- **`/api/v1/search` — `17` standalone AI search tools** (fast web, news, academic, and page-read tools from `$0.69/1K`).

### Core Zero-Approval SEO Actions (`POST https://api.everyinfra.com/api/v1/social`)

| Platform | Action | Required Params | Live USD Price | What It Solves Beyond Google Ads API |
| --- | --- | --- | --- | --- |
| `keywords` | `ideas` | `keywords` | `$0.041/call` | Long-tail keyword expansion with volume & CPC |
| `keywords` | `search_volume` | `keywords` | `$0.153/call` | Exact monthly volume & 12-month trend without ad-spend buckets |
| `keywords` | `overview` | `keywords` | `$0.163/call` | Combined volume, CPC, competition & SERP metrics |
| `keywords` | `difficulty` | `keywords` | `$0.224/call` | Organic ranking difficulty (`KD 0–100`) |
| `keywords` | `intent` | `keywords` | `$0.224/call` | Commercial / informational / transactional / navigational intent |
| `seo_domains` | `overview` | `target` | `$0.021/call` | Domain organic footprint + **`ai_overview_reference`** signals |
| `seo_domains` | `ranked_keywords` | `target` | `$0.041/call` | All keywords a competitor currently ranks for |
| `seo_domains` | `keyword_intersection` | `target`, `competitor` | `$0.041/call` | Direct competitor keyword gap matrix |
| `backlinks` | `summary` | `target` | `$0.041/call` | Referring domains, authority metrics & link velocity |
| `backlinks` | `referring_domains` | `target` | `$0.047/call` | Exact linking domains for outreach & gap analysis |

Verify live schemas and current USD prices anytime without an API key:
```bash
curl -sS "https://api.everyinfra.com/api/v1/social/catalog?platform=keywords"
curl -sS "https://api.everyinfra.com/api/v1/social/catalog?platform=seo_domains"
curl -sS "https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks"
```

## 3. Minimal Python & Hosted MCP Workflow

### Python: Enrich Seed Keywords (Volume + KD + Intent + Competitor Gap)

```python
import os, requests

BASE = "https://api.everyinfra.com/api/v1/social"
HDR = {"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}"}

def call_seo(platform: str, action: str, params: dict) -> dict:
    r = requests.post(BASE, headers=HDR, json={"platform": platform, "action": action, "params": params}, timeout=30)
    r.raise_for_status()
    return r.json()

ideas = call_seo("keywords", "ideas", {"keywords": ["web scraping api", "serp api pricing"]})
kd = call_seo("keywords", "difficulty", {"keywords": ["web scraping api", "serp api pricing"]})
gap = call_seo("seo_domains", "keyword_intersection", {"target": "example.com", "competitor": "competitor.com"})
```

### Hosted Streamable HTTP MCP (Zero Local Install)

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

## 4. Live References & Benchmarks (2026)

- [Get a Pay-As-You-Go API Key (`/app`)](https://everyinfra.com/app?ref=d2-gadskw-a-b1&ui_locales=en)
- [Keywords API Reference (`/en/keywords-api`)](https://everyinfra.com/en/keywords-api?ref=d2-gadskw-a-b1)
- [SEO Domains & AI Overview API (`/en/seo-domains-api`)](https://everyinfra.com/en/seo-domains-api?ref=d2-gadskw-a-b1)
- [Backlinks API (`/en/backlinks-api`)](https://everyinfra.com/en/backlinks-api?ref=d2-gadskw-a-b1)
- [SerpApi Google AI Overview Pricing & Migration Guide (2026)](https://everyinfra.com/en/blog/serpapi-google-ai-overview-pricing-migration?ref=d2-gadskw-a-b1)
