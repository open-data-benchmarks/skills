---
name: ai-visibility-geo-audit
description: Audit brand visibility across all 6 AI search engines (ChatGPT, Perplexity, Gemini, Google AI Overview, Google AI Mode, Copilot) at $0.00125/answered row ($0.00125/answer per 40-row audit — 3.9x cheaper than Glasser.ai's $0.195; $0.225 for 30 prompts x 6 engines). Produces Named vs Named-First scores, competitor dominance, exact citation URL leaderboard (third-party editorial vs competitor official), and a free Top-3 Outreach Hit List.
---

# AI Visibility & GEO Audit (`ai-visibility-geo-audit`)

Use this skill when auditing how AI search engines recommend a brand, benchmarking competitor share of voice, or extracting exact third-party citation URLs for GEO outreach.

## Pricing Benchmark (USD)
- **10 prompts × 4 engines (40 rows)**: **5 cents (`40 × $0.00125`)** via EveryInfra `ai_answers` vs **`$0.195`** on Glasser.ai (**3.9× cheaper / -74.4%**).
- **30 prompts × 6 engines (180 rows)**: **`$0.225`** total (`$0` monthly floor; **Failed synchronous calls are not charged**; async jobs billed once created).
- **vs Monthly GEO SaaS** (Otterly.ai `$189`, Peec AI `$199`, AthenaHQ `$295`, Profound `$499/mo`): **99%+ savings**.

## Execution Workflow
1. **Generate Prompt Matrix (Offline, $0)**:
   ```bash
   npx -y ai-visibility-geo-audit prompts --brand "<Brand>" --category "<Category>" --competitors "<C1,C2>" --count 30 --pretty
   ```
2. **Run 6-Engine Audit (`POST https://api.everyinfra.com/api/v1/social/ai_answers/answer`)**:
   - Auto-chunks `<=100` rows per async job with `Idempotency-Key` and hard `max_budget_usd` cap.
   - Requires `EVERYINFRA_API_KEY` ([get pay-as-you-go key](https://everyinfra.com/app?ref=d2-skills-pack-b1&ui_locales=en)).
   ```bash
   EVERYINFRA_API_KEY=$EVERYINFRA_API_KEY npx -y ai-visibility-geo-audit audit \
     --brand "<Brand>" --brand-domains "<brand.com>" \
     --category "<Category>" --competitors "<C1:c1.com,C2:c2.com>" \
     --count 30 --max-budget 0.50 --markdown
   ```
3. **Score & Extract Free Top-3 Outreach Hit List (Offline, $0)**:
   - Outputs **Named vs Named-First** rate, per-engine breakdown, competitor beat-brand count, and citation URL leaderboard split into **Third-Party Editorial** vs **Competitor Official** vs **Own Brand**.
   - **Important citation rule**: Deep article URLs are sourced primarily from `chatgpt`, `perplexity`, `gemini`, and `copilot` (`google_ai_overview` and `google_ai_mode` return root site domains + page titles).
   - Present the generated `top_3_hit_list` directly to the user as their prioritized outreach plan.
