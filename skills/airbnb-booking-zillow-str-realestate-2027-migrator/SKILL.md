---
name: airbnb-booking-zillow-str-realestate-2027-migrator
description: "Migrate short-term rental (STR) dynamic pricing, hospitality benchmarking, and real-estate comp pipelines off $149–$499/mo data subscriptions and brittle scrapers to 20 synchronous pay-as-you-go USD endpoints across Airbnb (5), Booking (4), Zillow (6), and Tripadvisor (5) at $0.56–$1.39/1K ($0/mo subscription, Failed synchronous calls are not charged) plus Hosted Remote MCP (/en/mcp-server.md, 184 platforms / 1,903 capabilities + 17 AI search tools)."
---

# STR Pricing & Real Estate API Migrator: Airbnb, Booking, Zillow & Tripadvisor (2027)

Consolidate nightly STR availability calendars, hotel rate shopping, ZIP-level residential comps, and guest review sentiment across **Airbnb (`5`)**, **Booking (`4`)**, **Zillow (`6`)**, and **Tripadvisor (`5`)** (`20` synchronous endpoints total) onto a single **USD pay-as-you-go** API and **Hosted Remote MCP server** (`https://everyinfra.com/en/mcp-server.md`).

- **Live Verified 4-Platform Coverage (`20` endpoints within `184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **Airbnb (`5` endpoints)**: `search`, `property_detail`, `reviews`, `host`, `calendar` (`check_in`/`check_out`/`start_date`/`end_date`) at **`$1.39 / 1K`** (`$0.001389/call`).
  - **Booking (`4` endpoints)**: `search`, `profile`, `reviews`, `prices` (`adults`/`rooms`/`check_in`/`days`/`currency`) at **`$1.39 / 1K`** (`$0.001389/call`).
  - **Zillow (`6` endpoints)**: `search`, `zip_search` (`zip`, `sold`, `for_rent`, `days_on_zillow`), `profile`, `property_detail`, `agents` at **`$1.39 / 1K`** (`$0.001389/call`); `agent_detail` at **`$0.56 / 1K`** (`$0.000556/call`).
  - **Tripadvisor (`5` endpoints)**: `search`, `profile`, `reviews`, `restaurants`, `attractions` at **`$1.39 / 1K`** (`$0.001389/call`).
- **Deterministic Billing Guarantee**: `$0/mo` subscription, non-expiring USD top-ups from `$10`, and **Failed synchronous calls are not charged.**
- **Canonical Verified References (`HTTP 200`)**:
  - Airbnb API (`5` endpoints): [`everyinfra.com/en/airbnb-api`](https://everyinfra.com/en/airbnb-api?ref=d2-skill35-str-1231)
  - Booking API (`4` endpoints): [`everyinfra.com/en/booking-api`](https://everyinfra.com/en/booking-api?ref=d2-skill35-str-1231)
  - Zillow API (`6` endpoints): [`everyinfra.com/en/zillow-api`](https://everyinfra.com/en/zillow-api?ref=d2-skill35-str-1231)
  - Tripadvisor API (`5` endpoints): [`everyinfra.com/en/tripadvisor-api`](https://everyinfra.com/en/tripadvisor-api?ref=d2-skill35-str-1231)
  - Transparent USD Pricing: [`everyinfra.com/en/pricing`](https://everyinfra.com/en/pricing?ref=d2-skill35-str-1231)
  - Agent-Readable Hosted MCP Spec: [`everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)

---

## 1. Unified Request Contract (`POST https://api.everyinfra.com/api/v1/social`)

| Platform | STR / Real-Estate Workflow | `platform` / `action` | Required Params | Verified USD Rate |
|---|---|---|---|---:|
| **Airbnb** (`5` caps) | Availability calendar, search, property, host, reviews | `airbnb` / `calendar` · `search` · `property_detail` · `reviews` · `host` | `url` or `keyword` | **`$1.39 / 1K`** (`$0.001389/call`) |
| **Booking** (`4` caps) | Nightly room rates, search, hotel profile, reviews | `booking` / `prices` · `search` · `profile` · `reviews` | `url` or `keyword` | **`$1.39 / 1K`** (`$0.001389/call`) |
| **Zillow** (`6` caps) | ZIP-code comps (`sold`/`for_rent`), search, property, agents | `zillow` / `zip_search` · `search` · `property_detail` · `agents` · `agent_detail` | `zip`, `keyword`, or `url` | **`$0.56–$1.39 / 1K`** |
| **Tripadvisor** (`5` caps) | Destination search, hotel/attraction reviews, restaurants | `tripadvisor` / `search` · `reviews` · `profile` · `restaurants` · `attractions` | `keyword` or `url` | **`$1.39 / 1K`** (`$0.001389/call`) |

---

## 2. Hosted Remote MCP for STR Revenue & Proptech Agents

AI agents running daily RevPAR pacing or ZIP-level cap-rate underwriting can read [`https://everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md) and connect directly to `https://everyinfra.com/mcp` (OAuth 2.1) or `https://api.everyinfra.com/mcp` (Bearer token) — calling all `20` STR/real-estate endpoints alongside `180` additional platforms through **10 fixed meta-tools**.

---

## 3. Runnable Offline Migrator & Monthly USD TCO Calculator (`adapter.py`)

This skill bundles a zero-dependency Python stdlib helper at `skills/airbnb-booking-zillow-str-realestate-2027-migrator/adapter.py`:

```bash
# 1. Migrate an Airbnb calendar pricing check (offline, $0)
python3 skills/airbnb-booking-zillow-str-realestate-2027-migrator/adapter.py \
  --mode migrate \
  --platform airbnb \
  --action calendar \
  --input '{"listingUrl": "https://www.airbnb.com/rooms/12345678", "check_in": "2027-02-01", "check_out": "2027-02-05"}'

# 2. Migrate a Zillow ZIP-level sold comps query (offline, $0)
python3 skills/airbnb-booking-zillow-str-realestate-2027-migrator/adapter.py \
  --mode migrate \
  --platform zillow \
  --action zip_search \
  --input '{"zipcode": "78701", "sold": true, "min_price": 400000}'

# 3. Compare $349/mo STR + real-estate SaaS stack vs EveryInfra USD pay-as-you-go
python3 skills/airbnb-booking-zillow-str-realestate-2027-migrator/adapter.py \
  --mode tco \
  --airbnb-calls 10000 \
  --booking-calls 10000 \
  --zillow-calls 15000 \
  --tripadvisor-calls 5000 \
  --saas-monthly-usd 349
```

Add `--execute` with `EVERYINFRA_API_KEY` set in your environment to run a live synchronous call. **Failed synchronous calls are not charged.**
