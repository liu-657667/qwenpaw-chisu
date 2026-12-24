# Changelog

## v0.3.0 — 2026-12-24

- 四页 Silkletter 工作台：PR 收件箱、仓库/Fork、CI 诊断、开发周报。
- 延续中英切换、按需核验与水墨视觉；新增跨模块待办、统一报告、搜索筛选和分页。
- 在宿主隔离存储中迁移旧信匣的历史证据；旧页面和工具保留。
- 采用 DSH Silkletter v1.0.0（MIT）核心；工作台需 Node.js 22+。
- 正式 QwenPaw 2.3.1 Console 实测公开 GitHub 刷新、缓存关闭重开；匿名限流时显示待核实，不宣称全部明细通过。

Four-view workbench, scoped cache migration, preserved legacy inbox/tool, manual public reads, bilingual design, and explicit rate-limit handling. The old release history remains in VALIDATION.txt.

## v0.2.2

Per-status verification timestamps, merge cache keyed by head and base, unverified unread cards retained during partial refresh, server-provided retry deadline when available, and short SHAs for stale reviews.
