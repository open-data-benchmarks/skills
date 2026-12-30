---
name: reddit-pullpush-arctic-shift-migration
description: "Migrate Reddit OSINT and dataset pipelines disrupted by PullPush or Arctic Shift archival gaps to 25 live pay-as-you-go Reddit capabilities ($0.56–$0.79/1K USD, $0/mo subscription, Failed synchronous calls are not charged)."
---

# Reddit PullPush / Arctic Shift Migration Guide (`25` Live Reddit Capabilities)

Use this skill when a Reddit research, social listening, or OSINT pipeline is disrupted by **PullPush** downtime, **Arctic Shift** archival lag, or official Reddit API OAuth rate limits and needs live structured JSON via a single Bearer key or Hosted MCP.

## Verified Live Reddit Endpoint Mapping (`POST https://api.everyinfra.com/api/v1/social`)

All rates verified against live `GET https://api.everyinfra.com/api/v1/social/catalog?platform=reddit` (`183` platforms / `1,873` capabilities = `Data APIs 163/1,804 + SEO / GEO 69` + `17` AI search tools · `$0/mo` subscription · **Failed synchronous calls are not charged**):

| Common PullPush / Arctic Shift Task | `platform: "reddit"` `action` | Verified Rate (USD / 1K) |
|---|---|---|
| Subreddit posts feed | `subreddit_posts` | **`$0.56`** (`$0.00056/call`) |
| Single post detail | `post_detail` | **`$0.56`** (`$0.00056/call`) |
| User submitted posts | `user_posts` | **`$0.56`** (`$0.00056/call`) |
| Trending posts | `trending_posts` | **`$0.56`** (`$0.00056/call`) |
| Keyword search across Reddit | `search` | **`$0.79`** (`$0.00079/call`) |
| Post comments tree | `comments` | **`$0.79`** (`$0.00079/call`) |
| Popular / news / games / highlights | `popular_posts` / `news_posts` / `games_posts` / `subreddit_highlights` | **`$0.79`** (`$0.00079/call`) |
| Search suggestions & user subreddits | `search_suggest` / `trending_searches` / `user_subreddits` | **`$0.79`** (`$0.00079/call`) |

## Drop-In Python & cURL Replacement

```python
import os, requests

API_KEY = os.environ["EVERYINFRA_API_KEY"]  # No-signup prepaid key from $10: https://everyinfra.com/en/prepaid?ref=d2-pullpush-mig-b1
resp = requests.post(
    "https://api.everyinfra.com/api/v1/social",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={"platform": "reddit", "action": "subreddit_posts", "params": {"subreddit": "LocalLLaMA", "sort": "hot"}},
    timeout=30,
)
resp.raise_for_status()
print(resp.json())
```

```bash
curl -sS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"reddit","action":"search","params":{"query":"pullpush alternative","sort":"new"}}'
```

- **Reddit API Docs & Live Pricing**: [everyinfra.com/en/reddit-api](https://everyinfra.com/en/reddit-api?ref=d2-pullpush-mig-b1)
- **No-Signup Instant Key (from `$10` USD, non-expiring)**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=d2-pullpush-mig-b1)
- **Hosted HTTP MCP**: `https://api.everyinfra.com/mcp` (`Authorization: Bearer $EVERYINFRA_API_KEY`)
