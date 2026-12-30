---
name: instagram-post-transcript-serpapi-cse-fallback
description: "Extract timed Instagram Reel/video transcripts ($0.93/1K, async 202 for >1m videos) and fail over cleanly from SerpApi major site: operator outages or Google Custom Search JSON API 2027-01-01 shutdown ($0.69/1K search, $0.56/1K TikTok comments, $0/mo)."
---

# Instagram Reel Transcript & SerpApi / Google CSE Failover Playbook

Use this skill for two urgent production workflows:
1. **Instagram Reel & Video Transcription without Whisper/Proxy Ops**: Extract timed transcript segments and detected language via `instagram/post_transcript` (`~$0.93/1K` USD = `$0.000931/call`).
2. **Search & Social Outage Failover**: Switch away from **SerpApi `major` `site:` operator outages** or the **Google Custom Search JSON API (`2027-01-01` permanent discontinuation)** without monthly lock-in.

All rates verified against live `GET https://api.everyinfra.com/api/v1/social/catalog?compact=1` and `GET https://api.everyinfra.com/api/v1/search/tools` (`184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 71` + `17` AI search tools · `$0/mo` subscription · **Failed synchronous calls are not charged**).

## 1. Instagram Reel / Video Transcript (`instagram/post_transcript` · `$0.93/1K`)

- **Short clips (`<= 1m`)**: Call `POST https://api.everyinfra.com/api/v1/social` synchronously.
- **Longer Reels / videos (`> 1m`, up to 30m)**: Pass `"mode": "async"` to receive **`HTTP 202`** + `job_id` immediately, then poll `GET https://api.everyinfra.com/api/v1/jobs/{job_id}` until complete.
- **Exact Billing Rules**: `not_video`, `media_too_long` (>30m), and `post_unavailable` (private/deleted) are **not charged**; `no_speech` (audio processed with no spoken words) counts as one call and repeats for the same post within 1 hour are not charged again.

```bash
# Async mode (recommended for Reels/videos > 1 minute -> HTTP 202 + job_id)
curl -sS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"instagram","action":"post_transcript","mode":"async","params":{"url":"https://www.instagram.com/reel/example/"}}'

# Poll job status
curl -sS "https://api.everyinfra.com/api/v1/jobs/$JOB_ID" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY"
```

- Docs & live schema: [everyinfra.com/en/instagram-api/post_transcript](https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-ig-serpapi-1230)

## 2. SerpApi `site:` Outage & Google CSE `2027-01-01` Shutdown Failover

| Disrupted Source | Drop-In Endpoint | Verified USD Rate (`$0/mo`) | Migration Guide |
|---|---|---|---|
| **SerpApi `major` `site:` outage** / Google SERP | `POST /api/v1/search` (`tool: "web"`) | **`$0.69 / 1K`** (`$0.000694/call`) | [SerpApi Alternatives](https://everyinfra.com/en/alternatives/serpapi?ref=d2-ig-serpapi-1230) |
| **Google Custom Search JSON API (`2027-01-01` EOL, `$5/1K`, 10K/day cap)** | `POST /api/v1/search` (`17` AI search tools) | **`$0.69 / 1K`** (no 10K/day cap) | [Google CSE Alternatives](https://everyinfra.com/en/alternatives/google-custom-search?ref=d2-ig-serpapi-1230) |
| **SerpApi TikTok Comments (`$9.17–$25/1K`)** | `POST /api/v1/social` (`tiktok` / `comments`) | **`$0.56 / 1K`** | [SerpApi Alternatives](https://everyinfra.com/en/alternatives/serpapi?ref=d2-ig-serpapi-1230) |

```python
import os, requests

API_KEY = os.environ["EVERYINFRA_API_KEY"]  # No-signup prepaid key from $10: https://everyinfra.com/en/prepaid?ref=d2-ig-serpapi-1230
r = requests.post(
    "https://api.everyinfra.com/api/v1/search",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={"tool": "web", "params": {"query": "site:github.com modelcontextprotocol", "num": 10}},
    timeout=30,
)
r.raise_for_status()
print(r.json())
```

- **No-Signup Instant Key (from `$10` USD, non-expiring)**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=d2-ig-serpapi-1230)
- **Hosted HTTP MCP**: `https://api.everyinfra.com/mcp` (`Authorization: Bearer $EVERYINFRA_API_KEY`)
