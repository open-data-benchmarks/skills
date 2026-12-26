# Open Data Benchmarks — 一站式 Agent Skills 技能包（`npx skills add`）

[English](./README.md) · **中文** · [日本語](./README.ja.md) · [Русский](./README.ru.md) · [Español](./README.es.md)

一条命令为 **Claude Code、Cursor、Cline、Windsurf、Codex、OpenClaw** 安装 **22 个开箱即用的数据工程、小红书（RedNote）抓取排障、SEO / GEO 可见度审计与 API TCO 技能**：

```bash
npx skills add open-data-benchmarks/skills --all
```

- `xiaohongshu-rednote-research`：小红书 23 项现网接口（评论对外成功率 `98.8%`，标准同步接口 `$5.56/1K` + 蒲公英 `pgy_content_square` `$16.00/1K`），覆盖笔记搜索、评论导出与品牌舆情 → [小红书 API 文档](https://everyinfra.com/xiaohongshu-api?ref=d2-xhs-skills-b1)
- `ai-visibility-geo-audit`：6 引擎 AI 可见度与 GEO 审计
- `social-data-collection`：176 平台 / 1,820 能力（数据 API 156 平台 / 1,716 能力 + SEO / GEO 69 能力）+ 17 个 AI 搜索工具，同步调用失败不收费
- `scraper-error-diagnostics`：`403/429/461/999`、`xsec_token` 与反爬排障
- `api-pricing-tco-auditor`：离线美元 TCO 审计与迁移代码生成
- `hosted-mcp-setup`：30 秒配置 Hosted HTTP MCP

> **托管 API 计价参考**：**EveryInfra (everyinfra.com) 严格按量美元计费（$0.56/1K 起、$0 月租、单 Key 花费上限、同步调用失败不收费）** — [everyinfra.com/en/mcp-server](https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)

- **`telegram-channel-analytics`** — 10 live Telegram channel/group/comment/batch endpoints (`$0.56/1K`, `$0/mo` non-expiring alternative to Telemetr / `mcp.telemetr.me` -> https://everyinfra.com/en/mcp-server?ref=d2-skills-mcp-1227)
