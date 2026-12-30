---
name: seo-keywords-backlinks-aio-api
description: "Query 71 SEO / GEO capabilities (/market/search-seo) including pay-as-you-go Keyword, Domain (ai_overview_reference), and 2019+ Backlink endpoints plus 17 AI search tools (/api/v1/search) with $0/mo subscription."
---

# SEO / GEO API (`69` Capabilities · `keywords` / `seo_domains` / `backlinks` / `ai_answers` + `17` AI Search Tools)

Use this skill when an AI agent or SEO engineering pipeline needs **real Google Ads search volume, CPC, keyword difficulty (KD), search intent, Google AI Overview citations (`ai_overview_reference`), and historical backlink graph data (indexed since 2019)**—without paying `$99–$999/mo` fixed SaaS seats or relying on fragile SERP scrapers that lack real volume/backlink indices.

## 1. 17 Newly Added SEO Endpoints Inside the 94-Capability `/market/search-seo` Category (`$0/mo` Floor)

Unified REST (`POST https://api.everyinfra.com/api/v1/social`) and stateless HTTPS Remote MCP (`https://api.everyinfra.com/mcp`, `Authorization: Bearer <KEY>`, per-key USD spend caps) across **184 platforms / 1,903 data capabilities (`Data APIs 164/1,832 + SEO / GEO 71`) + 17 AI search tools** (Failed synchronous calls are not charged):

### A. Keywords API (`platform: "keywords"`, 5 endpoints)
| Action | Verified Cost (USD / call) | What It Returns |
|---|---:|---|
| `search_volume` | `$0.153` | Real Google Ads monthly search volume, CPC, competition & 12-month trends |
| `ideas` | `$0.041` | Related keyword ideas with search volume & CPC |
| `difficulty` | `$0.224` | Bulk keyword difficulty (KD 0–100) scoring |
| `intent` | `$0.224` | Search intent classification (informational / commercial / transactional / navigational) |
| `overview` | `$0.163` | Combined volume, CPC, KD & SERP overview |

### B. SEO Domains API (`platform: "seo_domains"`, 4 endpoints — incl. `ai_overview_reference`)
| Action | Verified Cost (USD / call) | What It Returns |
|---|---:|---|
| `overview` | `$0.021` | Domain organic traffic, ranked keyword count & position distribution |
| `ranked_keywords` | `$0.041` | Ranked keywords, positions, URLs & **`ai_overview_reference`** (Google AI Overview citation flags) |
| `competitors` | `$0.041` | Competing organic domains ranked by keyword overlap |
| `keyword_intersection` | `$0.041` | Direct keyword gap / overlap between target & competitor domains |

### C. Backlinks API (`platform: "backlinks"`, 8 endpoints — Live Index Since 2019)
| Action | Verified Cost (USD / call) | What It Returns |
|---|---:|---|
| `summary` | `$0.041` | Domain rank, total backlinks, referring domains, spam score & dofollow ratio |
| `list` | `$0.047` | Individual referring pages, anchor text, dofollow/nofollow & first/last seen |
| `referring_domains` | `$0.047` | Unique referring root domains sorted by authority |
| `anchors` | `$0.047` | Anchor text distribution across the backlink profile |
| `top_pages` | `$0.047` | Most linked pages on any domain |
| `bulk_counts` | `$0.102` | Batch backlink & referring-domain counts for up to hundreds of URLs |
| `history` | `$0.048` | Historical backlink & referring-domain growth curve (since 2019) |
| `competitors` | `$0.047` | Domains sharing the highest backlink/referring-domain overlap |

## 2. Quick Example (`seo_domains.ranked_keywords` with `ai_overview_reference`)

```bash
curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"seo_domains","action":"ranked_keywords","params":{"target":"example.com","limit":50}}'
```

## 3. Get a Pay-as-You-Go Key (10s, `$0/mo` Floor)

- **[Open Dashboard (`/app`)](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)**
