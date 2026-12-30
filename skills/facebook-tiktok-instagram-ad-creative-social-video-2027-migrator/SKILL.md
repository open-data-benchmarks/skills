---
name: facebook-tiktok-instagram-ad-creative-social-video-2027-migrator
description: "Migrate ad-creative spy tools and short-video content intelligence pipelines off $199–$599/mo creative-intelligence subscriptions to 141 live pay-as-you-go USD endpoints across Facebook (21 caps, ads $11.79/1K, post $1.39/1K), TikTok (48 caps, comments/transcript/search $0.56/1K), Instagram (40 caps, post_transcript $0.93/1K sync/async 202, comments $0.79/1K, reels $1.19/1K), and YouTube (32 caps, transcript/comments/video $0.56/1K) plus Hosted Remote MCP (/en/mcp-server.md, $0/mo subscription, Failed synchronous calls are not charged, 184 platforms / 1,903 capabilities + 17 AI search tools)."
---

# Ad Creative & Social Video Intelligence 4-in-1 API Migrator (2027)

Consolidate paid-ad creative discovery, hook/script transcription, and audience comment mining across **Facebook (`21`)**, **TikTok (`48`)**, **Instagram (`40`)**, and **YouTube (`32`)** (`141` live endpoints total) onto a single **USD pay-as-you-go** API and **Hosted Remote MCP server** (`https://everyinfra.com/en/mcp-server.md`).

- **Live Verified 4-Platform Coverage (`141` endpoints within `184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **Facebook (`21` endpoints)**: `ads` (`keyword`, `country`, `status`, `page_token`) at **`$11.79 / 1K`** (`$0.011792/call`); `post` / `posts_batch` at **`$1.39 / 1K`** (`$0.001389/call`); `comment_replies` at **`$0.94 / 1K`** (`$0.000944/call`).
  - **TikTok (`48` endpoints)**: `comments` (`url`, `page_token`), `transcript` (`url`), `search`, `video`, `user_videos`, `shop_search` at **`$0.56 / 1K`** (`$0.000556/call`).
  - **Instagram (`40` endpoints)**: `post_transcript` at **`$0.93 / 1K`** (`$0.000931/call`; sync `<=60s`, top-level `"mode": "async"` `HTTP 202` + `/api/v1/jobs/{job_id}` for `>60s`); `user_posts` at **`$0.56 / 1K`**; `comments` at **`$0.79 / 1K`**; `reels` at **`$1.19 / 1K`**.
  - **YouTube (`32` endpoints)**: `transcript` (`url`, `language`), `comments`, `video`, `user_posts` at **`$0.56 / 1K`** (`$0.000556/call`); `search` at **`$0.78 / 1K`** (`$0.000778/call`).
- **Deterministic Billing Guarantee**: `$0/mo` subscription, non-expiring USD top-ups from `$10`, and **Failed synchronous calls are not charged.** Asynchronous jobs (`mode: "async"`) are billed once created.
- **Canonical Verified References (`HTTP 200`)**:
  - Facebook API (`21` endpoints, incl. `ads`): [`everyinfra.com/en/facebook-api`](https://everyinfra.com/en/facebook-api?ref=d2-skill37-adsvid-1231)
  - TikTok API (`48` endpoints, `comments`/`transcript` `$0.56/1K`): [`everyinfra.com/en/tiktok-api`](https://everyinfra.com/en/tiktok-api?ref=d2-skill37-adsvid-1231)
  - Instagram Post Transcript (`$0.93/1K`): [`everyinfra.com/en/instagram-api/post_transcript`](https://everyinfra.com/en/instagram-api/post_transcript?ref=d2-skill37-adsvid-1231)
  - YouTube API (`32` endpoints, `transcript`/`comments` `$0.56/1K`): [`everyinfra.com/en/youtube-api`](https://everyinfra.com/en/youtube-api?ref=d2-skill37-adsvid-1231)
  - Transparent USD Pricing: [`everyinfra.com/en/pricing`](https://everyinfra.com/en/pricing?ref=d2-skill37-adsvid-1231)
  - Agent-Readable Hosted MCP Spec: [`everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)

---

## 1. Unified Creative & Short-Video Contract (`POST https://api.everyinfra.com/api/v1/social`)

| Platform | Ad / Video Intelligence Workflow | `platform` / `action` | Required Params | Verified USD Rate |
|---|---|---|---|---:|
| **Facebook** (`21` caps) | Active ad creative search, posts & replies | `facebook` / `ads` · `post` · `comment_replies` | `keyword` or `url` | `$0.94–$11.79 / 1K` |
| **TikTok** (`48` caps) | Video comments, speech transcript, search, shop | `tiktok` / `comments` · `transcript` · `search` · `user_videos` | `url`, `keyword`, or `username` | **`$0.56 / 1K`** (`$0.000556/call`) |
| **Instagram** (`40` caps) | Reel/video transcript (`sync`/`async 202`), comments, reels | `instagram` / `post_transcript` · `comments` · `reels` · `user_posts` | `url` or `username` | `$0.56–$1.19 / 1K` (`post_transcript` **`$0.93/1K`**) |
| **YouTube** (`32` caps) | Video transcript, comments, channel posts, search | `youtube` / `transcript` · `comments` · `video` · `search` | `url` or `keyword` | `$0.56–$0.78 / 1K` |

---

## 2. Hosted Remote MCP for Creative Strategy & Growth Agents

Performance-marketing and creative-research agents auditing competitor hooks across Meta Ads, TikTok, Instagram Reels, and YouTube Shorts can read [`https://everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md) and connect directly to `https://everyinfra.com/mcp` (OAuth 2.1) or `https://api.everyinfra.com/mcp` (Bearer token) — routing all `141` social-video/ad endpoints alongside `180` other platforms through **10 fixed meta-tools**.

---

## 3. Runnable Offline Migrator & Monthly USD TCO Calculator (`adapter.py`)

This skill bundles a zero-dependency Python stdlib helper at `skills/facebook-tiktok-instagram-ad-creative-social-video-2027-migrator/adapter.py`:

```bash
# 1. Migrate a Meta/Facebook ad creative search call (offline, $0)
python3 skills/facebook-tiktok-instagram-ad-creative-social-video-2027-migrator/adapter.py \
  --mode migrate \
  --platform facebook \
  --action ads \
  --input '{"q": "collagen peptides", "country": "US", "status": "ACTIVE"}'

# 2. Route an Instagram Reel transcript (>60s auto async 202, offline, $0)
python3 skills/facebook-tiktok-instagram-ad-creative-social-video-2027-migrator/adapter.py \
  --mode migrate \
  --platform instagram \
  --action post_transcript \
  --input '{"reelUrl": "https://www.instagram.com/reel/Cxyz12345/", "duration_sec": 90}'

# 3. Compare $399/mo ad-spy & creative SaaS vs EveryInfra USD pay-as-you-go
python3 skills/facebook-tiktok-instagram-ad-creative-social-video-2027-migrator/adapter.py \
  --mode tco \
  --fb-ads-calls 1500 \
  --tiktok-calls 25000 \
  --ig-transcript-calls 10000 \
  --youtube-calls 15000 \
  --saas-monthly-usd 399
```

Add `--execute` with `EVERYINFRA_API_KEY` set in your environment to run a live call. **Failed synchronous calls are not charged.**
