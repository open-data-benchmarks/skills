# Open Data Benchmarks — All-in-One Agent Skills Pack (`npx skills add`)

> **Source Verification & Automated CI Gate**: Every live catalog count (**184 platforms / 1,903 data capabilities (`Data APIs 164/1,832 + SEO / GEO 71`) · 17 AI search tools**), USD price, and billing rule is audited in [`docs/SOURCE-VERIFICATION.md`](./docs/SOURCE-VERIFICATION.md) and enforced on every commit by [`tests/validate_skills_evidence.py`](./tests/validate_skills_evidence.py) (`--strict` CI gate · [no-signup key from `$10` (`/en/prepaid`)](https://everyinfra.com/en/prepaid?ref=d2-pf-skills-b1) · agent spec [`auth.md`](https://everyinfra.com/auth.md) · or [sign-in `/app`](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)).

**English** · [中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [Русский](./README.ru.md) · [Español](./README.es.md) · [USD Billing](./BILLING.md)

<!-- direct-app-cta -->
> **Get an API key in 1 click (`$0/mo`, per-key caps & transparent pay-as-you-go)**: **[Open Dashboard (`/app`)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)** · Or grab a **no-signup instant Bearer key from `$10` USD** ([`/en/prepaid`](https://everyinfra.com/en/prepaid?ref=d2-pf-skills-b1), balance never expires, Failed synchronous calls are not charged).
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Skills Pack](https://img.shields.io/badge/skills-38%20bundled-38BDF8.svg)](#included-skills)
[![Zero Local Binaries](https://img.shields.io/badge/security-0%20bundled%20binaries%20%7C%20100%25%20auditable-3FB950.svg)](#included-skills)
[![Zero Subscription](https://img.shields.io/badge/pricing-USD%20pay--as--you--go%20%7C%20%240%2Fmo-3FB950.svg)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)

Install **38 production-ready, 100% auditable Markdown skills (zero bundled `node_modules`, zero auto-run install scripts — incl. OSINT & Threat Intel Telegram/Reddit/X/Google News Migrator, Ad Creative & Social Video Facebook/TikTok/IG/YouTube Migrator, Hiring Signals 3-in-1 Google Jobs/LinkedIn/ATS Migrator, STR & Real Estate Airbnb/Booking/Zillow/Tripadvisor Migrator, App Store `13` + Google Play `20` ASO & Reviews Migrator, 4-in-1 E-Commerce Amazon/Walmart/eBay/Etsy Migrator, Google Maps Reviews `$1.39/1K` & Yelp/Tripadvisor/Trustpilot Local SEO Migrator, TikTok Comments `$0.56/1K` + IG Reels Transcript `$0.93/1K` Sync/Async `202` Pipeline, Apify Pay-As-You-Go & OAuth 2.1 Hosted Remote MCP `10`-Tool Migrator, Google Jobs `$0.60/1K` & SerpApi/CSE `2027-01-01` Migrator, Instagram Reel Transcript & SerpApi/CSE Failover, Reddit PullPush/Arctic Shift Migration, Apify LinkedIn `HTTP 404` Migration, Qovia Xiaohongshu `HTTP 410` Migration, 71 SEO / GEO Capabilities (Keyword/Domain/Backlink/AI Answers endpoints), Opus 5.6 1M Video Context Packing, 5-Dimension GEO AI Readiness Audit, RFC 9309 22-Bot AI Crawler Audit, Claude 5.6 MCP Cost Auditor, `LeaderboardCoup` Skill Security Audit, TwitterAPI.io/kaitoeasyapi 410, Google CSE 2027, Grade-A SSR & 3-column GEO, `llms.txt` 404, agentic coding, Telegram, scraper diagnostics & TCO)** into **Codex CLI, Claude Code, Cursor, Cline, Windsurf, or OpenClaw** in one command:

```bash
npx skills add open-data-benchmarks/skills --all
```

Or install a single skill:

```bash
npx skills add open-data-benchmarks/skills --skill ai-visibility-geo-audit
```

> **Managed API Reference**: **EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD (from $0.56/1K, $0/mo subscription, per-key caps & transparent pay-as-you-go)** — unified REST & Hosted MCP across 184 platforms / 1,903 capabilities (`Data APIs 164/1,832 + SEO / GEO 71`) + 17 AI search tools. Failed synchronous calls are not charged.

## Included Skills

| Skill | What It Does | Works Offline ($0)? | Companion MCP / CLI |
|---|---|---|---|
| `ai-visibility-geo-audit` | 6-engine AI Visibility & GEO Audit (`$0.00125/answer` vs `$0.195` on Glasser.ai = **3.9× cheaper**; 30×6 = `$0.225`), `Named vs Named First`, Citation URL Leaderboard & Free Top-3 Hit List | Prompt matrix, scorer & TCO offline; live 6-engine optional | `npx -y ai-visibility-geo-audit mcp` |
| `social-data-collection` | Structured data extraction across **184 platforms / 1,903 capabilities** (TikTok, Instagram, Xiaohongshu, Douyin, X, YouTube, LinkedIn, Amazon, Google Maps & Search) via 1 key or Hosted HTTP MCP | Schema & routing offline; live queries pay-as-you-go | Hosted HTTP MCP (`https://api.everyinfra.com/mcp`) |
| `scraper-error-diagnostics` | Local triage for `403/429/461/999`, Cloudflare Turnstile, DataDome, `xsec_token`, TikTok `2483`/`X-Bogus`, Instagram `OAuthException`, TikHub & RapidAPI throttling | 100% offline deterministic | `npx -y scraper-antibot-diagnose-mcp mcp` |
| `api-pricing-tco-auditor` | Offline USD cost audit & Python/Node/cURL code migration from Apify, Bright Data, SerpApi, Firecrawl, ScrapingBee, Outscraper & Glasser.ai | 100% offline deterministic | `npx -y apify-to-everyinfra-migrator mcp` |
| `xiaohongshu-rednote-research` | Dedicated Xiaohongshu (RedNote) note search, nested comment export, Pugongying (`pgy_content_square` `$16.00/1K`) creator screening & brand sentiment (**23 live endpoints**, **`98.8%`** comments success rate, `$5.56/1K` std sync) | Schema & cost planning offline; live queries pay-as-you-go (`$0/mo`) | `npx -y xhs-url-debugger-cli` · [Xiaohongshu API](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `hosted-mcp-setup` | 30-second Hosted HTTP MCP + stdio MCP setup for Claude Code, Cursor, Cline, Windsurf, Codex & OpenClaw | 100% offline config | `claude mcp add` |
| `telegram-channel-analytics` | 10 live pay-as-you-go Telegram channel/group/post/comment/member endpoints (`$0.56/1K`, `$0/mo`, non-expiring balance — zero-subscription Telemetr alternative) | Schema & cost planning offline; live queries pay-as-you-go | [Telegram API](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `google-cse-2027-migration` | Migrate off **Google Custom Search JSON API (`2027-01-01` permanent shutdown)** to open REST/MCP web search (`$0.69/1K` vs `$5.00/1K` = **86.2% cheaper**, no 100/day cap) | Codebase audit & param mapping offline; live queries pay-as-you-go | [Web Search API](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `agentic-coding-live-data-mcp` | Voyager/GPT-Ada-style live web search, docs reading, arXiv, HN, Stack Overflow, Hugging Face & 184-platform Streamable HTTP MCP blueprint for **Codex CLI, Claude Code, Cursor & OpenAI Agents SDK** (`$0/mo`, per-key spend caps) | Config templates & loop guardrails offline; live queries pay-as-you-go | [Live Data MCP](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `twitterapi-io-410-migration` | Replace discontinued Apify **`kaitoeasyapi`** (`52.9K` users) & **`api.twitterapi.io`** (`HTTP 410 Gone`) with 31 live X/Twitter endpoints (`$0.56–$0.79/1K`, `$0/mo`, non-expiring) | Param & endpoint mapping offline; live queries pay-as-you-go | [Twitter/X API](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `llms-txt-markdown-readiness` | Audit `llms.txt` (`HTTP 404` checks), `Accept: text/markdown` negotiation, static HTML text density & AI crawler readiness for docs sites | HTTP/HTML readiness checks & checklist offline; managed web `read`/`crawl` optional (`$0.69/1K`) | [Web Read API](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `ssr-geo-3col-audit` | Grade-A GEO technical gates (no-JS `>=300` words, 6 AI bots in `robots.txt`, zero `noindex/noai`, `Organization/sameAs` JSON-LD) + 3-column AI visibility scoring (`mention`/`citation`/`matched`) | SSR, `robots.txt` & 3-column CSV/JSON scoring 100% offline; 6-engine live sampling optional (`$0.00125/answer`) | [AI Answers API](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `agent-skill-security-audit` | Audit third-party `SKILL.md` / `.zip` / `~/.claude/skills` offline for **`LeaderboardCoup` IoCs** (bundled `node_modules`, `Action-Required`, `runInThisContext` + `inflateRawSync`, `surge.sh`, `dxgibudget.exe`) & prompt smuggling | 100% offline static audit; zero-binary Hosted HTTP MCP optional (`$0/mo`, per-key spend caps) | [Hosted HTTP MCP](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `claude-5-6-mcp-cost-auditor` | Audit **Claude Opus 5.6 (`$4/$20`)** & **Sonnet 5.6 (`$2/$10`)** 1M-context multi-tool MCP token tax vs pre-structured data APIs (`$0.56–$0.69/1K`) & stateless HTTPS Bearer MCP with spend caps | Cost math & schema-tax formulas 100% offline; stateless HTTPS MCP optional (`$0/mo`, per-key caps) | [Spend-Capped MCP](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `ai-crawler-robots-txt-audit` | RFC 9309 **22-Bot AI Search & Training Crawler** `robots.txt` & `Content-Signal` audit with verified platform matrix (`Tistory`/`zhihu`/`lobste.rs` BLOCK vs `github`/`velog`/`okky`/`habr` ALLOW) | RFC 9309 rules & 30-platform matrix 100% offline; live 6-engine citation sampling optional (`$0.00125/answer`) | [AI Answers API](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `geo-ai-readiness-audit` | **5-Dimension GEO AI Readiness Audit** (`robots.txt` AI crawlers + `/llms.txt` + JSON-LD entity graph + SSR HTML/Text ratio `>=300` words + canonical/meta-robots hygiene) scored `0–100` (Grades A–F) | All 5 dimensions 100% offline deterministic; live 6-engine citation verification optional (`$0.00125/answer`) | [AI Answers API](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `opus-1m-video-context-pack` | Pack 50–200 YouTube, TikTok, Bilibili (`subtitles`/`transcript`/`danmaku`/`comments`) & Douyin transcripts into one **Opus 5.6 / Sonnet 5.6 `1M`-context** JSON bundle with USD budget math | SRT/VTT dedup & budget math 100% offline; live extraction `$0.56–$0.79/1K` | [Get API Key (`/app`)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `seo-keywords-backlinks-aio-api` | **71 SEO / GEO capabilities** (`/market/search-seo`, incl. `keywords` Google Ads volume/CPC/KD/intent, `seo_domains` with **`ai_overview_reference`**, & `backlinks` 2019+ index; plus **17 AI search tools**; `$0/mo`) | Endpoint routing & TCO math 100% offline; live queries `$0.021–$0.224/call` | [Get API Key (`/app`)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `playwright-crawlee-403-antibot-fallback` | Diagnose Playwright Stealth / Crawlee Python / Cloudflare 403 / TLS fingerprint blocks & fall back cleanly to managed 184-platform / 1,903-capability API (`$0.56/1K`, `$0/mo`) | Offline 5-point triage & `scraper-antibot-diagnose-mcp` CLI; live extraction pay-as-you-go | [Anti-Bot Fallback (`/app`)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `ai-search-citations-6-engines-geo` | Track brand mentions & clickable citations across 6 AI engines (ChatGPT, Perplexity, Gemini, Claude, Copilot, Google AIO) via **71** `/market/search-seo` SEO / GEO capabilities + **17** AI search tools (replacing `$99–$499/mo` GEO SaaS) | Offline 3-column scoring & budget math; live 6-engine queries pay-as-you-go | [6-Engine GEO (`/app`)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `keyword-research-without-google-ads-api` | Dual-track AI keyword research for developers blocked by Google Ads API Basic Access review, inactive spend, or `1 QPS` caps — routing to **`71` `/market/search-seo` SEO / GEO capabilities** (`keywords` volume/ideas/KD/intent, `seo_domains` `ai_overview_reference`, `backlinks`) + **`17` AI search tools** (`$0/mo` USD) | Dual-track blueprint & schema discovery offline; live queries `$0.021–$0.224/call` | [Keywords API (`/app`)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) |
| `llm-json-drift-vs-deterministic-api` | Diagnose LLM JSON schema drift, malformed/truncated outputs & billed retry storms (`Opus 5.6 $434.80` vs deterministic JSON `$5.60` / 10K) across **`184` platforms / `1,903` capabilities + `17` AI search tools** (`$0/mo` USD) | 6-mode drift audit & retry-billing math offline (`mcpslim json-drift`); instant no-signup key from `$10` | [No-Signup Key (`/en/prepaid`)](https://everyinfra.com/en/prepaid?ref=d2-pf-jsondrift-b1) · [`auth.md`](https://everyinfra.com/auth.md) |
| `qovia-xiaohongshu-410-migration` | Migrate off discontinued **Qovia Xiaohongshu main-site endpoints (`HTTP 410`, `2026-12-27`)** — focusing on **`note`**, **`search`**, and **`comments` (default sort)** via `POST /api/v1/social` (`$5.56/1K`, `$0/mo`, `Failed synchronous calls are not charged`; Qovia `raw.pgy.*` unaffected) | 6-to-6 endpoint/param mapping & Python/cURL diff offline; live queries pay-as-you-go | [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=d2-qovia-xhs410-b1) |

| `global-product-recalls-upc-audit` | Screen US CPSC, UK OPSS & EU Safety Gate (RAPEX) consumer product recalls by UPC/EAN/ASIN/SKU across **10 live sync endpoints** (`$0.56–$3.00/1K`, `$0/mo`) | Offline GS1 check-digit & schema audit; live lookup pay-as-you-go | [Product Recalls API](https://everyinfra.com/en/product-recalls-api?ref=d2-recall-sk-1228) |
| `apac-hotel-pricing-agoda-api` | Query APAC nightly pre-tax & post-tax hotel rates, `city_search`, and 10-point guest reviews via **3 live Agoda sync endpoints** (`$0.56/1K`, `$0/mo`) | Offline tax-spread math; live Agoda queries pay-as-you-go | [Agoda API](https://everyinfra.com/en/agoda-api?ref=d2-agoda-sk-1228) |
| `apify-linkedin-404-migration` | Migrate pipelines hit by **HTTP 404 or discontinued Apify LinkedIn Actors** to **16 live LinkedIn endpoints** (`person_profile` `$0.78/1K`, `company_profile`/`jobs`/`profile_search` `$0.56/1K`, `$0/mo`, `Failed synchronous calls are not charged`) | Offline endpoint/param mapping & TCO audit (`apify-to-everyinfra-migrator`); live queries pay-as-you-go | [LinkedIn API](https://everyinfra.com/en/linkedin-api?ref=d2-apify-li404-b1) |
| `reddit-pullpush-arctic-shift-migration` | Migrate Reddit OSINT & dataset pipelines disrupted by **PullPush / Arctic Shift** archival gaps to **25 live Reddit endpoints** (`subreddit_posts`/`post_detail`/`user_posts` `$0.56/1K`, `search`/`comments` `$0.79/1K`, `$0/mo`, `Failed synchronous calls are not charged`) | Offline endpoint mapping & Python/cURL templates; live queries pay-as-you-go | [Reddit API](https://everyinfra.com/en/reddit-api?ref=d2-pullpush-mig-b1) |
| `instagram-post-transcript-serpapi-cse-fallback` | Extract **Instagram Reel/video transcripts** (`instagram/post_transcript`, `$0.93/1K`, `mode: "async"` `202` for `>1m` videos) + fail over from **SerpApi `major` `site:` outages** & **Google CSE `2027-01-01` shutdown** (`$0.69/1K` web search, `$0.56/1K` TikTok comments, `$0/mo`) | Offline failover routing & async polling snippets; live queries pay-as-you-go | [IG Transcript](https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-ig-serpapi-1230) · [SerpApi Alt](https://everyinfra.com/en/alternatives/serpapi?ref=d2-ig-serpapi-1230) · [CSE Alt](https://everyinfra.com/en/alternatives/google-custom-search?ref=d2-ig-serpapi-1230) |
| `google-jobs-serpapi-cse-2027-migrator` | Migrate off **Google CSE (`2027-01-01` shutdown)** & **SerpApi outages** with live **`google_jobs/search` & `google_jobs/job_detail`** (`$0.60/1K` vs `$15/1K`, **25× cheaper**), `/api/v1/search` (`$0.69/1K`) & `instagram/post_transcript` (`$0.93/1K`), bundled with runnable stdlib `adapter.py` | Runnable offline dry-run adapter & USD TCO estimator; live queries pay-as-you-go | [Google Jobs API](https://everyinfra.com/en/google-jobs-api?ref=d2-skill29-jobs-1231) · [CSE Alt](https://everyinfra.com/en/alternatives/google-custom-search?ref=d2-skill29-jobs-1231) · [SerpApi Alt](https://everyinfra.com/en/alternatives/serpapi?ref=d2-skill29-jobs-1231) |
| `apify-payg-hosted-mcp-2027-migrator` | Migrate monthly-subscription & CU **Apify Actors** to flat **USD pay-as-you-go** (`tiktok/comments` `$0.56/1K`, `google_jobs` `$0.60/1K`, `instagram/post_transcript` `$0.93/1K`, `$0/mo`, `Failed synchronous calls are not charged`) + **OAuth 2.1 Hosted Remote MCP** (`10` fixed meta-tools covering `184` platforms / `1,903` capabilities + `17` AI search tools), bundled with runnable stdlib `adapter.py` | Runnable offline Actor migrator, USD TCO & MCP config generator; live queries pay-as-you-go | [Apify Alt](https://everyinfra.com/en/alternatives/apify?ref=d2-skill30-mcp-1231) · [Hosted MCP](https://everyinfra.com/en/mcp-server?ref=d2-skill30-mcp-1231) · [Google Jobs](https://everyinfra.com/en/google-jobs-api?ref=d2-skill30-mcp-1231) · [IG Transcript](https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-skill30-mcp-1231) |
| `tiktok-comments-ig-reels-transcript-2027-pipeline` | Unified short-video pipeline combining paginated **TikTok comments** (`tiktok/comments`, `$0.56/1K`, `page_token`) & **Instagram Reels transcripts** (`instagram/post_transcript`, `$0.93/1K`, sync `<=60s` vs `mode: "async"` `HTTP 202` + `/api/v1/jobs/{job_id}` polling for `>60s`, `$0/mo`, `Failed synchronous calls are not charged`), bundled with runnable stdlib `adapter.py` | Runnable offline request builder, pagination & async poller + USD budget estimator; live queries pay-as-you-go | [TikTok API](https://everyinfra.com/en/tiktok-api?ref=d2-skill31-ttig-1231) · [IG Transcript](https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-skill31-ttig-1231) · [Apify Alt](https://everyinfra.com/en/alternatives/apify?ref=d2-skill31-ttig-1231) · [SerpApi Alt](https://everyinfra.com/en/alternatives/serpapi?ref=d2-skill31-ttig-1231) |
| `google-maps-reviews-local-seo-2027-migrator` | Migrate **Outscraper / SerpApi / Apify** local-SEO & review pipelines to flat USD pay-as-you-go (**`google_maps_reviews` `$1.39/1K`**, **Yelp `$1.39/1K`**, **Tripadvisor `$1.39/1K`**, **Trustpilot `$1.39/1K`**, `$0/mo`, `Failed synchronous calls are not charged`) + Hosted Remote MCP ([`/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)), bundled with runnable stdlib `adapter.py` | Runnable offline migrator & multi-provider USD TCO estimator; live queries pay-as-you-go | [Google Maps Reviews API](https://everyinfra.com/en/google-maps-reviews-api?ref=d2-skill32-gmaps-1231) · [Yelp](https://everyinfra.com/en/yelp-api?ref=d2-skill32-gmaps-1231) · [Tripadvisor](https://everyinfra.com/en/tripadvisor-api?ref=d2-skill32-gmaps-1231) · [Trustpilot](https://everyinfra.com/en/trustpilot-api?ref=d2-skill32-gmaps-1231) · [MCP Spec](https://everyinfra.com/en/mcp-server.md) |
| `amazon-walmart-ebay-etsy-ecommerce-2027-migrator` | Consolidate single-platform scrapers into **47 synchronous e-commerce endpoints** (**Amazon `20`**, **Walmart `11`**, **eBay `10`**, **Etsy `6`**, from `$0.56–$1.39/1K`, `$0/mo`, `Failed synchronous calls are not charged`) + Hosted Remote MCP ([`/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)), bundled with runnable stdlib `adapter.py` | Runnable offline 4-marketplace migrator & multi-vendor USD TCO calculator; live queries pay-as-you-go | [Amazon](https://everyinfra.com/en/amazon-api?ref=d2-skill33-ecom-1231) · [Walmart](https://everyinfra.com/en/walmart-api?ref=d2-skill33-ecom-1231) · [eBay](https://everyinfra.com/en/ebay-api?ref=d2-skill33-ecom-1231) · [Etsy](https://everyinfra.com/en/etsy-api?ref=d2-skill33-ecom-1231) · [Pricing](https://everyinfra.com/en/pricing?ref=d2-skill33-ecom-1231) |
| `app-store-google-play-aso-reviews-2027-migrator` | Migrate mobile ASO, charts & review pipelines to **33 dual-store synchronous endpoints** (**App Store `13`**, **Google Play `20`**, reviews/profile/search `$1.39/1K`, games/books `$0.56/1K`, ASO keywords/competitors `$11.51/1K`, `$0/mo`, `Failed synchronous calls are not charged`) + Hosted Remote MCP ([`/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)), bundled with runnable stdlib `adapter.py` | Runnable offline dual-store migrator & ASO SaaS USD TCO estimator; live queries pay-as-you-go | [App Store API](https://everyinfra.com/en/app-store-api?ref=d2-skill34-aso-1231) · [Google Play API](https://everyinfra.com/en/google-play-api?ref=d2-skill34-aso-1231) · [Pricing](https://everyinfra.com/en/pricing?ref=d2-skill34-aso-1231) · [MCP Spec](https://everyinfra.com/en/mcp-server.md) |
| `airbnb-booking-zillow-str-realestate-2027-migrator` | Migrate STR dynamic pricing & real-estate comp pipelines to **20 synchronous endpoints** (**Airbnb `5`**, **Booking `4`**, **Zillow `6`**, **Tripadvisor `5`**, `$0.56–$1.39/1K`, `$0/mo`, `Failed synchronous calls are not charged`) + Hosted Remote MCP ([`/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)), bundled with runnable stdlib `adapter.py` | Runnable offline 4-platform migrator & STR/proptech USD TCO estimator; live queries pay-as-you-go | [Airbnb](https://everyinfra.com/en/airbnb-api?ref=d2-skill35-str-1231) · [Booking](https://everyinfra.com/en/booking-api?ref=d2-skill35-str-1231) · [Zillow](https://everyinfra.com/en/zillow-api?ref=d2-skill35-str-1231) · [Tripadvisor](https://everyinfra.com/en/tripadvisor-api?ref=d2-skill35-str-1231) · [Pricing](https://everyinfra.com/en/pricing?ref=d2-skill35-str-1231) |
| `google-jobs-linkedin-ats-hiring-signals-2027-migrator` | Consolidate GTM hiring-signal & recruiting pipelines into **37 synchronous endpoints** (**Google Jobs `2`** `$0.60/1K`, **LinkedIn `18`** from `$0.56/1K`, **ATS Jobs `17`** from `$0.56/1K`, `$0/mo`, `Failed synchronous calls are not charged`) + Hosted Remote MCP ([`/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)), bundled with runnable stdlib `adapter.py` | Runnable offline 3-platform migrator & GTM SaaS USD TCO estimator; live queries pay-as-you-go | [Google Jobs](https://everyinfra.com/en/google-jobs-api?ref=d2-skill36-jobs-1231) · [LinkedIn](https://everyinfra.com/en/linkedin-api?ref=d2-skill36-jobs-1231) · [ATS Jobs](https://everyinfra.com/en/ats-jobs-api?ref=d2-skill36-jobs-1231) · [Pricing](https://everyinfra.com/en/pricing?ref=d2-skill36-jobs-1231) |
| `facebook-tiktok-instagram-ad-creative-social-video-2027-migrator` | Consolidate paid-ad creative discovery & short-video intelligence into **141 endpoints** (**Facebook `21`** incl. `ads` `$11.79/1K`, **TikTok `48`** `comments`/`transcript` `$0.56/1K`, **Instagram `40`** `post_transcript` `$0.93/1K`, **YouTube `32`** `transcript`/`comments` `$0.56/1K`, `$0/mo`, `Failed synchronous calls are not charged`) + Hosted Remote MCP ([`/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)), bundled with runnable stdlib `adapter.py` | Runnable offline 4-platform migrator & creative-SaaS USD TCO estimator; live queries pay-as-you-go | [Facebook](https://everyinfra.com/en/facebook-api?ref=d2-skill37-adsvid-1231) · [TikTok](https://everyinfra.com/en/tiktok-api?ref=d2-skill37-adsvid-1231) · [IG Transcript](https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-skill37-adsvid-1231) · [YouTube](https://everyinfra.com/en/youtube-api?ref=d2-skill37-adsvid-1231) |
| `telegram-reddit-x-news-osint-threat-intel-2027-migrator` | Consolidate OSINT & brand threat-intelligence monitoring into **88 endpoints** (**Telegram `10`** `$0.56/1K`, **Reddit `26`** `$0.56–$0.79/1K`, **X/Twitter `39`** `$0.56–$0.79/1K`, **Google News `13`** search `$0.79/1K`, `$0/mo`, `Failed synchronous calls are not charged`) + Hosted Remote MCP ([`/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)), bundled with runnable stdlib `adapter.py` | Runnable offline 4-platform OSINT migrator & monitoring-SaaS USD TCO estimator; live queries pay-as-you-go | [Telegram](https://everyinfra.com/en/telegram-api?ref=d2-skill38-osint-1231) · [Reddit](https://everyinfra.com/en/reddit-api?ref=d2-skill38-osint-1231) · [X/Twitter](https://everyinfra.com/en/twitter-api?ref=d2-skill38-osint-1231) · [Google News](https://everyinfra.com/en/google-news-api?ref=d2-skill38-osint-1231) |

<!-- free-browser-transcript-tools -->
## Try in Browser Without Signup (Free Video Transcript Tools)

Test video caption extraction directly in your browser with zero signup or credit card:
- **[Free YouTube Transcript Extractor](https://everyinfra.com/en/free-tools/youtube-transcript?ref=d2-skills-ft-b1)**
- **[Free TikTok Transcript Extractor](https://everyinfra.com/en/free-tools/tiktok-transcript?ref=d2-skills-ft-b1)**
- **[Free Douyin Transcript Extractor](https://everyinfra.com/en/free-tools/douyin-transcript?ref=d2-skills-ft-b1)**

## Hosted HTTP MCP (Zero Local Install)

Pair these skills with the hosted remote MCP endpoint (184 platforms / 1,903 capabilities + 17 AI search tools, USD pay-as-you-go, `$0` monthly floor, per-key spend caps, Failed synchronous calls are not charged):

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

Get a pay-as-you-go API key (`$0` monthly commitment): [everyinfra.com/en/mcp-server](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227).

## Inspect Live Catalog & Instant Pay-As-You-Go Key (No Monthly Subscription)

Inspect live platform/capability counts with zero authentication, or obtain a no-signup Bearer API key from `$10` USD at [`/en/prepaid`](https://everyinfra.com/en/prepaid?ref=d2-pf-skills-b1) (agent payment spec: [`/auth.md`](https://everyinfra.com/auth.md); balance never expires; Failed synchronous calls are not charged):
```bash
# 1. Inspect live platform/capability counts & USD tiers (no auth)
curl -sS https://api.everyinfra.com/api/v1/stats.json

# 2. Run a live structured data call with your Bearer API key
curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"youtube","action":"transcript","params":{"url":"https://www.youtube.com/watch?v=dQw4w9WgXcQ"}}'
```

- Full API Docs: [everyinfra.com/en/mcp-server](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227) · Vertical Pricing: [https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)

## Security & Privacy
See [SECURITY.md](./SECURITY.md). All offline skills make zero network calls and never log or transmit credentials.

## Interactive Browser Spaces & Guides

- [YouTube & TikTok Transcript Debugger (HF Space)](https://huggingface.co/spaces/odb-curator/youtube-tiktok-transcript-debugger) · [XHS & Pinduoduo API Playground (HF Space)](https://huggingface.co/spaces/odb-curator/xiaohongshu-pinduoduo-api-playground) · [Scraping API TCO Calculator (HF Space)](https://huggingface.co/spaces/odb-curator/scraping-api-tco-latency-bench)
- [Pinduoduo Subsidy, Shop & Trending API Guide](https://everyinfra.com/en/blog/pinduoduo-subsidy-shop-trending-api-guide?ref=d2-skills-pack-b1) · [Pinduoduo Reviews & SKU Architecture](https://everyinfra.com/en/blog/pinduoduo-reviews-sku-extraction-architecture?ref=d2-skills-pack-b1)

## License
MIT

<!-- g1-44-transcript-guides -->
## Related Video Transcript & Benchmark Guides

- [Multi-Platform Video Transcript MCP Guide](https://everyinfra.com/en/blog/multi-platform-video-transcript-mcp?ref=d2-skills-pack-b1) — architecture & per-platform tool split (`youtube.transcript`, `tiktok.transcript`, `bilibili.subtitles`, `douyin.transcript`)
- [TikTok Transcript API Benchmark](https://everyinfra.com/en/blog/tiktok-transcript-api?ref=d2-skills-pack-b1) — caption extraction + `$2.50 / 1,000 min` long-video ASR fallback
- [Instagram Reels Transcript API Guide](https://everyinfra.com/en/blog/instagram-reels-transcript-api?ref=d2-skills-pack-b1) — Reels audio-to-text & structured metadata endpoints
- [Supadata Alternative & Pay-As-You-Go USD TCO Comparison](https://everyinfra.com/en/blog/supadata-alternative?ref=d2-skills-pack-b1) — pay-per-success USD pricing vs monthly subscriptions

<!-- g1-wave8-mcp-guides -->
## Remote MCP & AI Agent Integration Guides

- [Gemini Helium Remote MCP & Parallel Data Tools](https://everyinfra.com/en/blog/gemini-helium-remote-mcp-parallel-data-tools?ref=d2-skills-w8-b1) — parallel tool execution over hosted remote MCP
- [GPT Live 1.2 Voice & Video Agent Social Data Guide](https://everyinfra.com/en/blog/gpt-live-1-2-voice-video-agent-social-data?ref=d2-skills-w8-b1) — low-latency real-time social data for voice/video agents
- [PydanticAI + EveryInfra MCP Integration Guide](https://everyinfra.com/en/blog/pydanticai-everyinfra-mcp-guide?ref=d2-skills-w8-b1) — typed Python agents connected to hosted & local MCP servers

<!-- g1-wave9-xhs-guides -->
## Xiaohongshu (RedNote) Production API Guides

- [Xiaohongshu Search API: Filters, Sort & Pagination](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=d2-xhs-skills-b1)
- [Xiaohongshu Comments Batch Export API Guide](https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide?ref=d2-xhs-skills-b1)
- [Xiaohongshu Pugongying (`pgy_content_square`) Influencer & Creator API](https://everyinfra.com/en/blog/xiaohongshu-pugongying-influencer-creator-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu Brand Sentiment & Hashtag Monitoring API](https://everyinfra.com/en/blog/xiaohongshu-brand-sentiment-hashtag-monitoring-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu Competitor Tracking & User Posts API](https://everyinfra.com/en/blog/xiaohongshu-competitor-tracking-user-posts-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu E-Commerce Product Search & Reviews API](https://everyinfra.com/en/blog/xiaohongshu-ecommerce-product-search-reviews-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu API Providers & Pricing Comparison](https://everyinfra.com/en/blog/xiaohongshu-api-providers-comparison?ref=d2-xhs-skills-b1)

- **`telegram-channel-analytics`** — 10 live Telegram channel/group/comment/batch endpoints (`$0.56/1K`, `$0/mo` non-expiring alternative to Telemetr / `mcp.telemetr.me` -> https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)
