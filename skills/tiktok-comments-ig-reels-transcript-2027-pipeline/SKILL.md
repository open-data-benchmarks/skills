---
name: tiktok-comments-ig-reels-transcript-2027-pipeline
description: "Build a unified USD pay-as-you-go short-video intelligence pipeline combining paginated TikTok comments (tiktok/comments $0.56/1K with page_token) and Instagram Reels/video speech transcripts (instagram/post_transcript $0.93/1K: sync for <=1m clips, mode='async' HTTP 202 + /api/v1/jobs/{job_id} polling for >1m videos, $0/mo subscription, Failed synchronous calls are not charged)."
---

# TikTok Comments (`$0.56/1K`) + Instagram Reels Transcript (`$0.93/1K`) Pipeline (2027)

Run a single pay-as-you-go USD pipeline for short-video audience sentiment and spoken-content indexing across **TikTok comments** and **Instagram Reels / video transcripts** — with **`$0/mo` subscription**, non-expiring USD balance from `$10`, and zero proxy or headless-browser maintenance.

- **Exact Live Catalog Pricing (`184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **`tiktok/comments`**: **`$0.56 / 1K`** (`$0.000556/call`), required `url`, optional `page_token` for multi-page comment pagination.
  - **`instagram/post_transcript`**: **`$0.93 / 1K`** (`$0.000931/call`), required `url`, optional `extract` / `preset`.
- **Exact Sync vs Async Billing & Error Rules**:
  - **Failed synchronous calls are not charged.**
  - For `instagram/post_transcript`, use synchronous `POST /api/v1/social` for short Reels (`<= 1` minute). For videos longer than `1` minute, pass top-level `"mode": "async"` to receive **`HTTP 202`** with a `job_id`, then poll `GET https://api.everyinfra.com/api/v1/jobs/{job_id}` until `completed`. Asynchronous jobs are billed once created.
  - Synchronous uncharged failure states on `instagram/post_transcript` include `not_video`, `media_too_long`, and `post_unavailable`; `no_speech` results carry 1-hour deduplication.
- **Canonical Verified References (`HTTP 200`)**:
  - TikTok API (`$0.56/1K` comments): [`everyinfra.com/en/tiktok-api`](https://everyinfra.com/en/tiktok-api?ref=d2-skill31-ttig-1231)
  - Instagram Post Transcript (`$0.93/1K`): [`everyinfra.com/en/instagram-api/post_transcript`](https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-skill31-ttig-1231)
  - Apify Pay-As-You-Go Comparison: [`everyinfra.com/en/alternatives/apify`](https://everyinfra.com/en/alternatives/apify?ref=d2-skill31-ttig-1231)
  - SerpApi Pricing Comparison: [`everyinfra.com/en/alternatives/serpapi`](https://everyinfra.com/en/alternatives/serpapi?ref=d2-skill31-ttig-1231)

---

## 1. Paginated TikTok Comments (`tiktok/comments` · `$0.56/1K`)

Request page 1 with the TikTok video `url`, then pass the returned cursor as `params.page_token` until no next cursor remains:

```json
POST https://api.everyinfra.com/api/v1/social
Authorization: Bearer ${EVERYINFRA_API_KEY}
Content-Type: application/json

{
  "platform": "tiktok",
  "action": "comments",
  "params": {
    "url": "https://www.tiktok.com/@creator/video/7400000000000000001",
    "page_token": "cursor_from_previous_page"
  }
}
```

## 2. Instagram Reels & Video Transcripts (`instagram/post_transcript` · `$0.93/1K`)

### Short Reels (`<= 60s` · Synchronous)

```json
POST https://api.everyinfra.com/api/v1/social
Authorization: Bearer ${EVERYINFRA_API_KEY}
Content-Type: application/json

{
  "platform": "instagram",
  "action": "post_transcript",
  "params": {
    "url": "https://www.instagram.com/reel/Cxyz12345/"
  }
}
```

### Long Videos (`> 60s` · Asynchronous `HTTP 202` + Job Polling)

```json
POST https://api.everyinfra.com/api/v1/social
Authorization: Bearer ${EVERYINFRA_API_KEY}
Content-Type: application/json

{
  "platform": "instagram",
  "action": "post_transcript",
  "mode": "async",
  "params": {
    "url": "https://www.instagram.com/reel/Clong98765/"
  }
}
```

Then poll:

```bash
curl -sS "https://api.everyinfra.com/api/v1/jobs/${JOB_ID}" \
  -H "Authorization: Bearer ${EVERYINFRA_API_KEY}"
```

---

## 3. Runnable Offline & Live Pipeline Helper (`adapter.py`)

This skill bundles a zero-dependency Python stdlib pipeline at `skills/tiktok-comments-ig-reels-transcript-2027-pipeline/adapter.py`:

```bash
# 1. Build a paginated TikTok comments request spec (offline, $0)
python3 skills/tiktok-comments-ig-reels-transcript-2027-pipeline/adapter.py \
  --mode tiktok-comments \
  --url "https://www.tiktok.com/@creator/video/7400000000000000001" \
  --page-token "cursor_page_2"

# 2. Auto-route an Instagram Reel transcript (sync <=60s vs async >60s, offline, $0)
python3 skills/tiktok-comments-ig-reels-transcript-2027-pipeline/adapter.py \
  --mode ig-transcript \
  --url "https://www.instagram.com/reel/Clong98765/" \
  --duration-sec 95

# 3. Estimate combined monthly USD budget (e.g., 20K TikTok comment pages + 5K IG transcripts)
python3 skills/tiktok-comments-ig-reels-transcript-2027-pipeline/adapter.py \
  --mode budget \
  --tiktok-pages 20000 \
  --ig-transcripts 5000
```

Add `--execute` with `EVERYINFRA_API_KEY` set in the environment to run live paginated TikTok comment fetching or live sync/async Instagram transcript extraction with automatic `/api/v1/jobs/{job_id}` polling.
