# 尺素 · Silkletter for QwenPaw

一纸尽览开发日常。尺素从 GitHub PR 收件箱升级为四页开发助手：收件箱、仓库、CI 诊断、周报。延续宣纸、墨痕、山水与朱砂印章的设计；所有数据查询均由使用者手动发起。

**v0.3.0** · [GitHub Release](https://github.com/liu-657667/qwenpaw-chisu/releases/latest) · [AgentScope 插件广场](https://platform.agentscope.io/plugins/github-pr-inbox) · [验证记录](VALIDATION.txt)

![尺素在正式 QwenPaw 2.3.1 Console 中的真实公开 GitHub 查询结果](docs/qwenpaw-chisu-030-console.png)

*2026-12-24 正式 Console 验证截图。真实公开数据，部分 PR 明细受到匿名 API 限流，页面明确标注待核实与冷却。*

## 四页工作台

| 模块 | 功能 |
| --- | --- |
| 收件箱 | 跨仓库公开 PR、未读变化，筛选 CI 失败、冲突、待审查和待处理 |
| 仓库 | 公开 Fork 状态与上游比较，按需分页检索；本地仓库核验默认关闭 |
| CI 诊断 | 查看当前提交的检查、工作流、作业和步骤状态；区分失败、等待人工操作、未核实 |
| 周报 | 七日开发活动观察、历史快照、对照趋势和中英文导出 |

未知状态不等于通过。部分刷新时保留历史状态及未读，限流时遵循 GitHub 返回的冷却时间。插件 ID 保持 `github-pr-inbox`，旧信匣入口与原有工具继续提供；新工作台可读取旧缓存并明确标注历史信息，缓存按宿主身份、工作区及账号隔离。

## 安装

需要 QwenPaw **2.3.1**（manifest 声明 2.3.1–2.4.0，实际完整宿主已验证 2.3.1）、Public Plugin SDK 1.2 和宿主上的 **Node.js 22+**。无需 DSH、npm 依赖、GitHub Token 或模型配置。v0.3.0 未验证 2.4.0。

下载 [Release ZIP](https://github.com/liu-657667/qwenpaw-chisu/releases/latest)，解压后安装其中的 `github-pr-inbox` 目录，不要直接把 ZIP 路径传给 CLI：

```sh
qwenpaw plugin install "$PWD/github-pr-inbox"
qwenpaw plugin info github-pr-inbox
qwenpaw app --host 127.0.0.1
```

在 Console 中从「尺素」进入 `/github-pr-inbox/desk`，填写公开 GitHub 用户名并刷新。使用中/EN 切换语言。旧信匣位于独立入口，原有工具 `github_pr_inbox` 的数据仍由其各自宿主存储隔离。

默认只读取 GitHub **公开** 数据，不读取 Token、不修改 PR/仓库、不自动刷新、不调用语言模型。匿名 API 额度有限，建议按需使用。插件不是自动代码审查 Agent，不对代码安全作出审查结论。通过宿主聊天调用旧工具时，聊天本身仍遵循宿主的模型配置。只有管理员显式配置匹配的宿主身份、工作区及允许目录，仓库页才提供本地只读核验，不执行 fetch/pull/push。

## 验收

- 实际 v0.3.0 候选 ZIP 已在官方 QwenPaw 2.3.1 Console（Linux / Python 3.12 / Node 24）安装，四页工作台注册通过。
- 实际界面手动刷新公开账号：HTTP 200，88 条 PR 搜索结果，搜索完整；详细核验受到匿名配额限制，6 条开放 PR 显示待核实。两次缓存写入；关闭页面再打开后账号、报告和冷却恢复，且没有第二次扫描。
- 隔离的验收宿主关闭模型发现及遥测；浏览器只访问本地宿主，无关 PyPI 查询被拦截。没有请求模型或使用凭据。
- 此前候选阶段已执行核心测试、SDK 验收及 1440/390 px 布局验证；完整宿主实时验收没有重复验证所有其他模块的真实 GitHub 请求。详见 [验证记录](VALIDATION.txt) 与 [真实验收摘要](docs/qwenpaw-chisu-030-console-result.json)。

## 许可证

QwenPaw 适配部分为 Apache-2.0；复用的 DSH [Silkletter v1.0.0](https://github.com/liu-657667/dsh-github-pr-report/tree/v1.0.0) 工作台及核心代码为 MIT（原许可证随包分发）。

## English

Silkletter is a read-only GitHub development workbench for QwenPaw. Its four views are the PR inbox, repository/fork inspection, CI diagnostics, and weekly activity reports. It uses public anonymous GitHub reads only, on demand. It never reads GitHub credentials, writes to GitHub, reruns checks or calls a language model. Local repository inspection is disabled unless explicitly configured by the host administrator.

Install the extracted `github-pr-inbox` directory with `qwenpaw plugin install "$PWD/github-pr-inbox"`. SDK 1.2 and Node.js 22+ are required; the real-host test used QwenPaw 2.3.1, Python 3.12 and Node 24. Switch between Chinese and English from the workbench.

The v0.3.0 package was installed in the official Console. A manually triggered public GitHub refresh returned HTTP 200 with 88 observed PRs; the public search completed, while 6 open PRs remained unverified due to the anonymous rate limit. The saved report, account, and cooldown survived closing and reopening the page without a second scan. This result does not establish that every detail or module was verified in a live request.
