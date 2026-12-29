# M1.5 Go / No-Go

| 验证项 | 结果 | 结论 |
| --- | --- | --- |
| 1.1 Hermes 非交互多轮 + 原生 session | `spike/hermes_resume.log`：同一 session id，第二轮记得第一轮，user 消息 2 条 | **PASS** |
| 1.2 Trace Dock 发现 Hermes 会话 | 登录后选择 Hermes Agent，发现 14 个主会话；搜索 `resume_ws` 命中 1 条，`snapshot` / `normal`；未上传 | **PASS** |
| 1.3 科学家只读工具 | `-t file` + 只读目录（0555/0444）；读文件成功，写文件被 OS 拒绝且无落盘；无 terminal 工具 | **PASS**（写工具存在但被权限拒绝） |
| 1.4 workspace 路径/policy | 实测 `resume_ws` policy=`snapshot` | **PASS** |

## 结论

**采用 Hermes 原生会话方案继续。** 多轮同 session、原生会话落盘、只读工具边界、Trace Dock 识别与 snapshot 判定均已验证；无阻塞项，进入 M3。

## 已知注意点

1. 科学家方案不是"无写工具"，而是 `-t file` 在只读目录上运行：写请求会被文件系统权限拒绝，实测无文件落盘；比提示词约束更硬。
2. Hermes session 落在 `~/.hermes/state.db`，Trace Dock 用 `--hermes-home ~/.hermes` 采集。
3. Trace Dock 列表中会话 ID 会显示为截断形式；用 workspace 路径/轨迹大小定位。
4. 真实 researcher 的 persona 注入与多轮封装放到 M3.4；M2 只用 fake 后端测试框架。
