# 尺素 · Silkletter GitHub 开发助手｜v0.3.0 参赛验证案例

GitHub：[liu-657667/qwenpaw-chisu](https://github.com/liu-657667/qwenpaw-chisu) · [Release](https://github.com/liu-657667/qwenpaw-chisu/releases/latest)

## 功能与安装

一纸尽览开发日常：宣纸和水墨风的四页工作台，以公开 GitHub PR 收件箱汇总需要关注的变化、仓库页观察 Fork 与上游状态、CI 诊断区分失败/等待/未核实、周报页查看七日活动及历史快照。支持中英切换、筛选、分页、导出和宿主隔离缓存。原旧信匣和工具仍保留。

下载 0.3.0 ZIP，解压并从包含 `github-pr-inbox` 的目录执行：

```sh
qwenpaw plugin install "$PWD/github-pr-inbox"
qwenpaw plugin info github-pr-inbox
qwenpaw app --host 127.0.0.1
```

工作台需要 QwenPaw SDK 1.2、QwenPaw 2.3.1（正式 Console 实测）及宿主 Node.js 22+。插件不需要模型或 GitHub Token。进入 Console 中「尺素」的 `/github-pr-inbox/desk`。SHA-256（正式包与验收候选完全一致）：`76a284a9d8cf83e60d6ff648ce82a2c22ff14423dee465fb1348139c50439a49`。

## 四页工作流

| 模块 | 演示步骤与预期 | 验证范围 |
| --- | --- | --- |
| 收件箱 | 输入公开用户名、手动刷新。按 CI、冲突、评审等条件筛选；无未读时仍能看待处理和完整报告；限流显示待核实与冷却，历史不被误清空。 | 正式宿主真实 GitHub 刷新和重开已实测，见下文；另有固定响应/SDK 回归。 |
| 仓库 | 读取公开 Fork 列表，搜索分页，按需比较选中的仓库和上游；不执行 fetch/pull/push。 | 四页官方入口、固定响应和布局验证；此次正式宿主真实刷新只执行收件箱。本地核验默认关闭。 |
| CI 诊断 | 输入或选择公开 PR，读取当前提交的工作流、检查、作业与步骤；将等待放行与真正失败分开，信息不足显示待核实。 | SDK 固定响应/界面验证；此次未在正式宿主重复真实 CI 查询。 |
| 周报 | 手动查询公开七日活动与前期对照，切换历史快照及中英文展示，导出报告。 | SDK 固定响应/界面验证；此次未在正式宿主重复真实周报查询。 |

## 可复跑的确定性回归（不访问 GitHub、不调用模型）

在 Linux / Python 3.12 的独立环境安装 QwenPaw 2.3.1，从源码根目录执行 `python tests/evidence.py` 与 `python tests/probe.py`。使用真实 QwenPaw PluginTestHost，旧信匣工具和 HTTP 路由接收 httpx MockTransport 的固定 GitHub 响应。

1. **区别待放行与失败**：当前提交主工作流为 action_required、辅助工作流成功；预期显示等待放行而非失败或全绿；首次刷新建立基线，无未读。
2. **当前提交与幂等未读**：主 CI 变为 failure，机器人评审指向旧 SHA；连续刷新两次，预期显示失败/评审过期，不采用非机器人评论作为当前证据，且同一变化不叠加未读。
3. **限流、隔离、重开**：已有未读后触发限流，读取原有缓存、切换账号/宿主身份/工作区、重开后标记已读；预期旧数据保留，其他身份不可读取，重开仍有记录且标记后仅影响本地。

此前候选阶段还进行了 DSH 核心、工作台 SDK 固定响应以及 1440/390 px 布局验证；不把这些控制数据的结果描述为真实 GitHub 数据。

## 正式宿主实时验收（2026-12-24）

同一候选 ZIP 安装进正式 QwenPaw 2.3.1 Console（Linux、Python 3.12、Node.js 24），在收件箱手动刷新公开账号 `liu-657667`：

- HTTP 200；搜索完整，共观察到 88 条 PR 记录。
- 详细核验受到 GitHub 匿名 API 配额限制；6 条开放 PR 留在待核实区。页面正确显示冷却，不把未知误报为通过。
- 缓存写入两次，关闭页面再打开可恢复账号、报告与冷却，没有第二次刷新。
- 隔离测试宿主关闭了模型自动发现与遥测；浏览器只访问本地宿主，官方 Console 的无关 PyPI 版本检查被拦截。插件未调用模型、未使用凭据。
- 四页入口此前经官方宿主验证；本次真实网络刷新只验证收件箱，不宣称仓库、CI、周报各自真实查询或全部 PR 明细验证完毕。

真实界面截图：[QwenPaw Console](https://github.com/liu-657667/qwenpaw-chisu/blob/main/docs/qwenpaw-chisu-030-console.png)，验证结果：[JSON](https://github.com/liu-657667/qwenpaw-chisu/blob/main/docs/qwenpaw-chisu-030-console-result.json)。

## 边界

仅手动读取公开数据，匿名限额有限；快照不等于实时状态，不读私有仓库、不读 Token、不修改 PR/仓库、不运行 CI、不调用模型。不是自动代码审查 Agent。管理员显式配置时才可核验允许的本地仓库，默认关闭。
