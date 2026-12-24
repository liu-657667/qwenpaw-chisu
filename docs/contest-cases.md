# 尺素 · GitHub PR 收件箱｜三个可复现案例
> 历史 v0.2.1 固定案例和截图，保留用于旧信匣回归；当前工作台 v0.3.0 已在官方 Console 实测，见 [README](../README.md)。

作品 0.2.1：[插件市场](https://platform.agentscope.io/plugins/github-pr-inbox) · [源码](https://github.com/liu-657667/qwenpaw-chisu) · [社区介绍](https://platform.agentscope.io/community/articles/32ce401f727040e6aad00a33c048d1ac)

## 如何复跑

在 Linux / Python 3.12 的独立环境中安装 QwenPaw 2.3.1。从源码仓库根目录执行 `python tests/probe.py`。脚本在临时目录启动真实 QwenPaw PluginTestHost，调用实际插件工具和页面后端路由；GitHub 响应使用 httpx MockTransport 固定，不使用真实 GitHub 请求、Token 或模型。

### 1. 区分 CI 待放行与失败

- 问题：辅助任务通过可能掩盖主工作流还在等待放行。
- 输入：同一当前提交的主 CI 为 `action_required`，辅助工作流为 `success`，机器人评审与当前提交匹配。
- 步骤：先读缓存，再首次刷新测试账号。
- 预期：缓存操作不请求 GitHub；主 CI 待放行，不判为失败或全绿；首次无未读。
- 实际：通过；输出 PASS 1，页面接口也返回 `approval_required`。

### 2. 只认当前提交，重复刷新不堆未读

- 问题：旧提交的自动评审可能被误认作当前结论；重复刷新可能重复提醒。
- 输入：主工作流变为 `failure`，ClawSweeper 指向旧提交；另有非机器人评论声称评审当前提交。
- 步骤：从案例 1 的缓存出发，在故障阶段连续刷新两次。
- 预期：显示当前 CI 失败与旧评审过期；非机器人评论不改变结果；仅一条未读。
- 实际：通过；输出 PASS 2，页面接口返回 `failed` 与 `stale`，重复刷新未读仍为一条。

### 3. 限流后保留缓存，且不同身份不串数据

- 问题：GitHub 匿名限流可能把旧状态误清空；共享宿主可能读到其他身份的缓存。
- 输入：已有一条未读；GitHub 返回 403 且限额余量为 0；另一账号、宿主用户及工作区读取缓存。
- 步骤：触发限流，再读取原缓存及各隔离身份缓存，重开同一宿主后标记已读。
- 预期：页面接口明确返回 429，原数据及未读仍在，其他身份无历史缓存，重开后仍保留，标已读后未读为零。
- 实际：通过；输出 PASS 3 与 PASS 4，覆盖真实 SDK 工具和页面 HTTP 路由。

## 独立现场验证

在 QwenPaw 2.3.1 正式版 Console 打开打包插件，以公开账号执行真实匿名刷新，当次取到 5/5 条明细。切换中英文后仍是原 PR，未读不变，不重查 GitHub；390px 界面和重新载入后语言偏好也通过。截图反映当时的公开数据，并非上述固定测试数据。

[查看真实 Console 截图](https://github.com/liu-657667/qwenpaw-chisu/blob/main/docs/qwenpaw-chisu-021-console-en.webp)
