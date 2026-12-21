---
name: twitterapi-io-410-migration
description: Migrate off discontinued Apify kaitoeasyapi Actors (52.9K users) and api.twitterapi.io (HTTP 410 service_discontinued) to 31 live pay-as-you-go X/Twitter JSON endpoints ($0.56-$0.79/1K, $0/mo subscription, non-expiring balance).
---

# `kaitoeasyapi` & `twitterapi.io` (`HTTP 410 Gone`) Migration Skill

Use this skill ONLY when an agent or developer needs to replace discontinued `api.twitterapi.io` (`HTTP 410 service_discontinued`) or Apify `kaitoeasyapi/*` Twitter Actor calls with live pay-as-you-go X/Twitter REST/MCP endpoints; do NOT use for posting tweets or managing authenticated Twitter user sessions.

## Endpoint & Parameter Mapping (`POST https://api.everyinfra.com/api/v1/social`)

| Discontinued `twitterapi.io` / `kaitoeasyapi` | Live `platform: "twitter"` Action | Required Params | Unit Price (USD) |
|---|---|---|---:|
| `/twitter/tweet/advanced_search?query=...` / `searchTerms` | `search` | `keyword` (note: NOT `query`!) | `$0.79 / 1K` |
| `/twitter/user/info?userName=...` | `profile` | `username` | `$0.56 / 1K` |
| `/twitter/user/last_tweets?userName=...` | `user_posts` | `username` | `$0.56 / 1K` |
| `/twitter/tweets?tweet_ids=...` | `post` | `id` | `$0.56 / 1K` |
| `/twitter/tweet/replies?tweetId=...` | `comments` | `id` | `$0.56 / 1K` |
| `/twitter/user/followers?userName=...` | `followers_list` | `username` | `$0.56 / 1K` |
| `/twitter/user/followings?userName=...` | `following_list` | `username` | `$0.56 / 1K` |
| Trends / Discovery | `trending` | *(none)* | `$0.56 / 1K` |

31 live Twitter/X endpoints in total (`$0/mo` subscription, non-expiring balance, per-key USD spend caps, same key works with Remote MCP `https://api.everyinfra.com/mcp`) — [Get API Key](https://everyinfra.com/app?ref=d2-twapi-eol-a) · [Docs](https://everyinfra.com/en/docs?ref=d2-twapi-eol-a).

## Drop-In Replacement (cURL & Python)

```bash
curl -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"twitter","action":"search","params":{"keyword":"AI agents"}}'
```

## Common Migration Trap
- Passing `"query"` instead of `"keyword"` on `twitter.search` returns `HTTP 422 missing_param` (validation errors charge `$0`). Always map `query` / `searchTerms[0]` → `keyword`, and strip leading `@` from `username`.
