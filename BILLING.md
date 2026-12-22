# Transparent Pay-As-You-Go USD Billing — 139 platforms / 1,151 capabilities

> **EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD (from $0.56/1K, $0/mo subscription, per-key caps & transparent pay-as-you-go, balance never expires).**

## Representative Live Sync Endpoint Rates (USD)
| Platform / Workflow | Live Rate (USD) | Zero-Signup Sandbox Eligible? |
|---|---|---|
| YouTube / TikTok / Douyin / Instagram transcripts & captions | **`$0.56 / 1K`** (`+ $2.50 / 1,000 min` long-video no-caption ASR) | Yes (`<= $0.006/call`: 30 calls or `5 US cents`) |
| Bilibili subtitles (`bilibili.subtitles`) | **`$0.79 / 1K`** (`+ $2.50 / 1,000 min` long-video ASR) | Yes |
| Web Scraping / Markdown (`web.scrape`, Firecrawl replacement) | **`$0.69 / 1K`** | Yes |
| Xiaohongshu / RedNote (20 standard sync endpoints: `search`, `comments`, `note`, `profile`, etc.) | **`$5.56 / 1K`** (`$0.00556/call`) | Yes |
| Xiaohongshu Pugongying (`pgy_content_square`) | **`$16.00 / 1K`** (`$0.016/call`) | Funded pay-as-you-go key (`> $0.006/call` sandbox cap) |
| Pinduoduo / 拼多多 (`search`/`product_detail` `$5.56/1K`; 5 list endpoints `$3.00/1K`; `shop_info`/`subsidy_check` `$6.00/1K`; `reviews` `$16.67/1K`) | **`$3.00–$30.00 / 1K`** | 9 of 15 `<= $0.006/call` sandbox eligible |
| Failed / errored calls | **`$0.00`** | Never billed |

## Zero-Signup Sandbox Rules
- Endpoint: `POST https://api.everyinfra.com/api/v1/sandbox/token` (`HTTP 200` → `ei_sbx_*` key)
- Quota: `30` calls or `5 US cents` of usage, `24h` TTL, `1` key per network & device per day, cheap sync data actions (`<= $0.006/call`)
- Live machine-readable catalog counts: `GET https://api.everyinfra.com/api/v1/stats.json`
- Full Pricing Page: https://everyinfra.com/app?ref=d2-skills-bill-b1&ui_locales=en

<!-- g1-wave9-xhs-guides -->
## Xiaohongshu (RedNote) Production API Guides

- [Xiaohongshu Search API: Filters, Sort & Pagination](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=d2-xhs-skills-b1)
- [Xiaohongshu Comments Batch Export API Guide](https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide?ref=d2-xhs-skills-b1)
- [Xiaohongshu Pugongying (`pgy_content_square`) Influencer & Creator API](https://everyinfra.com/en/blog/xiaohongshu-pugongying-influencer-creator-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu Brand Sentiment & Hashtag Monitoring API](https://everyinfra.com/en/blog/xiaohongshu-brand-sentiment-hashtag-monitoring-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu Competitor Tracking & User Posts API](https://everyinfra.com/en/blog/xiaohongshu-competitor-tracking-user-posts-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu E-Commerce Product Search & Reviews API](https://everyinfra.com/en/blog/xiaohongshu-ecommerce-product-search-reviews-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu API Providers & Pricing Comparison](https://everyinfra.com/en/blog/xiaohongshu-api-providers-comparison?ref=d2-xhs-skills-b1)

- **1-Click API Key Dashboard (`/app`, `$0/mo`, per-key caps & transparent pay-as-you-go)**: https://everyinfra.com/app?ref=d2-skills-app-b1&ui_locales=en
