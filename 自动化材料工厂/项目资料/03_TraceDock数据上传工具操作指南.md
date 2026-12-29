# Trace Dock CLI 使用文档（数据上传工具操作指南）

- 来源：https://aicarrier.feishu.cn/wiki/ADmEwybYiiW6N5k4XsocPx8wnLd
- 发布：上海人工智能创新中心 / 数据平台中心
- 页面标注更新：12 月 22 日

## Trace Dock

Trace Dock 是一个交互式命令行工具，用来选择 Codex、Claude Code、Gemini、OpenCode、OpenClaw、Pi、Hermes Agent、DeepSeek Harness、ZCode 的历史会话，检查本机 workspace，并把你授权的内容上传到 Trace Dock 服务端。

它适合需要提交任务轨迹、复现材料或项目快照的场景。工具会先展示发现结果，再分别请求“读取本机数据”和“上传到服务端”的确认；未确认前不会读取 workspace 内容或上传文件。

**workspace 分级规则：**

| 情况 | Policy | 备注 |
| --- | --- | --- |
| workspace == 用户 home 目录 | path_only | 只记录路径，不上传 |
| workspace 包含 home 目录（即 home 的父目录） | path_only | 只记录路径，不上传 |
| 目录名匹配训练产物模式（checkpoints、datasets、artifacts、runs 等）或含 events.out.tfevents.* 文件 | path_only | 只记录路径，不上传 |
| workspace 目录里有 ≥2 个独立代码仓库 | path_only | 只记录路径，不上传 |
| workspace 目录大于 30GiB | path_only | 只记录路径，不上传 |
| 其余情况（有项目标记文件、有源码文件、或普通目录） | snapshot | 正常上传 |

## 开始使用

### 1. 安装

使用 npm 全局安装。需要 Node.js 18 或更高版本。

```bash
npm install -g @pjlab/trace-dock    # 当前最高为 0.2.5 版本
```

支持 Linux x64 / ARM64、macOS Intel / Apple Silicon、Windows x64 / ARM64。npm 安装时不要使用 `--omit=optional`。

### 2. 申请 CLI Token

Trace Dock CLI 需要用户 token 登陆，请在 https://47.116.163.225/ 登陆后申请自己的 token。

- 实验室内部：邮箱登录，填写承担单位（实验室内部）、姓名、所属部门。
- 01 专项外发单位：邮箱登录，填写承担单位（选择项目承担单位）、姓名、项目编号。

页面提示：验证码 10 分钟内有效，登录会话有效 7 天。

### 3. 运行

直接运行会进入交互式流程：

```bash
trace-dock
```

你需要准备：

1. 服务端申请的个人 token。
2. 本机已经存在的上述工具会话数据。

运行过程中会依次完成身份验证、选择工具、发现会话、选择上传范围、本机采集确认、上传确认和服务端校验。服务端返回完成状态并保存本地回执后，任务才算完成。

### 4. 选择会话并上传

界面中的“全部上传”只表示全部符合条件的会话，仍会遵守 workspace 目录授权、敏感信息排除和大文件规则。

选择“部分上传”后，使用键盘操作：

| 按键 | 作用 |
| --- | --- |
| ↑ / ↓ | 移动当前会话 |
| 空格 | 选择或取消当前会话 |
| A | 全选或取消全选 |
| / | 按会话 ID 或 workspace 路径搜索 |
| D | 查看当前会话详情 |
| PgUp / PgDn | 翻页 |
| Enter | 确认当前选择 |
| Ctrl+C | 取消当前操作 |

最终上传确认页集中显示数量、体积和排除统计，按 `D` 查看项目、会话及排除原因等明细，按 `Enter` 返回确认。明细支持终端滚动查看和鼠标拖选复制。

会话列表中的“normal / abnormal”只描述轨迹是否观察到完成、错误或中断证据，不代表敏感信息检测结果。abnormal 会话仍可以选择和上传。

workspace 会根据目录情况显示为：

- `snapshot`：授权后读取符合规则的项目文件并生成快照。
- `path_only`：只记录 workspace 路径，不读取目录内容。

workspace 快照使用 `.tar.gz`（tar 归档加 gzip 压缩）后上传对象存储，可用 Linux、macOS 和 Windows 自带的归档工具解压。服务端为每个新任务固定 OSS 或 AWS S3 后端，CLI 不提供后端选择。轨迹和 workspace 都会在本机进行敏感信息检查。命中的文件不会上传，源文件也不会被修改。大文件通常只记录路径，具体排除原因会显示在确认页和结果页。

## 配置

### 本地数据目录

Trace Dock 默认把配置、设备 ID、任务状态、本地归档和完成回执保存在：

- Linux / macOS：`~/.trace-dock`
- Windows：`%LOCALAPPDATA%\trace-dock`

可以通过 `TRACE_DOCK_HOME` 改变位置：

```bash
TRACE_DOCK_HOME=/data/trace-dock trace-dock
```

任务中断后再次运行并通过同一身份验证，可以恢复未完成任务。成功任务的回执位于：

```text
$TRACE_DOCK_HOME/jobs/<JOB_ID>/receipt.json
```

回执和任务目录包含任务摘要与本地状态，不要把其中可能含有服务端对象路径的文件公开转发。

### 工具数据目录

通常不需要配置，Trace Dock 会读取默认目录：

- Codex：`~/.codex/sessions`
- Claude Code：`~/.claude/projects`
- Gemini：`~/.gemini/tmp`
- OpenCode：`~/.local/share/opencode`（旧 JSON 和 SQLite，支持桌面本地后端）
- OpenClaw：`~/.openclaw`（Gateway 的新 SQLite 和旧 JSONL）
- Pi：`~/.pi/agent/sessions`，以及 p2 UI 的 `~/.pi/p2/sessions`（支持 P2_DATA_DIR）

如果 agent 工具安装在其他磁盘、容器、WSL 或自定义目录中，请显式指定：

```bash
trace-dock --codex-home /data/codex
trace-dock --claude-home /data/claude/projects
```

也可以使用环境变量。优先级为命令行参数、`TRACE_DOCK_*_HOME`、`config.json`、工具原生环境变量和默认目录。参数可以填写工具数据根目录，也可以填写末级 `sessions` / `projects` 目录。

| 用途 | 命令行参数 | 环境变量 | 配置字段 |
| --- | --- | --- | --- |
| Codex 数据目录 | `--codex-home` | `TRACE_DOCK_CODEX_HOME` 或 `CODEX_HOME` | `codex_home` |
| Claude Code 数据目录 | `--claude-home` | `TRACE_DOCK_CLAUDE_HOME` 或 `CLAUDE_CONFIG_DIR` | `claude_home` |
| Gemini 数据目录 | `--gemini-home` | `TRACE_DOCK_GEMINI_HOME` 或 `GEMINI_CLI_HOME` | `gemini_home` |
| OpenCode 数据目录/数据库 | `--opencode-home` | `TRACE_DOCK_OPENCODE_HOME`、`OPENCODE_DB` 或 `XDG_DATA_HOME` | `opencode_home` |
| OpenClaw 状态目录 | `--openclaw-home` | `TRACE_DOCK_OPENCLAW_HOME` 或 `OPENCLAW_STATE_DIR` | `openclaw_home` |
| Pi agent 目录 | `--pi-home` | `TRACE_DOCK_PI_HOME`、`PI_CODING_AGENT_DIR` 或 `P2_DATA_DIR` | `pi_home` |
| Hermes Agent 数据目录 | `--hermes-home` | `TRACE_DOCK_HERMES_HOME` 或 `HERMES_HOME` | `hermes_home` |
| DeepSeek Harness 会话目录 | `--dsh-home` | `TRACE_DOCK_DSH_HOME` 或 `DSH_HOME` | `dsh_home` |
| ZCode 会话数据库 | `--zcode-home` | `TRACE_DOCK_ZCODE_HOME`、`ZCODE_SESSION_DB_PATH`、`ZCODE_SESSION_DB` 或 `ZCODE_STORAGE_DIR` | `zcode_home` |
| workspace 映射文件 | `--workspace-map` | `TRACE_DOCK_WORKSPACE_MAP` | `workspace_map` |

工具目录也可以指向包含多个嵌套 agent 数据目录的现有归档根目录。CLI 根据 JSON/JSONL 内容或 SQLite 表结构识别所选工具的已知会话格式，不要求目录叫 provider-home 或 projects；普通配置文件不会作为会话归档。原生目录继续支持原有格式和未知格式原文归档。

### 轨迹与本机 workspace

轨迹记录的 workspace 目录在本机不存在或路径不同时，可通过 `--workspace-map` 指定映射文件，告诉 CLI 如何把轨迹的 workspace 路径对应到本机其他目录。

映射文件为 JSON，包含一个 `mappings` 数组，每条记录用 `type` 字段区分格式，支持三种类型，可混用；字段为空时该条规则不生效。可选的 `tool` 字段限定规则只对指定工具生效，省略时对所有工具生效。`tool` 可选值：`codex`、`claude`、`gemini`、`opencode`、`openclaw`、`pi`、`hermes`、`dsh`、`zcode`、`custom`。

```json
{
  "mappings": [
    {
      "type": "session",
      "session_id": "550e8400-e29b-41d4-a716-446655440000",
      "local_path": "/home/user/projects/special-case"
    },
    {
      "type": "cwd-exact",
      "tool": "claude",
      "recorded_cwd": "/workspace/project-a",
      "local_path": "/home/user/projects/project-a"
    },
    {
      "type": "source-prefix",
      "tool": "codex",
      "source_prefix": "/mnt/jfs/inkstone/state/cli",
      "local_prefix": "/mnt/jfs/inkstone/outputs"
    }
  ]
}
```

匹配优先级（从高到低）：

1. `session` — 按 `session_id` 精确匹配，优先级最高；
2. `cwd-exact` — 按轨迹录制时的 cwd 完全匹配；
3. `source-prefix` — 按轨迹文件路径的前缀匹配；去掉前缀后取第一级子目录名，拼接到 `local_prefix`。例如轨迹文件在 `/mnt/jfs/inkstone/state/cli/project-a/a/b/session.jsonl`，去掉前缀后第一段是 `project-a`，映射结果为 `/mnt/jfs/inkstone/outputs/project-a`。

按列表顺序匹配，第一条命中即停止。都未命中则显示原始录制路径。

用法：

```bash
trace-dock --claude-home /data/agent-logs --workspace-map workspace-map.json
```

### config.json

配置文件位于 `$TRACE_DOCK_HOME/config.json`。只保存服务地址和本地目录，不保存 token：

```json
{
  "server_url": "https://collector.example.com",
  "codex_home": "/data/codex",
  "claude_home": "/data/claude",
  "workspace_map": "/home/user/.trace-dock/workspace-map.json"
}
```

所有工具目录字段都可以省略。`GEMINI_CLI_HOME` 指 home 父目录，Trace Dock 的 `gemini_home` 指 `.gemini` 数据根。OpenCode 的 `XDG_DATA_HOME` 指数据父目录。

桌面/IDE 使用本地 CLI、SDK 或 Gateway 标准会话存储时可直接采集。连接远端 OpenCode / OpenClaw 的桌面端需在后端机器采集；Gemini 网页和任意第三方私有桌面缓存不在此范围。版本差异、准确路径和官方依据见多工具轨迹格式与兼容性。

## 使用示例

### 直接运行会进入交互式流程

```bash
trace-dock
```

启动后按提示输入邀请代码，选择相应工具，在会话列表中用 ↑ / ↓ 移动、空格勾选，最后按 Enter 确认。

### 指定另一份 Codex 数据

```bash
trace-dock --codex-home /mnt/shared/codex
```

如果传入的是 Codex 数据根目录，工具会自动查找其中的 `sessions`；也可以直接传入 `/mnt/shared/codex/sessions`。

### 将 Trace Dock 数据放到指定位置

```bash
TRACE_DOCK_HOME=/data/trace-dock trace-dock
```

这样配置文件、任务状态和回执都会保存到 `/data/trace-dock`。

### 调整上传并发

上传大文件默认使用 6 个 OSS 分片并发。网络延迟较高或带宽较大时可以临时调整，允许范围为 1–16：

```bash
TRACE_DOCK_UPLOAD_PARALLEL=10 trace-dock
```

并发越高，占用的内存和 OSS 连接越多；如果本地 gzip 压缩或服务端限速已经是瓶颈，提高该值不会继续加速。

上传页按最近约 5 秒本次传输的数据计算速度和剩余时间。恢复的分片和已存在的对象会计入总进度，不计入本次网速。

## 常用命令

```bash
trace-dock --help      # 用法说明
trace-dock --version   # 查看工具版本号
```

卸载 npm 安装：

```bash
# npm 安装：先清理 Trace Dock 本地数据，再移除 npm 包
trace-dock uninstall --data
npm uninstall -g @pjlab/trace-dock
```

`trace-dock uninstall --data` 会在两次确认后删除 Trace Dock 的本地配置、设备 ID、任务和归档，但保留 npm 管理的 CLI。它不会删除 workspace、源代码、服务端数据或 OSS 对象。

## 常见问题

1. **提示“需要交互终端”？** 采集需要身份确认和上传确认，不能在没有 TTY 的后台管道中运行。请在终端、Windows Terminal 或支持交互输入的 SSH 会话中启动。
2. **没有发现会话？** 确认当前终端用户能读取会话目录，并用相应的 `--<tool>-home` 指向实际落盘目录。桌面客户端、另一用户、另一 WSL 环境和容器中的数据不会自动出现在当前用户的默认目录。
3. **上传中断了？** 重新运行 `trace-dock`，通过同一身份验证后选择恢复未完成任务。已完成的本地归档会复用，不会因为恢复而自动发现新的会话。
4. **网页端数据如何迁移？** 网页端可以把数据迁移下来，放到本地的一个目录，工具选择时，选择 custom agent 然后指定这个目录的路径。

## Ps: 存量轨迹数据产物

```text
trajectory/participant_id=<participant-id>/dt=<date>/job=<job-id>/
├── manifest.json
│   # 当前 Job 的总索引，含所选会话、artifact 对象键和校验摘要
├── exclusions.jsonl
│   # 当前 Job 的所有排除项，每行记录 path、reason 及可选的 session/workspace ID
├── sessions/
│   └── <tool>/
│       └── <session-id>/
│           └── trajectory.jsonl
│               # 此会话通过本机密钥扫描后的轨迹正文
└── workspaces/
    └── <workspace-artifact-id>/
        ├── workspace.tar.gz
        │   # 该 workspace 的一次确定性快照
        └── large-files.jsonl
            # 该快照中出列的大文件清单，每行仅有 relative_path、remote_path
```

### manifest.json 字段说明

（原页面在本节标题后结束，未给出更多字段内容。）
