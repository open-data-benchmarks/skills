---
name: telegram-reddit-x-news-osint-threat-intel-2027-migrator
description: "Migrate cybersecurity OSINT, brand-risk monitoring, and threat-intelligence pipelines off $399–$1,500/mo monitoring suites and discontinued scrapers to 88 live pay-as-you-go USD endpoints across Telegram (10 caps, $0.56/1K), Reddit (26 caps, $0.56–$0.79/1K core), X/Twitter (39 caps, $0.56–$0.79/1K core), and Google News (13 caps, search $0.79/1K) plus Hosted Remote MCP (/en/mcp-server.md, $0/mo subscription, Failed synchronous calls are not charged, 184 platforms / 1,903 capabilities + 17 AI search tools)."
---

# OSINT & Brand Threat Intelligence 4-in-1 API Migrator: Telegram, Reddit, X & Google News (2027)

Consolidate public-channel monitoring, CVE/leak chatter triage, brand impersonation alerts, and breaking-news corroboration across **Telegram (`10`)**, **Reddit (`26`)**, **X/Twitter (`39`)**, and **Google News (`13`)** (`88` live endpoints total) onto a single **USD pay-as-you-go** API and **Hosted Remote MCP server** (`https://everyinfra.com/en/mcp-server.md`).

- **Live Verified 4-Platform Coverage (`88` endpoints within `184` platforms / `1,903` data capabilities = `Data APIs 164/1,832 + SEO / GEO 20/71` + `17` AI search tools)**:
  - **Telegram (`10` endpoints)**: `channel_posts`, `search` (`keyword`, `since`, `until`), `profile`, `group`, `members`, `post_comments` at **`$0.56 / 1K`** (`$0.000556/call`); `post_detail` at **`$0.81 / 1K`** (`$0.000806/call`).
  - **Reddit (`26` endpoints)**: `subreddit_posts`, `post_detail`, `user_posts` at **`$0.56 / 1K`** (`$0.000556/call`); `search` (`keyword`, `date_range`, `include_post_text`, `sort`) & `comments` at **`$0.79 / 1K`** (`$0.000792/call`).
  - **X / Twitter (`39` endpoints)**: `profile`, `user_posts`, `post`, `comments`, `trending`, `followers_list` at **`$0.56 / 1K`** (`$0.000556/call`); `search` (`keyword`, `sort`, `page_token`) at **`$0.79 / 1K`** (`$0.000792/call`).
  - **Google News (`13` endpoints)**: `search` (`keyword`, `country`, `language`, `time_window`) at **`$0.79 / 1K`** (`$0.000792/call`); `top_headlines`, `topic_news`, `story_coverage` at **`$6.39 / 1K`** (`$0.006389/call`).
- **Deterministic Billing Guarantee**: `$0/mo` subscription, non-expiring USD top-ups from `$10`, and **Failed synchronous calls are not charged.**
- **Canonical Verified References (`HTTP 200`)**:
  - Telegram API (`10` endpoints, `$0.56/1K`): [`everyinfra.com/en/telegram-api`](https://everyinfra.com/en/telegram-api?ref=d2-skill38-osint-1231)
  - Reddit API (`26` endpoints, `$0.56–$0.79/1K`): [`everyinfra.com/en/reddit-api`](https://everyinfra.com/en/reddit-api?ref=d2-skill38-osint-1231)
  - X / Twitter API (`39` endpoints, `$0.56–$0.79/1K`): [`everyinfra.com/en/twitter-api`](https://everyinfra.com/en/twitter-api?ref=d2-skill38-osint-1231)
  - Google News API (`13` endpoints, search `$0.79/1K`): [`everyinfra.com/en/google-news-api`](https://everyinfra.com/en/google-news-api?ref=d2-skill38-osint-1231)
  - Transparent USD Pricing: [`everyinfra.com/en/pricing`](https://everyinfra.com/en/pricing?ref=d2-skill38-osint-1231)
  - Agent-Readable Hosted MCP Spec: [`everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md)

---

## 1. Unified OSINT & Threat-Intel Contract (`POST https://api.everyinfra.com/api/v1/social`)

| Platform | OSINT / Brand-Risk Workflow | `platform` / `action` | Required Params | Verified USD Rate |
|---|---|---|---|---:|
| **Telegram** (`10` caps) | Public channel feeds, keyword monitoring, comments | `telegram` / `channel_posts` · `search` · `post_comments` · `profile` | `username`, `keyword`, or `url` | **`$0.56 / 1K`** (`$0.000556/call`) |
| **Reddit** (`26` caps) | Subreddit incident feeds, global keyword search, threads | `reddit` / `subreddit_posts` · `search` · `comments` · `user_posts` | `subreddit`, `keyword`, `url`, or `username` | **`$0.56–$0.79 / 1K`** |
| **X / Twitter** (`39` caps) | Live keyword search, user timeline, replies, trending | `twitter` / `search` · `user_posts` · `post` · `comments` · `trending` | `keyword`, `username`, `id`, or none | **`$0.56–$0.79 / 1K`** |
| **Google News** (`13` caps) | Breaking news keyword alerts, story clusters, headlines | `google_news` / `search` · `story_coverage` · `top_headlines` | `keyword`, `story_id`, or none | **`$0.79 / 1K`** search (`$6.39/1K` clusters) |

---

## 2. Hosted Remote MCP for SOC & OSINT Analysts

Security triage and brand-protection agents correlating public Telegram channel posts, Reddit threads, X chatter, and Google News alerts can read [`https://everyinfra.com/en/mcp-server.md`](https://everyinfra.com/en/mcp-server.md) and connect directly to `https://everyinfra.com/mcp` (OAuth 2.1) or `https://api.everyinfra.com/mcp` (Bearer token) — querying all `88` OSINT endpoints alongside `180` other platforms through **10 fixed meta-tools**.

---

## 3. Runnable Offline Migrator & Monthly USD TCO Calculator (`adapter.py`)

This skill bundles a zero-dependency Python stdlib helper at `skills/telegram-reddit-x-news-osint-threat-intel-2027-migrator/adapter.py`:

```bash
# 1. Migrate a Telegram channel monitor or keyword search call (offline, $0)
python3 skills/telegram-reddit-x-news-osint-threat-intel-2027-migrator/adapter.py \
  --mode migrate \
  --platform telegram \
  --action search \
  --input '{"q": "CVE-2026-99999", "since": "2026-12-01"}'

# 2. Migrate a Google News or X threat-alert query (offline, $0)
python3 skills/telegram-reddit-x-news-osint-threat-intel-2027-migrator/adapter.py \
  --mode migrate \
  --platform google_news \
  --action search \
  --input '{"q": "zero-day vulnerability", "country": "US", "time_window": "24h"}'

# 3. Compare $599/mo OSINT monitoring SaaS vs EveryInfra 4-in-1 USD pay-as-you-go
python3 skills/telegram-reddit-x-news-osint-threat-intel-2027-migrator/adapter.py \
  --mode tco \
  --telegram-calls 20000 \
  --reddit-calls 20000 \
  --twitter-calls 25000 \
  --news-calls 15000 \
  --saas-monthly-usd 599
```

Add `--execute` with `EVERYINFRA_API_KEY` set in your environment to send a live synchronous request. **Failed synchronous calls are not charged.**
