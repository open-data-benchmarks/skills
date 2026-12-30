---
name: amazon-walmart-ebay-etsy-ecommerce-2027-migrator
description: "Consolidate fragmented single-platform scrapers and multi-vendor subscriptions into one pay-as-you-go USD e-commerce API covering 47 synchronous endpoints across Amazon (20), Walmart (11), eBay (10), and Etsy (6) from $0.56–$1.39/1K ($0/mo subscription, Failed synchronous calls are not charged) plus Hosted Remote MCP (/en/mcp-server.md, 10 fixed meta-tools across 184 platforms / 1,903 capabilities + 17 AI search tools)."
---

# 4-in-1 E-Commerce API Migrator: Amazon, Walmart, eBay & Etsy (2027)

Replace 3–4 separate marketplace scraping subscriptions, rotating proxy pools, and brittle single-platform Actors with **one Bearer API key** and **47 synchronous e-commerce endpoints** — strictly **USD pay-as-you-go** (`$0/mo` subscription, non-expiring balance from `$10`, **Failed synchronous calls are not charged**).

- **Live Verified 4-Platform Coverage (`47` endpoints within `184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **Amazon (`20` endpoints)**: `profile` / `reviews` / `bestsellers` / `sellers` at **`$1.39 / 1K`** (`$0.001389/call`), `search` at **`$2.24 / 1K`** (`$0.002236/call`), lightweight endpoints from **`$0.56 / 1K`**.
  - **Walmart (`11` endpoints)**: `search` / `profile` / `reviews` / `product_detail` at **`$1.39 / 1K`** (`$0.001389/call`); `seller_products` & `search_suggest` at **`$0.56 / 1K`** (`$0.000556/call`).
  - **eBay (`10` endpoints)**: `product_detail` at **`$0.96 / 1K`** (`$0.000958/call`), `seller_profile` at **`$0.67 / 1K`** (`$0.000667/call`), `search` / `sold` / `store` / `reviews` at **`$1.39 / 1K`** (`$0.001389/call`).
  - **Etsy (`6` endpoints)**: `shop_listings` at **`$0.56 / 1K`** (`$0.000556/call`); `search` / `profile` / `reviews` / `shop` / `product_detail` at **`$1.39 / 1K`** (`$0.001389/call`).
- **Canonical Verified References (`HTTP 200`)**:
  - Amazon API (`20` endpoints): [`everyinfra.com/en/amazon-api`](https://everyinfra.com/en/amazon-api?ref=d2-skill33-ecom-1231)
  - Walmart API (`11` endpoints): [`everyinfra.com/en/walmart-api`](https://everyinfra.com/en/walmart-api?ref=d2-skill33-ecom-1231)
  - eBay API (`10` endpoints): [`everyinfra.com/en/ebay-api`](https://everyinfra.com/en/ebay-api?ref=d2-skill33-ecom-1231)
  - Etsy API (`6` endpoints): [`everyinfra.com/en/etsy-api`](https://everyinfra.com/en/etsy-api?ref=d2-skill33-ecom-1231)
  - Transparent USD Pricing: [`everyinfra.com/en/pricing`](https://everyinfra.com/en/pricing?ref=d2-skill33-ecom-1231)
  - Agent-Readable Hosted MCP Spec: [`everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)

---

## 1. Unified Request Contract (`POST https://api.everyinfra.com/api/v1/social`)

| Marketplace | Common Migration Task | `platform` / `action` | Required Params | Verified USD Rate |
|---|---|---|---|---:|
| **Amazon** (`20` caps) | Keyword search / product reviews / bestsellers | `amazon` / `search` · `reviews` · `profile` · `bestsellers` | `keyword` or `url` | `$1.39–$2.24 / 1K` (from `$0.56/1K`) |
| **Walmart** (`11` caps) | Search, SKU detail, reviews, seller catalog | `walmart` / `search` · `product_detail` · `reviews` · `seller_products` | `keyword`, `url`, or `seller_id` | `$0.56–$1.39 / 1K` |
| **eBay** (`10` caps) | Active & sold comps (`sold`), item detail, store | `ebay` / `search` · `sold` · `product_detail` · `seller_profile` | `keyword`, `url`, or `seller` | `$0.67–$1.39 / 1K` |
| **Etsy** (`6` caps) | Shop listings, product detail, shop reviews | `etsy` / `shop_listings` · `search` · `product_detail` · `reviews` | `shop`, `keyword`, or `url` | `$0.56–$1.39 / 1K` |

---

## 2. Hosted Remote MCP for E-Commerce Research Agents

Connect AI coding and merchandising agents directly via [`https://everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md) (`https://everyinfra.com/mcp` OAuth 2.1 or `https://api.everyinfra.com/mcp` Bearer token) to query all 4 marketplaces plus 180 additional platforms through **10 fixed meta-tools** without juggling multiple vendor SDKs.

---

## 3. Runnable Offline Migrator & Multi-Vendor USD TCO Calculator (`adapter.py`)

This skill bundles a zero-dependency Python stdlib helper at `skills/amazon-walmart-ebay-etsy-ecommerce-2027-migrator/adapter.py`:

```bash
# 1. Translate a legacy single-platform marketplace call (offline, $0)
python3 skills/amazon-walmart-ebay-etsy-ecommerce-2027-migrator/adapter.py \
  --mode migrate \
  --marketplace ebay \
  --task sold \
  --input '{"q": "mechanical keyboard", "days": 30, "min_price": 50}'

# 2. Compare multi-vendor monthly subscriptions vs EveryInfra 4-in-1 USD pay-as-you-go
python3 skills/amazon-walmart-ebay-etsy-ecommerce-2027-migrator/adapter.py \
  --mode tco \
  --amazon-calls 20000 \
  --walmart-calls 15000 \
  --ebay-calls 15000 \
  --etsy-calls 10000 \
  --vendor-subscriptions-usd 297
```

Add `--execute` with `EVERYINFRA_API_KEY` set in your environment to send a live synchronous request. **Failed synchronous calls are not charged.**
