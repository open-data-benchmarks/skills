---
name: global-product-recalls-upc-audit
description: Audit consumer product safety recalls across US CPSC, UK OPSS, and EU Safety Gate (RAPEX) by UPC, EAN, GTIN, Amazon ASIN, SKU, or keyword via 10 live sync endpoints ($0.56-$3.00/1K USD, Failed synchronous calls are not charged).
---

# Global Product Recalls & UPC/ASIN Safety Audit (`product_recalls`)

Use this skill for e-commerce compliance, catalog screening, and cross-jurisdiction recall checks across **US CPSC**, **UK OPSS**, and **EU Safety Gate (RAPEX)**.

## Live Sync Actions (`10` Capabilities · USD Pay-As-You-Go)

| Action | Coverage | Price (USD / 1K) | Required Params |
|---|---|---:|---|
| `us_recalls` / `us_recall_detail` | US CPSC | `$0.56` | `[]` |
| `identifier_search` | US + UK + EU (UPC/EAN/ASIN/SKU/Model) | `$1.60` | `identifier` |
| `uk_recall_detail` / `eu_recall_detail` | UK OPSS / EU Safety Gate | `$1.28` | `url` / `alert_number` |
| `search` / `uk_recalls` / `eu_recalls` | Cross-region / UK / EU | `$2.79` | `keyword` / `[]` |
| `eu_recall_stats` / `recall_totals` | Aggregate counts & stats | `$3.00` | `[]` |

```bash
curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"product_recalls","action":"identifier_search","params":{"identifier":"012345678905","limit":10}}'
```

- **Billing**: `$0/mo` subscription, USD pay-as-you-go across **182 platforms / 1,842 data capabilities**, **Failed synchronous calls are not charged**.
- **Docs**: [everyinfra.com/en/product-recalls-api](https://everyinfra.com/en/product-recalls-api?ref=d2-recall-sk-1228) · **Instant Key**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=d2-recall-sk-1228)
