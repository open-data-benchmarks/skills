# Transparent Pay-As-You-Go USD Billing — 176 platforms / 1,818 capabilities

> **EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD (from `$0.56/1K`, `$0/mo` subscription, per-key spend caps, non-expiring balance; Failed synchronous calls are not charged).**

## Representative Live Sync Endpoint Rates (USD)
| Platform / Workflow | Live Rate (USD) | Billing Model |
|---|---|---|
| YouTube / TikTok / Douyin / Instagram transcripts & captions | **`$0.56 / 1K`** (`+ $2.50 / 1,000 min` long-video no-caption ASR) | Pay-as-you-go USD, `$0/mo` |
| Bilibili subtitles (`bilibili.subtitles`) | **`$0.79 / 1K`** (`+ $2.50 / 1,000 min` long-video ASR) | Pay-as-you-go USD, `$0/mo` |
| Web Scraping / Markdown (`web.scrape` / `web_reader`, Firecrawl replacement) | **`$0.69 / 1K`** | Pay-as-you-go USD, `$0/mo` |
| Xiaohongshu / RedNote (`23` live capabilities; `98.8%` comments success rate) | **`$5.56 / 1K`** standard sync (`$16.00 / 1K` `pgy_content_square`) | Pay-as-you-go USD, `$0/mo` |
| Pinduoduo / 拼多多 (`17` live capabilities: `search`, `categories`, `channels`, `search_suggest`, `selection_categories`, `trending_searches`, `shop_info`, `subsidy_check`, `reviews`, etc.) | **`$3.00–$30.00 / 1K`** | Pay-as-you-go USD, `$0/mo` |
| Failed sync calls | **Not charged** | Failed synchronous calls are not charged |

## Instant Pay-As-You-Go Access (No Monthly Subscription)
- **No-signup instant key (from `$10` USD, balance never expires)**: https://everyinfra.com/en/prepaid?ref=d2-pf-skills-b1 (agent spec: https://everyinfra.com/auth.md)
- **1-Click Console & Per-Key Spend Caps (`/app`)**: https://everyinfra.com/app?ref=d2-skills-bill-b1&ui_locales=en
- **Live machine-readable catalog counts (no auth)**: `GET https://api.everyinfra.com/api/v1/stats.json`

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
