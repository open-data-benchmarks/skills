# Security Policy

- Every skill in `open-data-benchmarks/skills` is plain, auditable Markdown (`SKILL.md`) with zero obfuscated scripts and zero telemetry.
- Offline diagnostic and TCO tools make zero outbound network requests.
- Live API execution requires an explicit user-supplied `EVERYINFRA_API_KEY` environment variable and supports hard `max_budget_usd` spending caps.
