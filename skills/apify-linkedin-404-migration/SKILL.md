---
name: apify-linkedin-404-migration
description: "Migrate pipelines affected by HTTP 404 or discontinued Apify LinkedIn Actors to 16 live pay-as-you-go LinkedIn data capabilities ($0.56–$12.00/1K USD, $0/mo subscription, Failed synchronous calls are not charged)."
---

# Apify LinkedIn 404 Migration Guide (`16` Live LinkedIn Endpoints)

Use this skill when an existing LinkedIn Actor or scraping workflow returns **`HTTP 404`**, Actor-not-found, or retired endpoint errors and needs a deterministic structured JSON replacement without monthly platform subscriptions or proxy pools.

## Verified Live LinkedIn Endpoint Mapping (`POST https://api.everyinfra.com/api/v1/social`)

All rates verified against live `GET https://api.everyinfra.com/api/v1/social/catalog?platform=linkedin` (`184` platforms / `1,903` capabilities = `Data APIs 164/1,832 + SEO / GEO 71` + `17` AI search tools · `$0/mo` subscription · **Failed synchronous calls are not charged**):

| Common LinkedIn Scraping Task | `platform: "linkedin"` `action` | Verified Rate (USD / 1K) |
|---|---|---|
| Person profile lookup | `person_profile` | **`$0.78`** (`$0.00078/call`) |
| Profile search | `profile_search` | **`$0.56`** (`$0.00056/call`) |
| Company profile metadata | `company_profile` | **`$0.56`** (`$0.00056/call`) |
| Company employees list | `employees` | **`$0.79`** (`$0.00079/call`) |
| Jobs search & listings | `jobs` | **`$0.56`** (`$0.00056/call`) |
| Job detail | `job_detail` | **`$1.19`** (`$0.00119/call`) |
| Company posts / person posts | `company_posts` (`$2.32`) / `person_posts` (`$4.00`) | **`$2.32`–`$4.00`** |
| Post detail / comments / followers | `post_detail` (`$0.79`) / `comments` (`$0.56`) / `followers` (`$0.56`) | **`$0.56`–`$0.79`** |
| LinkedIn Ads library & ad detail | `ads` (`$0.94`) / `ad_detail` (`$0.96`) | **`$0.94`–`$0.96`** |
| Company search / general search | `company_search` (`$4.00`) / `search` (`$12.00`) | **`$4.00`–`$12.00`** |

## Drop-In Python & cURL Replacement

```python
import os, requests

API_KEY = os.environ["EVERYINFRA_API_KEY"]  # No-signup prepaid key from $10: https://everyinfra.com/en/prepaid?ref=d2-apify-li404-b1
resp = requests.post(
    "https://api.everyinfra.com/api/v1/social",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={"platform": "linkedin", "action": "company_profile", "params": {"url": "https://www.linkedin.com/company/openai"}},
    timeout=30,
)
resp.raise_for_status()
print(resp.json())
```

```bash
curl -sS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"linkedin","action":"jobs","params":{"keywords":"machine learning","location":"United States"}}'
```

## Offline TCO & Code Conversion

Run the zero-dependency offline converter before switching production jobs:

```bash
uvx apify-to-everyinfra-migrator convert --actor "linkedin-profile-scraper"
```

- **LinkedIn API Docs & Live Pricing**: [everyinfra.com/en/linkedin-api](https://everyinfra.com/en/linkedin-api?ref=d2-apify-li404-b1)
- **No-Signup Instant Key (from `$10` USD, non-expiring)**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=d2-apify-li404-b1)
- **Hosted HTTP MCP**: `https://api.everyinfra.com/mcp` (`Authorization: Bearer $EVERYINFRA_API_KEY`)
