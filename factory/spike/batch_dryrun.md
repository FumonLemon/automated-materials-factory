# M7.5 Trace Dock dry-run（3 个真实 run）

日期：2026-12-29

对 batch `20261229-2133-batch` 的 3 个 run 逐一运行 Trace Dock（Keychain Token，交互终端），搜索 `.../workspace`，走到最终确认页后 Ctrl+C 取消，未上传。

| task | run_id | policy | 预计总量 | 轨迹 / workspace | 排除项 |
| --- | --- | --- | --- | --- | --- |
| al2618_hardness | 20261229-2133-al2618_hardness | snapshot | 363.5 KiB | 343.2 / 12.6 KiB | 0 / 0 / 0 |
| al2618_repeatability | 20261229-2133-al2618_repeatability | snapshot | 760.1 KiB | 727.3 / 25.0 KiB | 0 / 0 / 0 |
| al2618_hightemp | 20261229-2136-al2618_hightemp | snapshot | 414.7 KiB | 393.5 / 13.5 KiB | 0 / 0 / 0 |

注：用 `run_id/workspace` 作为搜索词，避免命中 `control/scientist_view` 的科学家会话。
