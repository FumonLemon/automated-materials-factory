# M4.3 Trace Dock dry-run（真实 run）

日期：2026-12-29

- 目标 run：`20261229-2006-_smoke`
- 搜索关键字：`2006-_smoke/workspace`（注意：不要只搜 run id，会同时命中 `control/scientist_view` 的科学家会话）
- 操作：Token → 确认本人 → Hermes Agent → 选择部分 → 搜索并选中 1 条 workspace 为 `.../runs/20261229-2006-_smoke/workspace` 的会话 → 授权采集 → 到最终确认页 → Ctrl+C 退出（未上传）
- 最终确认页结果：
  - 主会话轨迹：上传 1 / 已选 1 份
  - Workspace：上传 1 份（按目录去重），policy=`snapshot`
  - 预计总量：**561.9 KiB**（轨迹 541.3 KiB · workspace 12.9 KiB · 清单 7.6 KiB）
  - 文件排除：敏感信息 0 项 · 大文件 0 项 · 其他 0 项
- 观察：run 的科学家会话（cwd=control/scientist_view）也会出现在 Hermes 会话列表中；真实上传时只选 cwd=workspace 的 researcher 会话。
- 结论：session 可见、workspace `snapshot`、无排除项；**未上传**。
