---
name: app-store-google-play-aso-reviews-2027-migrator
description: "Migrate App Store and Google Play ASO, keyword intelligence, and review monitoring pipelines off $99–$499/mo ASO SaaS subscriptions and fragile scrapers to 33 live synchronous pay-as-you-go USD endpoints (app_store 13 caps, google_play 20 caps; reviews/profile/search at $1.39/1K, games/books from $0.56/1K, keywords_for_app/competitors/bulk_metrics at $11.51/1K; $0/mo subscription, Failed synchronous calls are not charged) plus Hosted Remote MCP (/en/mcp-server.md, 184 platforms / 1,903 capabilities + 17 AI search tools)."
---

# App Store (`13`) & Google Play (`20`) ASO & Reviews API Migrator (2027)

Consolidate mobile app review monitoring, top-chart tracking, and ASO keyword/competitor intelligence across **Apple App Store (`13` endpoints)** and **Google Play (`20` endpoints)** (`33` synchronous endpoints total) onto a single **USD pay-as-you-go** API and **Hosted Remote MCP server** (`https://everyinfra.com/en/mcp-server.md`).

- **Live Verified Dual-Store Coverage (`33` endpoints within `184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **App Store (`13` endpoints)**: `search`, `profile`, `reviews` at **`$1.39 / 1K`** (`$0.001389/call`); `top_chart` at **`$3.19 / 1K`** (`$0.003194/call`); `keywords_for_app`, `bulk_metrics`, `competitors`, `keyword_intersection` at **`$11.51 / 1K`** (`$0.011514/call`).
  - **Google Play (`20` endpoints)**: `games` & `books` from **`$0.56 / 1K`** (`$0.000556/call`); `search`, `profile`, `reviews` at **`$1.39 / 1K`** (`$0.001389/call`); `keywords_for_app`, `bulk_metrics`, `competitors` at **`$11.51 / 1K`** (`$0.011514/call`).
- **Deterministic Billing Guarantee**: `$0/mo` subscription, non-expiring USD top-ups from `$10`, and **Failed synchronous calls are not charged.**
- **Canonical Verified References (`HTTP 200`)**:
  - App Store API (`13` endpoints): [`everyinfra.com/en/app-store-api`](https://everyinfra.com/en/app-store-api?ref=d2-skill34-aso-1231)
  - Google Play API (`20` endpoints): [`everyinfra.com/en/google-play-api`](https://everyinfra.com/en/google-play-api?ref=d2-skill34-aso-1231)
  - Transparent USD Pricing: [`everyinfra.com/en/pricing`](https://everyinfra.com/en/pricing?ref=d2-skill34-aso-1231)
  - Agent-Readable Hosted MCP Spec: [`everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)

---

## 1. Dual-Store Unified Request Contract (`POST https://api.everyinfra.com/api/v1/social`)

| Store | Workflow | `platform` / `action` | Required Params | Verified USD Rate |
|---|---|---|---|---:|
| **App Store** (`13` caps) | App reviews / profile / store search | `app_store` / `reviews` · `profile` · `search` | `app_id` or `keyword` | **`$1.39 / 1K`** (`$0.001389/call`) |
| **App Store** (`13` caps) | Top charts (`free`/`paid`/`grossing`) | `app_store` / `top_chart` | *(optional `country`, `chart`, `category_id`)* | **`$3.19 / 1K`** (`$0.003194/call`) |
| **App Store** (`13` caps) | ASO keywords, competitors, bulk metrics | `app_store` / `keywords_for_app` · `competitors` · `bulk_metrics` · `keyword_intersection` | `app_id` or `app_ids` | **`$11.51 / 1K`** (`$0.011514/call`) |
| **Google Play** (`20` caps) | App reviews / profile / store search | `google_play` / `reviews` · `profile` · `search` | `app_id` or `keyword` | **`$1.39 / 1K`** (`$0.001389/call`) |
| **Google Play** (`20` caps) | Games / Books listings & charts | `google_play` / `games` · `books` | `keyword` *(optional on `games`)* | **`$0.56 / 1K`** (`$0.000556/call`) |
| **Google Play** (`20` caps) | ASO keywords, competitors, bulk metrics | `google_play` / `keywords_for_app` · `competitors` · `bulk_metrics` | `app_id` or `app_ids` | **`$11.51 / 1K`** (`$0.011514/call`) |

---

## 2. Hosted Remote MCP for Mobile Growth & ASO Agents

AI agents running daily release-sentiment triage or competitor keyword diffs can load [`https://everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md) and connect directly to `https://everyinfra.com/mcp` (OAuth 2.1) or `https://api.everyinfra.com/mcp` (Bearer token) — accessing all `33` App Store + Google Play endpoints alongside `182` other platforms through **10 fixed meta-tools**.

---

## 3. Runnable Offline Migrator & ASO USD TCO Estimator (`adapter.py`)

This skill bundles a zero-dependency Python stdlib helper at `skills/app-store-google-play-aso-reviews-2027-migrator/adapter.py`:

```bash
# 1. Migrate a legacy iTunes/SerpApi App Store reviews call (offline, $0)
python3 skills/app-store-google-play-aso-reviews-2027-migrator/adapter.py \
  --mode migrate \
  --store app_store \
  --action reviews \
  --input '{"product_id": "284882215", "country": "US", "sort": "mostRecent"}'

# 2. Migrate a Google Play reviews or ASO keywords call (offline, $0)
python3 skills/app-store-google-play-aso-reviews-2027-migrator/adapter.py \
  --mode migrate \
  --store google_play \
  --action keywords_for_app \
  --input '{"packageName": "com.spotify.music", "country": "US"}'

# 3. Compare $299/mo ASO SaaS subscription vs EveryInfra dual-store USD pay-as-you-go
python3 skills/app-store-google-play-aso-reviews-2027-migrator/adapter.py \
  --mode tco \
  --review-calls 20000 \
  --aso-keyword-calls 500 \
  --saas-monthly-usd 299
```

Add `--execute` with `EVERYINFRA_API_KEY` set in your environment to run a live synchronous call. **Failed synchronous calls are not charged.**
