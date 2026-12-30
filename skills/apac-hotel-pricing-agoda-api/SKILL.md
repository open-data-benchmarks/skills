---
name: apac-hotel-pricing-agoda-api
description: Query APAC hotel nightly pre-tax and post-tax rates, city IDs, and verified guest reviews via 3 live Agoda sync endpoints at $0.56/1K USD ($0/mo subscription, Failed synchronous calls are not charged).
---

# APAC Hotel Pricing & Reviews Audit (`agoda`)

Use this skill for travel price transparency, tax-spread benchmarking, and hotel guest review extraction across Asia-Pacific destinations.

## Live Sync Actions (`3` Capabilities · Unified `$0.56 / 1K` USD)

- `city_search` (`keyword`) — Turn a city, airport, or station name into Agoda `city_id` (`$0.56/1K`).
- `search` (`city`, optional `check_in`, `check_out`, `adults`, `rooms`) — Pre-tax and post-tax nightly hotel rates (`$0.56/1K`).
- `reviews` (`hotel_id`, optional `sort`, `page_token`) — Verified 10-point guest ratings, text, stay dates, and photos (`$0.56/1K`).

```bash
curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"agoda","action":"search","params":{"city":"Tokyo","check_in":"2027-02-01","check_out":"2027-02-04","adults":2}}'
```

- **Billing**: `$0/mo` subscription, USD pay-as-you-go across **184 platforms / 1,903 data capabilities**, **Failed synchronous calls are not charged**.
- **Docs**: [everyinfra.com/en/agoda-api](https://everyinfra.com/en/agoda-api?ref=d2-agoda-sk-1228) · **Instant Key**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=d2-agoda-sk-1228)
