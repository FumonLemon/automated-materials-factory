# 手工 Workspace 模板（人工 lane）

复制整个 `manual_workspace/` 到独立目录作为你的工作区，然后按下面的约定交付。

## 目录约定

```text
<workspace>/
├── data/                     # 原始数据（只放可公开/已核对许可的数据）
├── analysis.py               # 可复现代码（或 scripts/ 下）
├── evidence/*.csv            # 证据表（汇总数值、统计结果）
└── submission/report.md      # 最终报告（引用数据文件与数值）
```

## 质量检查点（对应质量评估说明）

- 至少一条真实用户输入触发的交互达到 60 分；多条有效交互平均 ≥80 可标优秀；
- 用户输入要说清目标、数据、方法/约束或验收标准，并根据结果追问/质疑/纠偏；避免“继续/好的/谢谢”；
- 工具调用、证据表、代码和报告能互相对得上；报告引用实际数值；
- 不重复堆相似输入；敏感信息（密钥/token/邮箱/手机号）不进入产物；
- 上传前按 `materials/03_TraceDock数据上传工具操作指南.md` 自查。

## 上传流程（Trace Dock）

参考完整指南：`/Users/lemonfumo/vibe/sci-agent-traj/materials/03_TraceDock数据上传工具操作指南.md`

1. 安装：`npm install -g @pjlab/trace-dock`（Node ≥18，不要加 `--omit=optional`）；
2. 申请 Token：https://47.116.163.225/ 邮箱登录后申请（Token 不要写入仓库/聊天）；
3. 在终端运行 `trace-dock --hermes-home ~/.hermes`，进入交互式终端；
4. 输入 Token → 选择 Hermes Agent → 选择会话（`/` 搜索 workspace 路径，空格勾选，`D` 看详情）；
5. 确认 workspace 为 `snapshot`（不是 `path_only`），检查排除项为 0 或已解释；
6. 最终确认页核对数量/体积，按 Enter 上传；成功后回执在 `~/.trace-dock/jobs/<JOB_ID>/receipt.json`，不要公开转发。
