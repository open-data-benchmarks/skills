---
name: vc-pe-deal-sourcing-startup-signals-2027-migrator
description: "Migrate VC/PE startup deal-sourcing and alternative-data pipelines off $15,000–$40,000/yr data terminals to 70 live pay-as-you-go USD endpoints (69 sync + 1 async linkedin/comments) across LinkedIn (18), ATS Jobs (17), Google Jobs (2, $0.60/1K), App Store (13), and Google Play (20) plus Hosted Remote MCP (/en/mcp-server.md, $0/mo subscription, Failed synchronous calls are not charged, 184 platforms / 1,903 capabilities + 17 AI search tools)."
---

# VC / PE Deal Sourcing & Startup Growth Signals 5-in-1 API Migrator (2027)

Track startup headcount velocity, executive hiring spikes, ATS org expansion, and mobile app review/download traction across **70 live endpoints (`69` sync + `1` async `linkedin/comments`)** — strictly **USD pay-as-you-go** (`$0/mo` subscription, non-expiring balance from `$10`, **Failed synchronous calls are not charged**).

- **Live Verified 5-Platform VC/PE Stack (`70` endpoints within `184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **LinkedIn (`18` endpoints = `17` sync + `1` async `comments`)**: `company_profile`, `jobs`, `profile_search` at **`$0.56 / 1K`**; `person_profile` **`$0.78 / 1K`**; `employees` **`$0.79 / 1K`** (`linkedin/comments` is async and billed once created).
  - **ATS Jobs (`17` sync endpoints)**: `job_detail` **`$0.56 / 1K`**; `employers` **`$3.00 / 1K`**; `company_stats` **`$6.00 / 1K`**; `company_jobs` / `compensation` **`$11.19 / 1K`**.
  - **Google Jobs (`2` sync endpoints)**: `search` & `job_detail` at **`$0.60 / 1K`** (`$0.000597/call`).
  - **App Store (`13` sync endpoints)**: `reviews`, `profile`, `search` at **`$1.39 / 1K`**; `top_chart` **`$3.19 / 1K`**; `bulk_metrics` **`$11.51 / 1K`**.
  - **Google Play (`20` sync endpoints)**: `games`/`books` **`$0.56 / 1K`**; `reviews`, `profile`, `search` **`$1.39 / 1K`**; `bulk_metrics` **`$11.51 / 1K`**.
- **Canonical Verified References (`HTTP 200`)**:
  - LinkedIn API (`18` caps): [`everyinfra.com/en/linkedin-api`](https://everyinfra.com/en/linkedin-api?ref=d2-skill41-vcdeal-1231)
  - ATS Jobs API (`17` caps): [`everyinfra.com/en/ats-jobs-api`](https://everyinfra.com/en/ats-jobs-api?ref=d2-skill41-vcdeal-1231)
  - Google Jobs API (`2` caps, `$0.60/1K`): [`everyinfra.com/en/google-jobs-api`](https://everyinfra.com/en/google-jobs-api?ref=d2-skill41-vcdeal-1231)
  - App Store API (`13` caps): [`everyinfra.com/en/app-store-api`](https://everyinfra.com/en/app-store-api?ref=d2-skill41-vcdeal-1231)
  - Google Play API (`20` caps): [`everyinfra.com/en/google-play-api`](https://everyinfra.com/en/google-play-api?ref=d2-skill41-vcdeal-1231)
  - Transparent USD Pricing: [`everyinfra.com/en/pricing`](https://everyinfra.com/en/pricing?ref=d2-skill41-vcdeal-1231)
  - Agent-Readable Hosted MCP Spec: [`everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)

---

## 1. Unified VC / PE Signal Contract (`POST https://api.everyinfra.com/api/v1/social`)

| Signal Layer | Platform (`Caps`) | Primary Actions | Sync / Async | Verified USD Rate |
|---|---|---|---|---:|
| **Founder & Headcount Velocity** | `linkedin` (`18`) | `company_profile`, `employees`, `person_profile`, `jobs` | `17` sync + `1` async (`comments`) | `$0.56–$0.79 / 1K` |
| **ATS Open-Req Acceleration** | `ats_jobs` (`17`) | `company_stats`, `company_jobs`, `compensation`, `job_detail` | `17` sync | `$0.56–$11.19 / 1K` |
| **Cross-Market Hiring Breadth** | `google_jobs` (`2`) | `search`, `job_detail` | `2` sync | **`$0.60 / 1K`** |
| **iOS Consumer Traction** | `app_store` (`13`) | `reviews`, `profile`, `top_chart`, `bulk_metrics` | `13` sync | `$1.39–$11.51 / 1K` |
| **Android Consumer Traction** | `google_play` (`20`) | `reviews`, `profile`, `games`, `bulk_metrics` | `20` sync | `$0.56–$11.51 / 1K` |

---

## 2. Hosted Remote MCP for Deal-Team Research Agents

Investment-committee and sourcing agents scoring Seed–Series B breakout companies can load [`https://everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md) and connect directly to `https://everyinfra.com/mcp` (OAuth 2.1) or `https://api.everyinfra.com/mcp` (Bearer token) — calling all `70` VC/PE signal endpoints alongside `179` other platforms through **10 fixed meta-tools**.

---

## 3. Runnable Offline Migrator & Quarterly 50K VC Pipeline USD TCO Estimator (`adapter.py`)

This skill bundles a zero-dependency Python stdlib helper at `skills/vc-pe-deal-sourcing-startup-signals-2027-migrator/adapter.py`:

```bash
# 1. Estimate quarterly 50,000-call VC sourcing pipeline vs $4,500/qtr terminal license (offline, $0)
python3 skills/vc-pe-deal-sourcing-startup-signals-2027-migrator/adapter.py \
  --mode tco-quarterly \
  --linkedin-calls 18000 \
  --ats-calls 2000 \
  --google-jobs-calls 10000 \
  --app-store-calls 10000 \
  --google-play-calls 10000 \
  --terminal-quarterly-usd 4500

# 2. Migrate a company headcount or ATS hiring-velocity signal check (offline, $0)
python3 skills/vc-pe-deal-sourcing-startup-signals-2027-migrator/adapter.py \
  --mode migrate \
  --platform linkedin \
  --action employees \
  --input '{"companySlug": "vercel", "location": "San Francisco"}'
```

Add `--execute` with `EVERYINFRA_API_KEY` set in your environment to send a live request. **Failed synchronous calls are not charged.**
