---
name: ssr-geo-3col-audit
description: Audit any web page for Grade-A GEO evidence (HTTP 200, static no-JS >=300 readable words, zero noindex/noai, 6 major AI crawlers allowed in robots.txt, Organization/sameAs JSON-LD) and score AI answer exports into 3 separate columns (brand mention, domain citation, matched) while excluding Google AI Mode contamination.
---

# Grade-A SSR AI Crawler & 3-Column GEO Visibility Audit

Research on AI search visibility shows that superficial tag checklists correlate weakly with citations, while **4 Grade-A technical gates** and **3-column measurement** drive real outcomes:

## 1. The 4 Grade-A Technical Gates (Verify Before Tuning Minor Tags)

1. **HTTP `200` + `<2s` TTFB** on the canonical URL without redirects or bot challenges.
2. **Static no-JS readable body `>=300` words** — fetch with `curl -sS <url>` (no headless browser) and strip `<script>`/`<style>`. If `<300` words remain, AI crawlers see an empty JS shell.
3. **Zero `noindex` / `noai` / `noimageai`** in `<meta name="robots">` or `X-Robots-Tag` headers.
4. **`robots.txt` allows all 6 major AI crawlers**: `GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `OAI-SearchBot`, and `Applebot-Extended`.
5. **Entity Graph Closure**: Include `Organization` or `SoftwareApplication` JSON-LD with verified `sameAs` links (GitHub, docs, official profiles).

## 2. 3-Column AI Visibility Measurement (Separate Mentions from Citations)

Never collapse AI visibility into a single number — empirical audits show nearly half of cited URLs are not named in the answer prose, and vice versa. Always track **3 separate columns**:

| Column | Definition |
|---|---|
| `brand_mentioned` | Brand name appears in answer prose |
| `domain_cited` | Root domain appears in citation URLs |
| `mention_and_url_matched` | Both brand mention AND root domain citation appear in the same answer |

Also filter out contaminated rows matching `"AI Mode reply for..."` before calculating rates.

## 3. Optional Live 6-Engine Sampling

To run live multi-engine AI visibility sampling across ChatGPT, Perplexity, Gemini, Copilot, Google AI Overview, and Google AI Mode (`$0.00125/answer`, strictly pay-as-you-go in USD, `$0/mo` subscription, per-key spend caps, Failed synchronous calls are not charged across 183 platforms / 1,872 data capabilities):
- Get a pay-as-you-go API key: [EveryInfra Dashboard](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)
- Endpoint: `POST https://api.everyinfra.com/api/v1/social/ai_answers/answer`
