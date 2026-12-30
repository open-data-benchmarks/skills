# Source Verification & Live Evidence Ledger

> **Verification Timestamp:** `2026-12-31 00:46 SGT` (`2026-12-30 16:46 UTC`)  
> **Scope:** All `29` Agent Skills in `skills/*/SKILL.md` and `README.md` in `open-data-benchmarks/skills`.  
> **Automated Enforcement:** Verified on every push, pull request, and weekly scheduled run by [`tests/validate_skills_evidence.py`](../tests/validate_skills_evidence.py) in [`.github/workflows/ci.yml`](../.github/workflows/ci.yml).

## Status Vocabulary

- **VERIFIED** — Canonical live URL or API endpoint fetched and read directly on the verification date; exact counts, prices, and billing rules copied verbatim from the source.
- **PARTIALLY VERIFIED** — Source resolves and core claim holds, with scope boundaries explicitly noted.
- **NOT FOUND** — No canonical source located; unusable in this repository.
- **CONTRADICTED** — Live source contradicts the claim; must be corrected before merge.

---

## 1. Live Catalog & Pricing Evidence Table

| # | Claim Used Across Skills | Status | Canonical Live Source | Firsthand Verified Value (`2026-12-31 00:46 SGT`) |
|---|---|---|---|---|
| 1 | Total platforms & structured data capabilities | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?compact=1`](https://api.everyinfra.com/api/v1/social/catalog?compact=1) | **`184` platforms · `1,903` data capabilities** (`Data APIs 164/1,832 + SEO / GEO 71`) across `11` categories (`social 719`, `ecommerce 318`, `video 258`, `knowledge 171`, `business 123`, `finance 93`, `ai_seo 71 [SEO / GEO]`, `jobs 53`, `maps 42`, `lead_gen 34`, `travel 21`) |
| 2 | Standalone AI Search tools count | **VERIFIED** | [`api.everyinfra.com/api/v1/search/tools`](https://api.everyinfra.com/api/v1/search/tools) | **`17` standalone AI search tools** (`/api/v1/search`, priced from `$0.000694/call` ≈ `$0.69/1K`) |
| 3 | SEO / GEO vertical capabilities (`/market/search-seo`) | **VERIFIED** | [`everyinfra.com/market/search-seo`](https://everyinfra.com/market/search-seo?ref=d2-evid-a) | **`71` SEO / GEO capabilities** (including `keywords`, `seo_domains` with `ai_overview_reference`, `backlinks`, SERP, and `ai_answers` — distinct from the `17` standalone AI search tools) |
| 4 | Keywords API (`5` actions) USD pricing | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=keywords`](https://api.everyinfra.com/api/v1/social/catalog?platform=keywords) | `ideas` `$0.041`, `search_volume` `$0.153`, `overview` `$0.163`, `difficulty` `$0.224`, `intent` `$0.224` (`HTTP 200` on [`/en/keywords-api`](https://everyinfra.com/en/keywords-api?ref=d2-evid-a)) |
| 5 | SEO Domains API (`4` actions, incl. `ai_overview_reference`) | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=seo_domains`](https://api.everyinfra.com/api/v1/social/catalog?platform=seo_domains) | `overview` `$0.021`, `ranked_keywords` `$0.041`, `competitors` `$0.041`, `keyword_intersection` `$0.041` (`HTTP 200` on [`/en/seo-domains-api`](https://everyinfra.com/en/seo-domains-api?ref=d2-evid-a)) |
| 6 | Backlinks API (`8` actions, 2019+ index) | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=backlinks`](https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks) | `summary` `$0.041`, `list`/`referring_domains`/`anchors`/`top_pages`/`competitors` `$0.047`, `history` `$0.048`, `bulk_counts` `$0.102` (`HTTP 200` on [`/en/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=d2-evid-a)) |
| 7 | Billing model, currency, minimum top-up & error billing | **VERIFIED** | [`everyinfra.com/llms.txt`](https://everyinfra.com/llms.txt) | Strictly **USD pay-as-you-go** from `$0.000556/call` (`$0.56/1K`), **`$0/mo` subscription**, non-expiring top-ups from `$10`. **Failed synchronous calls are not charged**; async jobs are billed once created. |
| 8 | Hosted Streamable HTTP MCP endpoints | **VERIFIED** | [`everyinfra.com/llms.txt`](https://everyinfra.com/llms.txt) | Key-authenticated MCP endpoint: `https://api.everyinfra.com/mcp` (`Authorization: Bearer <API_KEY>`). Console & key creation: [`everyinfra.com/en/mcp-server`](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227). |
| 9 | Empirical 2026 benchmark guides cited by skills | **VERIFIED** | [`everyinfra.com/en/blog/*`](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) | All cited guides (`playwright-stealth-cloudflare-403-bypass-api`, `crawlee-python-403-proxy-session-alternative`, `ai-search-citations-6-engines-100-prompts-study`, `profound-ai-peec-otterly-alternatives-api-monitoring`, `serpapi-google-ai-overview-pricing-migration`, `chatgpt-gemini-web-answer-api-pricing-comparison`, `geo-ai-visibility-monitoring-20-prompts-daily`, `python-ai-visibility-dashboard-6-engines`, `seo-agency-ai-visibility-monthly-report`) verified **`HTTP 200`**. |
| 10 | Xiaohongshu (`23` capabilities, `98.8%` comments success rate) & Quickstart (`LF-28`) | **VERIFIED** | [`everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart`](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=d2-xhs-qs-b1) | Live `HTTP 200`; `23` live Xiaohongshu capabilities with **`98.8%`** customer-facing comments success rate; linked from `xiaohongshu-rednote-research` and `xhs-url-debugger-cli`. |
| 11 | No-signup instant key & agent payment spec (`/en/prepaid` + `/auth.md`) | **VERIFIED** | [`everyinfra.com/en/prepaid`](https://everyinfra.com/en/prepaid?ref=d2-pf-skills-b1) · [`everyinfra.com/auth.md`](https://everyinfra.com/auth.md) | Live `HTTP 200` (`<html lang="en">`); pay from `$10` USD with zero signup/email/browser login and receive Bearer API key immediately. |
| 12 | Supply-chain & declarative safety invariant | **VERIFIED** | [`tests/validate_skills_evidence.py`](../tests/validate_skills_evidence.py) | `29/29` Agent Skills (`SKILL.md` + optional stdlib-only reference adapter); zero bundled `node_modules`, zero binary executables, zero auto-run install scripts, zero `LeaderboardCoup` IoCs (`Grade A`). |
| 17 | `#184 google_jobs` (`search` & `job_detail`, `$0.60/1K` vs SerpApi `$15/1K`) & Google CSE `2027-01-01` migration | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=google_jobs`](https://api.everyinfra.com/api/v1/social/catalog?platform=google_jobs) · [`everyinfra.com/en/google-jobs-api`](https://everyinfra.com/en/google-jobs-api?ref=d2-skill29-jobs-1231) · [`everyinfra.com/en/alternatives/google-custom-search`](https://everyinfra.com/en/alternatives/google-custom-search?ref=d2-skill29-jobs-1231) · [`everyinfra.com/en/alternatives/serpapi`](https://everyinfra.com/en/alternatives/serpapi?ref=d2-skill29-jobs-1231) | Live `HTTP 200`; `google_jobs` `action=search` (`required_params=["keyword"]`) & `action=job_detail` (`required_params=["job_id"]`) at `$0.000597/call` (`$0.60/1K` USD vs SerpApi `$15/1K` = `25x` lower); `instagram/post_transcript` `$0.000931/call` (`$0.93/1K`); Failed synchronous calls are not charged. |
| 16 | Instagram `post_transcript` (`$0.93/1K`, async `202` >1m) & SerpApi / Google CSE failover | **VERIFIED** | [`everyinfra.com/en/instagram-api/post_transcript`](https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-ig-serpapi-1230) · [`everyinfra.com/en/alternatives/serpapi`](https://everyinfra.com/en/alternatives/serpapi?ref=d2-ig-serpapi-1230) · [`everyinfra.com/en/alternatives/google-custom-search`](https://everyinfra.com/en/alternatives/google-custom-search?ref=d2-ig-serpapi-1230) | Live `HTTP 200`; `instagram/post_transcript` `$0.000931/call` (`~$0.93/1K`, `not_video`/`media_too_long`/`post_unavailable` uncharged, `no_speech` 1h dedup); `/api/v1/search` `$0.69/1K`; `tiktok/comments` `$0.56/1K`; Failed synchronous calls are not charged |
| 15 | Reddit `25` live capabilities (PullPush / Arctic Shift migration) | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=reddit`](https://api.everyinfra.com/api/v1/social/catalog?platform=reddit) · [`everyinfra.com/en/reddit-api`](https://everyinfra.com/en/reddit-api?ref=d2-pullpush-mig-b1) | Live `HTTP 200`; `25` live Reddit capabilities (`subreddit_posts`/`post_detail`/`user_posts`/`trending_posts` `$0.56/1K`, `search`/`comments` `$0.79/1K`; Failed synchronous calls are not charged) |
| 14 | LinkedIn `16` live capabilities (Apify LinkedIn `404` migration) | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog?platform=linkedin`](https://api.everyinfra.com/api/v1/social/catalog?platform=linkedin) · [`everyinfra.com/en/linkedin-api`](https://everyinfra.com/en/linkedin-api?ref=d2-apify-li404-b1) | Live `HTTP 200`; `16` live LinkedIn capabilities (`company_profile`/`profile_search`/`jobs`/`comments`/`followers` `$0.56/1K`, `person_profile` `$0.78/1K`, `employees`/`post_detail` `$0.79/1K`, `ads` `$0.94/1K`, `company_posts` `$2.32/1K`, `person_posts` `$4.00/1K`; Failed synchronous calls are not charged) |
| 13 | Qovia Xiaohongshu `HTTP 410` (`2026-12-27`) 6-to-6 migration & live catalog schema | **VERIFIED** | [`api.everyinfra.com/api/v1/social/catalog`](https://api.everyinfra.com/api/v1/social/catalog) · [`everyinfra.com/en/xiaohongshu-api`](https://everyinfra.com/en/xiaohongshu-api?ref=d2-qovia-xhs410-b1) | Live `HTTP 200`; `POST /api/v1/social` uses `action` field (`note`, `search`, `comments` primary at `$5.56/1K`; `user_posts` for standard lightweight queries; check live catalog for `sub_comments`/`profile`; Qovia `raw.pgy.*` unaffected; Failed synchronous calls are not charged). |

---

## 2. Automated CI Gates (`tests/validate_skills_evidence.py`)

Every commit and weekly scheduled run enforces six deterministic checks:

1. **Agent Skills Spec Frontmatter**: Valid `---` YAML header, `name` matching directory slug (`^[a-z0-9]+(-[a-z0-9]+)*$`), non-empty `description`, and `<= 500` lines per `SKILL.md`.
2. **Inventory Parity**: Exact 1:1 parity across `skills/*/SKILL.md` (`29` skills), `README.md` catalog rows, and `tests/fixtures/catalog_snapshot.json`.
3. **Zero Stale Catalog Numbers**: Fails CI if legacy counts reappear as current live totals (`184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 71`, plus `17` standalone AI search tools).
4. **Copy & Attribution Hygiene**: Enforces strict pure-hyphen `?ref=` (`^[a-z0-9-]{3,32}$`, zero underscores) and blocks inaccurate billing claims, upstream processor names, legacy category labels, and non-USD credit terminology.
5. **Supply-Chain Safety**: Blocks bundled `node_modules`, binary payloads, and suspicious execution primitives across the repository.
6. **Fixture Regression Self-Test**: Executes negative regression cases in [`tests/fixtures/forbidden_regression_cases.json`](../tests/fixtures/forbidden_regression_cases.json) to guarantee the validator catches defects.

Run locally anytime with zero external dependencies:

```bash
python3 tests/validate_skills_evidence.py --strict
```
