---
name: yelp-tripadvisor-trustpilot-gmaps-reputation-2027-migrator
description: "Migrate multi-location brand reputation and customer-review monitoring pipelines across Yelp (3 sync caps), Tripadvisor (5 sync caps), Trustpilot (3 sync caps), and Google Maps Reviews (7 sync caps) — 18 live synchronous pay-as-you-go USD endpoints ($0.56–$1.39/1K core, $0/mo subscription, Failed synchronous calls are not charged) plus Hosted Remote MCP (/en/mcp-server.md, 184 platforms / 1,903 capabilities + 17 AI search tools)."
---

# Brand Reputation & Customer Reviews 4-in-1 API Migrator: Yelp, Tripadvisor, Trustpilot & Google Maps Reviews (2027)

Unify cross-platform star-rating tracking, negative-review alerting, and sentiment ETL across **Yelp (`3`)**, **Tripadvisor (`5`)**, **Trustpilot (`3`)**, and **Google Maps Reviews (`7`)** — **`18` synchronous endpoints (`18` sync / `0` async)** — onto one **USD pay-as-you-go** REST API and **Hosted Remote MCP server** (`https://everyinfra.com/en/mcp-server.md`).

- **Live Verified 4-Platform Reputation Stack (`18` sync endpoints within `184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **Yelp (`3` sync)**: `search`, `profile`, `reviews` at **`$1.39 / 1K`** (`$0.001389/call`).
  - **Tripadvisor (`5` sync)**: `search`, `profile`, `reviews`, `restaurants`, `attractions` at **`$1.39 / 1K`** (`$0.001389/call`).
  - **Trustpilot (`3` sync)**: `profile` & `reviews` at **`$1.39 / 1K`** (`$0.001389/call`); `search` at **`$3.03 / 1K`** (`$0.003028/call`).
  - **Google Maps Reviews (`7` sync)**: `search_suggest` & `business_posts` at **`$0.56 / 1K`** (`$0.000556/call`); `search`, `profile`, `reviews`, `contributor_reviews` at **`$1.39 / 1K`** (`$0.001389/call`); `business_listings` at **`$15.36 / 1K`** (`$0.015361/call`).
- **Deterministic Billing Guarantee**: `$0/mo` subscription, non-expiring USD top-ups from `$10`, and **Failed synchronous calls are not charged.**
- **Canonical Verified References (`HTTP 200`)**:
  - Yelp API (`3` sync): [`everyinfra.com/en/yelp-api`](https://everyinfra.com/en/yelp-api?ref=d2-skill43-rep-1231)
  - Tripadvisor API (`5` sync): [`everyinfra.com/en/tripadvisor-api`](https://everyinfra.com/en/tripadvisor-api?ref=d2-skill43-rep-1231)
  - Trustpilot API (`3` sync): [`everyinfra.com/en/trustpilot-api`](https://everyinfra.com/en/trustpilot-api?ref=d2-skill43-rep-1231)
  - Google Maps Reviews API (`7` sync): [`everyinfra.com/en/google-maps-reviews-api`](https://everyinfra.com/en/google-maps-reviews-api?ref=d2-skill43-rep-1231)
  - Native Markdown Pricing Spec: [`everyinfra.com/en/pricing.md`](https://everyinfra.com/en/pricing.md)
  - Agent-Readable Hosted MCP Spec: [`everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)

---

## 1. Unified 4-in-1 Reputation Request Contract (`POST https://api.everyinfra.com/api/v1/social`)

| Platform | Sync Caps | Core Reputation Actions | Required Params | Verified USD Rate |
|---|---:|---|---|---:|
| **Yelp** | `3` | `reviews`, `profile`, `search` | `url` or `keyword` | **`$1.39 / 1K`** (`$0.001389/call`) |
| **Tripadvisor** | `5` | `reviews`, `profile`, `search`, `restaurants`, `attractions` | `url` or `keyword` | **`$1.39 / 1K`** (`$0.001389/call`) |
| **Trustpilot** | `3` | `reviews`, `profile`, `search` | `company` or `keyword` | **`$1.39 / 1K`** (`search` `$3.03/1K`) |
| **Google Maps Reviews** | `7` | `reviews`, `profile`, `search`, `business_posts`, `search_suggest`, `contributor_reviews`, `business_listings` | `url`, `keyword`, `contributor`, or `category` | **`$0.56–$1.39 / 1K`** core (`listings` `$15.36/1K`) |

---

## 2. Hosted Remote MCP for CX & Multi-Location Brand Ops Agents

CX and brand-reputation agents monitoring 1-star spikes across hundreds of storefronts can load [`https://everyinfra.com/en/pricing.md`](https://everyinfra.com/en/pricing.md) and [`https://everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md) and connect directly to `https://everyinfra.com/mcp` (OAuth 2.1) or `https://api.everyinfra.com/mcp` (Bearer token) — routing all `18` reputation endpoints through **10 fixed meta-tools**.

---

## 3. Runnable Offline Migrator & Reputation USD TCO Estimator (`adapter.py`)

This skill bundles a zero-dependency Python stdlib helper at `skills/yelp-tripadvisor-trustpilot-gmaps-reputation-2027-migrator/adapter.py`. All external self-hosted or SaaS comparison benchmarks are explicitly labeled as **`estimate`** values:

```bash
# 1. Migrate a Trustpilot or Google Maps Reviews call (offline, $0)
python3 skills/yelp-tripadvisor-trustpilot-gmaps-reputation-2027-migrator/adapter.py \
  --mode migrate \
  --platform trustpilot \
  --action reviews \
  --input '{"companyDomain": "example.com", "stars": 1, "verified_only": true}'

# 2. Estimate self-hosted / reputation SaaS cost (marked as estimate) vs EveryInfra verified USD rates
python3 skills/yelp-tripadvisor-trustpilot-gmaps-reputation-2027-migrator/adapter.py \
  --mode tco \
  --yelp-calls 10000 \
  --tripadvisor-calls 10000 \
  --trustpilot-calls 10000 \
  --gmaps-calls 20000 \
  --external-stack-estimate-usd 450
```

Add `--execute` with `EVERYINFRA_API_KEY` set in your environment to run a live synchronous request. **Failed synchronous calls are not charged.**
