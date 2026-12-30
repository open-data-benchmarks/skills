---
name: xiaohongshu-douyin-bilibili-weibo-zhihu-china-social-2027-migrator
description: "Migrate cross-border China social intelligence pipelines off fragile cookie pools, xsec_token breakage, and $299–$1,200/mo multi-vendor subscriptions to 232 live pay-as-you-go USD endpoints across Xiaohongshu/RedNote (23 caps, $5.56/1K std sync), Douyin (64 caps, from $0.56/1K), Bilibili (47 caps, from $0.56/1K), Weibo (65 caps, from $0.56/1K), and Zhihu (33 caps, from $0.56/1K) with 5 native text/markdown .md docs + Hosted Remote MCP (/en/mcp-server.md, $0/mo subscription, Failed synchronous calls are not charged, 184 platforms / 1,903 capabilities + 17 AI search tools)."
---

# China Social 5-in-1 Cross-Border Intelligence API Migrator (2027)

Consolidate brand sentiment, creator seeding, trend discovery, and Q&A research across **Xiaohongshu / RedNote (`23`)**, **Douyin (`64`)**, **Bilibili (`47`)**, **Weibo (`65`)**, and **Zhihu (`33`)** (`232` live endpoints total) onto one **USD pay-as-you-go** API and **Hosted Remote MCP server** (`https://everyinfra.com/en/mcp-server.md`) — with zero cookie rotation, zero `xsec_token` maintenance, and **5 native `text/markdown` `.md` specifications** for direct agent consumption.

- **Live Verified 5-Platform Coverage (`232` endpoints within `184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **Xiaohongshu / RedNote (`23` endpoints)**: `search`, `note`, `profile`, `user_posts`, `video` at **`$5.56 / 1K`** (`$0.005556/call`; `98.8%` comments success rate) · Native `.md`: [`/en/xiaohongshu-api.md`](https://everyinfra.com/en/xiaohongshu-api.md)
  - **Douyin (`64` endpoints)**: `profile`, `user_posts`, `video` at **`$0.56 / 1K`** (`$0.000556/call`); `search` at **`$8.33 / 1K`** (`$0.008333/call`) · Native `.md`: [`/en/douyin-api.md`](https://everyinfra.com/en/douyin-api.md)
  - **Bilibili (`47` endpoints)**: `search`, `profile`, `user_posts`, `video`, `comments` at **`$0.56 / 1K`** (`$0.000556/call`) · Native `.md`: [`/en/bilibili-api.md`](https://everyinfra.com/en/bilibili-api.md)
  - **Weibo (`65` endpoints)**: `profile`, `comments`, `trending` at **`$0.56 / 1K`** (`$0.000556/call`); `search` & `post_detail` at **`$0.81 / 1K`** (`$0.000806/call`) · Native `.md`: [`/en/weibo-api.md`](https://everyinfra.com/en/weibo-api.md)
  - **Zhihu (`33` endpoints)**: `content_detail`, `content_comments`, `comment_replies`, `profile` at **`$0.56 / 1K`** (`$0.000556/call`); `search` at **`$0.79 / 1K`** (`$0.000792/call`) · Native `.md`: [`/en/zhihu-api.md`](https://everyinfra.com/en/zhihu-api.md)
- **Deterministic Billing Guarantee**: `$0/mo` subscription, non-expiring USD top-ups from `$10`, and **Failed synchronous calls are not charged.**
- **Canonical Verified References (`HTTP 200`)**:
  - [`everyinfra.com/en/xiaohongshu-api`](https://everyinfra.com/en/xiaohongshu-api?ref=d2-skill39-cnsoc-1231) · [`/en/xiaohongshu-api.md`](https://everyinfra.com/en/xiaohongshu-api.md)
  - [`everyinfra.com/en/douyin-api`](https://everyinfra.com/en/douyin-api?ref=d2-skill39-cnsoc-1231) · [`/en/douyin-api.md`](https://everyinfra.com/en/douyin-api.md)
  - [`everyinfra.com/en/bilibili-api`](https://everyinfra.com/en/bilibili-api?ref=d2-skill39-cnsoc-1231) · [`/en/bilibili-api.md`](https://everyinfra.com/en/bilibili-api.md)
  - [`everyinfra.com/en/weibo-api`](https://everyinfra.com/en/weibo-api?ref=d2-skill39-cnsoc-1231) · [`/en/weibo-api.md`](https://everyinfra.com/en/weibo-api.md)
  - [`everyinfra.com/en/zhihu-api`](https://everyinfra.com/en/zhihu-api?ref=d2-skill39-cnsoc-1231) · [`/en/zhihu-api.md`](https://everyinfra.com/en/zhihu-api.md)
  - [`everyinfra.com/en/pricing`](https://everyinfra.com/en/pricing?ref=d2-skill39-cnsoc-1231) · [`everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)

---

## 1. Unified 5-Platform Request Contract (`POST https://api.everyinfra.com/api/v1/social`)

| Platform | Cross-Border Research Workflow | `platform` / `action` | Required Params | Verified USD Rate |
|---|---|---|---|---:|
| **Xiaohongshu** (`23` caps) | Note search, note detail, creator posts & profile | `xiaohongshu` / `search` · `note` · `user_posts` · `profile` | `keyword`, `url`, or `user_id` | **`$5.56 / 1K`** (`$0.005556/call`) |
| **Douyin** (`64` caps) | Creator posts, video detail, profile, keyword search | `douyin` / `video` · `user_posts` · `profile` · `search` | `url`, `user_id`, or `keyword` | **`$0.56 / 1K`** (`search` `$8.33/1K`) |
| **Bilibili** (`47` caps) | Video search, detail, comments, UP creator posts | `bilibili` / `search` · `video` · `comments` · `user_posts` | `keyword`, `url`, or `user_id` | **`$0.56 / 1K`** (`$0.000556/call`) |
| **Weibo** (`65` caps) | Hot-search trending, keyword search, post detail, comments | `weibo` / `trending` · `search` · `post_detail` · `comments` | `keyword`, `url`, or none | **`$0.56–$0.81 / 1K`** |
| **Zhihu** (`33` caps) | Q&A keyword search, answer detail, comments & replies | `zhihu` / `search` · `content_detail` · `content_comments` | `keyword` or `url` | **`$0.56–$0.79 / 1K`** |

---

## 2. Hosted Remote MCP & Native `.md` Docs for Cross-Border Agents

AI agents monitoring APAC/China consumer trends can fetch any of the 5 native `text/markdown` platform docs (`.md` URLs above) plus [`https://everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md) and connect directly to `https://everyinfra.com/mcp` (OAuth 2.1) or `https://api.everyinfra.com/mcp` (Bearer token) — routing all `232` China social endpoints through **10 fixed meta-tools**.

---

## 3. Runnable Offline Migrator & Monthly USD TCO Calculator (`adapter.py`)

This skill bundles a zero-dependency Python stdlib helper at `skills/xiaohongshu-douyin-bilibili-weibo-zhihu-china-social-2027-migrator/adapter.py`:

```bash
# 1. Migrate a Xiaohongshu note search call (offline, $0)
python3 skills/xiaohongshu-douyin-bilibili-weibo-zhihu-china-social-2027-migrator/adapter.py \
  --mode migrate \
  --platform xiaohongshu \
  --action search \
  --input '{"q": "matcha skincare", "sort": "general"}'

# 2. Migrate a Weibo trending or Zhihu Q&A search call (offline, $0)
python3 skills/xiaohongshu-douyin-bilibili-weibo-zhihu-china-social-2027-migrator/adapter.py \
  --mode migrate \
  --platform zhihu \
  --action search \
  --input '{"q": "EV battery range", "sort": "upvoted"}'

# 3. Compare $499/mo cross-border social listening SaaS vs EveryInfra 5-in-1 USD pay-as-you-go
python3 skills/xiaohongshu-douyin-bilibili-weibo-zhihu-china-social-2027-migrator/adapter.py \
  --mode tco \
  --xhs-calls 5000 \
  --douyin-calls 15000 \
  --bilibili-calls 15000 \
  --weibo-calls 15000 \
  --zhihu-calls 10000 \
  --saas-monthly-usd 499
```

Add `--execute` with `EVERYINFRA_API_KEY` set in your environment to send a live synchronous request. **Failed synchronous calls are not charged.**
