---
name: social-data-collection
description: Collect structured public data across 176 platforms and 1,818 data capabilities plus 17 web search tools (TikTok, Instagram, Xiaohongshu/RedNote, Douyin, X/Twitter, YouTube, LinkedIn, Amazon, Google Maps, Web Search, AI Answers) via one unified pay-as-you-go REST API or Hosted HTTP MCP ($0/mo subscription, per-key spend caps, non-expiring balance).
---

# Unified 176-Platform Data Collection (`social-data-collection`)

Use this skill when the user needs structured public social, e-commerce, search, maps, or AI search data without maintaining brittle headless browsers, residential proxies, or per-platform vendor subscriptions.

## Core Advantages
- **176 platforms / 1,818 data capabilities (`Data APIs 156/1,749 + SEO / GEO 69`)** behind one API key (`EVERYINFRA_API_KEY`) and one unified schema.
- **Transparent USD pay-as-you-go**: `$0` monthly commitment, non-expiring prepaid balance, per-key spend caps (**Failed synchronous calls are not charged**; async jobs bill when created).
- **Zero local browser overhead**: Works over REST (`https://api.everyinfra.com`) or Hosted HTTP MCP (`https://api.everyinfra.com/mcp`).

## Quick Reference Endpoints
- **Social / E-Commerce / Maps / AI Answers**: `POST https://api.everyinfra.com/api/v1/social/<platform>/<action>`
  - Examples: `tiktok/profile`, `instagram/profile`, `xiaohongshu/note`, `douyin/search`, `linkedin/person_profile`, `amazon/product_detail`, `google_maps/search`, `ai_answers/answer`.
- **Web Search (17 tools)**: `POST https://api.everyinfra.com/api/v1/search` (`web`, `deep`, `news`, `scholar`, `forum`, `places`, `shopping`, `read`, `crawl`, `crosscheck`).
- **Async Job Polling** (for batch/AI Answers jobs): `GET https://api.everyinfra.com/api/v1/jobs/{job_id}`.
- **Live OpenAPI Schema**: `GET https://api.everyinfra.com/openapi.json`.

## Setup & Keys
- Always read `EVERYINFRA_API_KEY` from environment variables; never hardcode keys in source files.
- Docs & pay-as-you-go signup: `https://everyinfra.com/app?ref=d2-skills-pack-b1&ui_locales=en`.

<!-- g1-44-transcript-guides -->
## Related Video Transcript Guides

- TikTok Transcript API: https://everyinfra.com/en/blog/tiktok-transcript-api?ref=d2-skills-pack-b1
- Instagram Reels Transcript API: https://everyinfra.com/en/blog/instagram-reels-transcript-api?ref=d2-skills-pack-b1
- Multi-Platform Video Transcript MCP: https://everyinfra.com/en/blog/multi-platform-video-transcript-mcp?ref=d2-skills-pack-b1

<!-- g1-wave11-vertical-guides -->
## Vertical E-Commerce, Reviews, Jobs & Property Guides

- Walmart & Amazon Product & Reviews API: https://everyinfra.com/en/blog/walmart-amazon-product-reviews-api-guide?ref=d2-skills-w11-b1
- Trustpilot & Yelp Reviews API Comparison: https://everyinfra.com/en/blog/trustpilot-yelp-reviews-api-comparison?ref=d2-skills-w11-b1
- Indeed & Glassdoor Jobs & Reviews API: https://everyinfra.com/en/blog/indeed-glassdoor-jobs-reviews-api-guide?ref=d2-skills-w11-b1
- Realtor & Zillow Property Data API: https://everyinfra.com/en/blog/realtor-zillow-property-data-api-comparison?ref=d2-skills-w11-b1
- Airbnb Market Analytics API: https://everyinfra.com/en/blog/airbnb-api-market-analytics-scraper-guide?ref=d2-skills-w11-b1

<!-- free-browser-transcript-tools -->
## Try in Browser Without Signup (Free Video Transcript Tools)

Test video caption extraction directly in your browser with zero signup or credit card:
- **[Free YouTube Transcript Extractor](https://everyinfra.com/en/free-tools/youtube-transcript?ref=d2-skills-ft-b1)**
- **[Free TikTok Transcript Extractor](https://everyinfra.com/en/free-tools/tiktok-transcript?ref=d2-skills-ft-b1)**
- **[Free Douyin Transcript Extractor](https://everyinfra.com/en/free-tools/douyin-transcript?ref=d2-skills-ft-b1)**

<!-- pdd-unhold-1220 -->
## Pinduoduo (拼多多) E-Commerce Selection & Reviews (17 Live Capabilities)
- **Verified Pay-As-You-Go Sync Actions (`$0/mo`, Failed synchronous calls are not charged)**: `categories`, `channels`, `search_suggest`, `selection_categories`, `trending_searches` (`$3.00/1K`); `search` (`$5.56/1K`); `shop_info`, `subsidy_check` (`$6.00/1K`); `reviews` (`$16.67/1K`).
- **6 Funded-Key Sync Actions (`> $0.006/call`)**: `home_feed` (`$10.00/1K`), `reviews` (`$16.67/1K`), `channel_feed`/`flash_sales`/`live_ranking`/`subsidy_products` (`$30.00/1K`).
- Pinduoduo API Docs & Pricing: https://everyinfra.com/en/pinduoduo-api?ref=d2-pdd-skills-b1
