---
name: ai-search-citations-6-engines-geo
description: Track brand mentions and URL citations across 6 AI answer engines (ChatGPT, Perplexity, Gemini, Claude, Copilot, Google AI Overview) via pay-as-you-go USD APIs instead of $99-$499/mo GEO SaaS dashboards.
---

# 6-Engine AI Search Citations & GEO Monitoring API

Use this skill when building programmatic **Generative Engine Optimization (GEO)** monitoring, agency monthly AI visibility reports, or **Profound AI / Peec / Otterly** alternatives without `$99–$499/mo` SaaS seat lock-in.

## 1. Exact Catalog Boundaries (Do Not Confuse Tool Counts)

EveryInfra exposes two distinct search/GEO layers behind one API key (`183 platforms / 1,873 data capabilities` = `Data APIs 163/1,804 + SEO / GEO 69` total):

1. **SEO / GEO Vertical (`/market/search-seo`) — `69` data capabilities**: Includes **`ai_answers`** (live web answers & citation URLs across ChatGPT, Perplexity, Gemini, Claude, Copilot), **`seo_domains`** (including `ai_overview_reference` for Google AI Overview citations), **`keywords`** (Google Ads volume/CPC/KD/intent), **`backlinks`**, and SERP endpoints.
2. **Standalone AI Search Tools (`/api/v1/search`) — `17` tools**: Fast web/news/academic/site-read tools priced from `$0.000694/call` (`$0.69/1K`).

## 2. Three-Column GEO Scoring Framework (Offline Deterministic)

For every tracked buyer prompt `p` and engine `e` in `{chatgpt, perplexity, gemini, claude, copilot, google_aio}`, record three distinct metrics instead of conflating brand mentions with clickable citations:

| Column | Definition | Why It Matters |
| --- | --- | --- |
| `mention` (`0/1`) | Brand name appears in generated answer prose | Measures LLM recall / entity salience |
| `citation` (`0/1`) | Your domain appears in clickable reference URLs | Measures live RAG retrieval & referral traffic potential |
| `matched` (`0/1`) | Cited URL resolves cleanly to the intended canonical landing page | Catches hallucinated 404s or third-party aggregator hijacking |

### Budget Math (USD Pay-As-You-Go, `$0/mo` Floor)

- **20 daily buyer prompts × 6 engines** = `120` queries/day (`3,600`/month) -> **a fraction of `$199–$499/mo` fixed GEO SaaS tiers**, billed strictly per call in USD with non-expiring top-ups from `$10`.
- **Billing accuracy**: **Failed synchronous calls are not charged**; async jobs are billed once created.

### Minimal Python 6-Engine Citation Probe

```python
import os, requests

def query_ai_answer(engine: str, prompt: str) -> dict:
    r = requests.post(
        "https://api.everyinfra.com/api/v1/social",
        headers={"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}"},
        json={"platform": "ai_answers", "action": engine, "params": {"prompt": prompt}},
        timeout=45,
    )
    r.raise_for_status()
    return r.json()
```

Verify exact live action names & USD prices anytime (no API key required):
```bash
curl -sS "https://api.everyinfra.com/api/v1/social/catalog?platform=ai_answers"
```

## 3. Live Empirical Benchmarks & Architecture Guides (2026)

- [AI Search Citations Across 6 Engines: 100-Prompt Empirical Study](https://everyinfra.com/en/blog/ai-search-citations-6-engines-100-prompts-study?ref=d2-geo6-a-b1)
- [Profound AI, Peec & Otterly Alternatives for API Monitoring](https://everyinfra.com/en/blog/profound-ai-peec-otterly-alternatives-api-monitoring?ref=d2-geo6-a-b1)
- [ChatGPT & Gemini Web Answer API Pricing Comparison (2026)](https://everyinfra.com/en/blog/chatgpt-gemini-web-answer-api-pricing-comparison?ref=d2-geo6-a-b1)
- [GEO AI Visibility Monitoring: 20 Prompts Daily Cost & Architecture](https://everyinfra.com/en/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=d2-geo6-a-b1)
- [Python AI Visibility Dashboard Across 6 Engines](https://everyinfra.com/en/blog/python-ai-visibility-dashboard-6-engines?ref=d2-geo6-a-b1)
- [SEO Agency AI Visibility Monthly Report Blueprint](https://everyinfra.com/en/blog/seo-agency-ai-visibility-monthly-report?ref=d2-geo6-a-b1)
- [Open EveryInfra Console (`/app`)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)
