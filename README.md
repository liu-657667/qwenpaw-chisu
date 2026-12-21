> **v0.2.2 / GitHub Release**：每条 PR 拆分显示 CI、合并状态和评审的核实时间；同一提交的旧证据单独标注，切到新提交不沿用旧结论。合并证据同时匹配目标提交；部分刷新时，仍在搜索结果中的未读 PR 保留为「未核实」。限流时仅根据 GitHub 响应头提示重试时间，冷却期间同一收件箱不再发出请求。评审过期的卡片展示评审提交和当前提交的短 SHA。仍然只读、仅手动刷新，不读取 Token。
>
> Per-status verification timestamps, a merge cache keyed by head and base, unverified unread cards retained during a partial refresh, a server-provided retry deadline when available, and side-by-side short SHAs for stale reviews. Public, read-only, and manual refresh only. The published contest build stays at 0.2.1.

# 尺素 · GitHub PR 收件箱 for QwenPaw

一张可以点墨的宣纸，也是一只真正能查 GitHub PR 的信匣。把跨仓库开放 PR 收到一处，分清 **CI 等待放行**、**已观察到的失败**、**合并冲突**与 **ClawSweeper 评审过期**。界面使用原创建模的墨痕、芦苇、舟、山和水，无外部图像依赖。

[GitHub ZIP · v0.2.2](https://github.com/liu-657667/qwenpaw-chisu/releases/tag/v0.2.2) · [AgentScope 插件广场 · v0.2.1](https://platform.agentscope.io/plugins/github-pr-inbox) · Apache-2.0

![尺素在 QwenPaw 2.3.1 Console 中读取公开 PR 的实测截图](docs/qwenpaw-chisu-021-console-en.webp)

*QwenPaw 2.3.1 Console 实测，截图为公开 PR 的当时状态。*

## 安装

需要支持 Public Plugin SDK 1.2 的 QwenPaw。0.2.2 已在 QwenPaw 2.3.1 正式版 Console、Linux / Python 3.12 验证。从 GitHub Release 下载 ZIP，在运行中的 QwenPaw 插件管理中导入；插件广场仍提供 0.2.1。也可从源码安装：

```sh
qwenpaw plugin install "$PWD/github-pr-inbox"
qwenpaw plugin info github-pr-inbox
python -m qwenpaw.plugins.check ./github-pr-inbox --runtime
qwenpaw app --host 127.0.0.1
```

在带插件前端支持的 Console 中，插件声明「尺素」菜单和页面 `/github-pr-inbox/desk`。输入 GitHub 用户名，点「刷新」发起匿名查询；「上次结果」只读本地缓存；「标为已读」只改本地未读。点留白落墨，支持撤一笔和换纸。键盘可聚焦画布后按回车或空格落墨。插件也保留工具 `github_pr_inbox`，工具和页面使用宿主为各自入口提供的隔离存储，未读不互通。

点页首的 **EN / 中文** 在两种界面之间切换。当前账号输入、分类、所选 PR、未读和画布不因换语言被清空；下次打开仍用上次选择。GitHub 原文标题、仓库名和链接不翻译。

只读取公开 GitHub 数据，不读 token、不写 GitHub、不定时刷新、不调用模型；如果通过聊天调用工具，聊天本身仍遵循宿主的模型配置。最多检查最近更新的 8 条开放 PR。覆盖不完整时明确标注；未知不等于通过，未出现不等于关闭。第一轮只建基线。

## 三个可复现验收案例

在隔离配置下运行 `python tests/probe.py`。使用真实 SDK PluginTestHost 和固定 GitHub HTTP 响应，不发 GitHub 请求或调用模型。

| 案例 | 输入与操作 | 预期 | 实际 |
| --- | --- | --- | --- |
| 1. 区分放行与失败 | 刷新合成账号；当前提交主 CI 为 action_required，附加工作流成功 | 主 CI 待放行，不误判失败或全绿；首次无未读 | 通过 |
| 2. 当前提交和未读 | 主 CI 变为 failure，机器人评审对应旧 SHA；连续刷新两次 | 判断失败和评审过期，只有同一条未读 | 通过 |
| 3. 限流、隔离与重开 | 建立未读后触发 429，再读缓存、切换账号/宿主身份/工作区、重开后标已读 | 旧记录不丢，隔离身份无旧缓存，重开仍未读，明确标记后归零 | 通过 |

## 验证范围

- **0.2.2**：最终 ZIP 导入 QwenPaw 2.3.1，正式 Console 真实匿名刷新返回 5 条公开 PR，3 条明细核实、2 条因限流待核实但仍留在列表。中英文切换保留选中 PR，重开保留语言。部分刷新和合并目标变更均有确定性回归。
- QwenPaw 2.3.1 正式版：安装 0.2.1 并从正式 Console 工具栏打开；真实匿名 GitHub 刷新取得当次搜索的 5/5 条明细。现场检查切换语言保留选中 PR 与未读、不重复请求；390px 检查和重载后语言保留。
- 早期验证：QwenPaw CLI 安装/查看信息、SDK 工具和 HTTP 路由验证通过。
- 真实 QwenPaw 后端向公开 GitHub 查询：当次搜索返回 5 条，取得 3 条 PR 明细；另有请求未完整核实，结果明确标注部分覆盖。
- Chromium 1440 / 390 宽度使用打包的前端代码、测试菜单和真实 QwenPaw 后端：菜单注册渲染、按需取缓存、PR 详情、点墨/撤销/换纸通过。
- 从源码干净构建完整 Console 后，展开侧栏工具区，点击「尺素」进入插件；缓存接口、点墨、撤销、换纸、390px 布局均实测通过。该次预发布验证没有经插件市场安装。

## 比赛演示顺序

1. 从宿主菜单打开「尺素」，展示宣纸、信匣和来信；在留白处点墨，撤回不影响 PR 状态。
2. 用公开账号刷新，点开一封来信，对照当前提交与对应的 CI 或机器人记录。若 GitHub 限流或没有合适的公开状态，改用上面的固定案例，明确说明是测试数据。
3. 展示同一条变化不会叠加未读；重开仍可从缓存读取，标已读不修改 GitHub。


## English quick start

Install the extracted `github-pr-inbox` directory with `qwenpaw plugin install "$PWD/github-pr-inbox"`. Open **尺素** in the Console tools menu. The **EN / 中文** button changes the full inbox UI and remembers your preference without reloading GitHub data or deselecting a PR. Original GitHub titles and repository names are left intact. Use **Refresh** for public read-only results, **Cached scan** for the last saved results, and **Mark all read** to clear local unread notices only.

The 0.2.1 language change was checked in Chromium at 1440 px and 390 px with mock responses via the shipped frontend entry. The shipped 0.2.1 code was also installed and checked in the official QwenPaw 2.3.1 Console with an actual public GitHub refresh (5 of 5 results); the earlier test results remain in VALIDATION.txt.
