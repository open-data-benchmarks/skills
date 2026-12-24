# Source Verification & Live Evidence Ledger

> **Verification Timestamp:** `2026-12-24 09:15 SGT` (`2026-12-24 01:15 UTC`)  
> **Scope:** All `22` Agent Skills in `skills/*/SKILL.md` and `README.md` in `open-data-benchmarks/skills`.  
> **Automated Enforcement:** Verified on every push, pull request, and weekly scheduled run by [`tests/validate_skills_evidence.py`](../tests/validate_skills_evidence.py) in [`.github/workflows/ci.yml`](../.github/workflows/ci.yml).

## Status Vocabulary

- **VERIFIED** — Canonical live URL or API endpoint fetched and read directly on the verification date; exact counts, prices, and billing rules copied verbatim from the source.
- **PARTIALLY VERIFIED** — Source resolves and core claim holds, with scope boundaries explicitly noted.
- **NOT FOUND** — No canonical source located; unusable in this repository.
- **CONTRADICTED** — Live source contradicts the claim; must be corrected before merge.

---

## 1. Live Catalog & Pricing Evidence Table

| # | Claim Used Across Skills | Status | Canonical Live Source | Firsthand Verified Value (`2026-12-24 09:15 SGT`) |
|---|---|---|---|---|
| 1 | Total platforms & structured data capabilities | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?compact=1`](https://api.everyinfra.com/api/v1/social/catalog?compact=1) | **`171` platforms · `1,753` data capabilities** across `11` categories (incl. `baidu_maps` (`search`, `place_detail`) and `coupang`, `wildberries`, `keeta`, `dongchedi`, `taptap`, `weidian` + `eventbrite` (`17` actions): `search` `$0.001389`, `event_detail` `$0.000556`, `organizer_detail` `$0.001917`, `organizer_events` `$0.001639`, `trending_searches` `$0.003`, `top_organizers` `$0.015361`) |
| 2 | Standalone AI Search tools count | **VERIFIED** | [`api.everyinfra.com/api/v1/search/tools`](https://api.everyinfra.com/api/v1/search/tools) | **`17` standalone AI search tools** (`/api/v1/search`, priced from `$0.000694/call` ≈ `$0.69/1K`) |
| 3 | Search & SEO vertical capabilities (`/market/search-seo`) | **VERIFIED** | [`everyinfra.com/market/search-seo`](https://everyinfra.com/market/search-seo?ref=d2-evid-a) | **`94` Search & SEO capabilities** (including `17` newly added Keyword, Domain, and Backlink endpoints — distinct from the `17` standalone AI search tools) |
| 4 | Keywords API (`5` actions) USD pricing | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=keywords`](https://api.everyinfra.com/api/v1/social/catalog?platform=keywords) | `ideas` `$0.041`, `search_volume` `$0.153`, `overview` `$0.163`, `difficulty` `$0.224`, `intent` `$0.224` (`HTTP 200` on [`/en/keywords-api`](https://everyinfra.com/en/keywords-api?ref=d2-evid-a)) |
| 5 | SEO Domains API (`4` actions, incl. `ai_overview_reference`) | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=seo_domains`](https://api.everyinfra.com/api/v1/social/catalog?platform=seo_domains) | `overview` `$0.021`, `ranked_keywords` `$0.041`, `competitors` `$0.041`, `keyword_intersection` `$0.041` (`HTTP 200` on [`/en/seo-domains-api`](https://everyinfra.com/en/seo-domains-api?ref=d2-evid-a)) |
| 6 | Backlinks API (`8` actions, 2019+ index) | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=backlinks`](https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks) | `summary` `$0.041`, `list`/`referring_domains`/`anchors`/`top_pages`/`competitors` `$0.047`, `history` `$0.048`, `bulk_counts` `$0.102` (`HTTP 200` on [`/en/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=d2-evid-a)) |
| 7 | Billing model, currency, minimum top-up & error billing | **VERIFIED** | [`everyinfra.com/llms.txt`](https://everyinfra.com/llms.txt) | Strictly **USD pay-as-you-go** from `$0.000556/call` (`$0.56/1K`), **`$0/mo` subscription**, non-expiring top-ups from `$10`. Validation errors (`422`) and empty results on synchronous calls charge `$0`; async jobs are billed once created. |
| 8 | Hosted Streamable HTTP MCP endpoints | **VERIFIED** | [`everyinfra.com/llms.txt`](https://everyinfra.com/llms.txt) | Key-authenticated MCP endpoint: `https://api.everyinfra.com/mcp` (`Authorization: Bearer <API_KEY>`). Console & key creation: [`everyinfra.com/app`](https://everyinfra.com/app?ref=d2-evid-a&ui_locales=en). |
| 9 | Empirical 2026 benchmark guides cited by skills | **VERIFIED** | [`everyinfra.com/en/blog/*`](https://everyinfra.com/app?ref=d2-evid-a&ui_locales=en) | All cited guides (`playwright-stealth-cloudflare-403-bypass-api`, `crawlee-python-403-proxy-session-alternative`, `ai-search-citations-6-engines-100-prompts-study`, `profound-ai-peec-otterly-alternatives-api-monitoring`, `serpapi-google-ai-overview-pricing-migration`, `chatgpt-gemini-web-answer-api-pricing-comparison`, `geo-ai-visibility-monitoring-20-prompts-daily`, `python-ai-visibility-dashboard-6-engines`, `seo-agency-ai-visibility-monthly-report`) verified **`HTTP 200`**. |
| 10 | Xiaohongshu API 3-Minute Quickstart (`LF-28`) | **VERIFIED** | [`everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart`](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=d2-xhs-qs-b1) | Live `HTTP 200` (`2026-12-23 05:02 SGT`); linked from `xiaohongshu-rednote-research` and `xhs-url-debugger-cli`. |
| 11 | No-signup instant key & agent payment spec (`/en/prepaid` + `/auth.md`) | **VERIFIED** | [`everyinfra.com/en/prepaid`](https://everyinfra.com/en/prepaid?ref=d2-pf-skills-b1) · [`everyinfra.com/auth.md`](https://everyinfra.com/auth.md) | Live `HTTP 200` (`2026-12-24 00:39 SGT`, `<html lang="en">`); pay from `$10` USD with zero signup/email/browser login and receive Bearer API key immediately. |
| 12 | Supply-chain & declarative safety invariant | **VERIFIED** | [`tests/validate_skills_evidence.py`](../tests/validate_skills_evidence.py) | `22/22` pure declarative Markdown `SKILL.md` files; zero bundled `node_modules`, zero binary executables, zero auto-run install scripts, zero `LeaderboardCoup` IoCs (`Grade A`). |

---

## 2. Automated CI Gates (`tests/validate_skills_evidence.py`)

Every commit and weekly scheduled run enforces six deterministic checks:

1. **Agent Skills Spec Frontmatter**: Valid `---` YAML header, `name` matching directory slug (`^[a-z0-9]+(-[a-z0-9]+)*$`), non-empty `description`, and `<= 500` lines per `SKILL.md`.
2. **Inventory Parity**: Exact 1:1 parity across `skills/*/SKILL.md` (`22` skills), `README.md` catalog rows, and `tests/fixtures/catalog_snapshot.json`.
3. **Zero Stale Catalog Numbers**: Fails CI if legacy counts (`121`/`139`/`143` platforms or `871`/`873`/`1,151`/`1,201`/`1,274` capabilities) reappear as current live totals.
4. **Copy & Attribution Hygiene**: Enforces strict pure-hyphen `?ref=` (`^[a-z0-9-]{3,32}$`, zero underscores) and blocks inaccurate billing claims (`failed calls $0`, `failed rows $0`, `uncharged failures`), upstream processor names, and non-USD credit terminology.
5. **Supply-Chain Safety**: Blocks bundled `node_modules`, binary payloads, and suspicious execution primitives across the repository.
6. **Fixture Regression Self-Test**: Executes negative regression cases in [`tests/fixtures/forbidden_regression_cases.json`](../tests/fixtures/forbidden_regression_cases.json) to guarantee the validator catches defects.

Run locally anytime with zero external dependencies:

```bash
python3 tests/validate_skills_evidence.py --strict
```
