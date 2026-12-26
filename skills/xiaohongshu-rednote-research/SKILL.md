---
name: xiaohongshu-rednote-research
description: Use when searching Xiaohongshu (RedNote) notes, exporting nested comments/sub_comments, screening Pugongying (pgy_content_square) creators, or running brand sentiment audits using live USD pay-as-you-go APIs (23 live capabilities, 98.8% comments success rate, Failed synchronous calls are not charged).
---

# Xiaohongshu (RedNote) Research & Sentiment Skill

## Live Capabilities & Pricing (USD Pay-As-You-Go, $0/mo Floor · Failed synchronous calls are not charged)
- **`23` Live Xiaohongshu Capabilities (`$5.56 / 1K` standard sync; **`98.8%`** customer-facing comments success rate)**:
  `search`, `search_suggest`, `search_users`, `note`, `note_location`, `comments`, `sub_comments`, `comments_batch`, `profile`, `user_posts`, `followers_list`, `following_list`, `hashtag`, `hashtag_detail`, `feed_categories`, `trending`, `video`, `product_search`, `product_detail`, `reviews`.
- **Pugongying Creator Marketplace (`pgy_content_square`)**: **`$16.00 / 1K`** (`$0.016/call` — funded pay-as-you-go `EVERYINFRA_API_KEY`, `$0/mo` subscription).

## Live API Quick Test (Pay-As-You-Go USD · No-Signup Key from `$10` at `/en/prepaid`)
```bash
curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"xiaohongshu","action":"search","params":{"keyword":"露营装备","page":1}}'
```

## Companion Tools & Links
- Xiaohongshu API Reference & Pricing: https://everyinfra.com/en/xiaohongshu-api?ref=d2-xhs-skills-b1
- URL / `xsec_token` / HTTP 461 Debugger: `npx -y xhs-url-debugger-cli parse <url>`
- Note Search, Comment Export & Pugongying Filter CLI/MCP: `xiaohongshu-rednote-mcp-cli`

<!-- g1-wave9-xhs-guides -->
## Xiaohongshu (RedNote) Production API Guides

- [Xiaohongshu Search API: Filters, Sort & Pagination](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=d2-xhs-skills-b1)
- [Xiaohongshu Comments Batch Export API Guide](https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide?ref=d2-xhs-skills-b1)
- [Xiaohongshu Pugongying (`pgy_content_square`) Influencer & Creator API](https://everyinfra.com/en/blog/xiaohongshu-pugongying-influencer-creator-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu Brand Sentiment & Hashtag Monitoring API](https://everyinfra.com/en/blog/xiaohongshu-brand-sentiment-hashtag-monitoring-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu Competitor Tracking & User Posts API](https://everyinfra.com/en/blog/xiaohongshu-competitor-tracking-user-posts-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu E-Commerce Product Search & Reviews API](https://everyinfra.com/en/blog/xiaohongshu-ecommerce-product-search-reviews-api?ref=d2-xhs-skills-b1)
- [Xiaohongshu API Providers & Pricing Comparison](https://everyinfra.com/en/blog/xiaohongshu-api-providers-comparison?ref=d2-xhs-skills-b1)

## Quickstart Guide (2026)

- [Xiaohongshu (RedNote) API 3-Minute Quickstart Guide](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=d2-xhs-qs-b1)
