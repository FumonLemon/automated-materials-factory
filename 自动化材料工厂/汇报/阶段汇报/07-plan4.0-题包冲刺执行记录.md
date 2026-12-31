---
tags: [执行记录, 题包冲刺, 自动化材料工厂]
created: 2026-12-31
---

# plan4.0 题包冲刺执行记录

关联：[[plan4.0]] · [[任务清单4.0]] · [[题包审批列表]]

> 只执行到“准合格题包”收口，等待用户审批；不进入 Roll、不上传。

## 阶段 0：确认与冻结（完成）

- 口径：最终合格 = `validate-task` PASS + 无 blocker + 总分 ≥85 + 三角色均 ≥75 + `HUMAN_REVIEW` + 用户明确 approve；`HUMAN_REVIEW` 仅为准合格。
- 领域：化工按 `chemistry`；医疗仅用公开、去标识化、许可清楚的科研/聚合数据，不使用需申请或含患者隐私的数据。
- 降级：先保证每领域 3 条，再冲 4–5 条；不足如实报缺口，不降门槛。通过测评的题包先更新 Obsidian 审批简报，等用户统一审批；未批准不 Roll、不上传。
- 基线冻结（2026-12-31）：
  - `factory/tasks/` 3 个：`al2618_hardness`（HUMAN_REVIEW 90.42），`al2618_repeatability`（REVISE 76.25），`al2618_hightemp`（REVISE 80.83）。
  - `factory/forge/` 2 个：`ti64_lpbf_2022/task_candidate`（REVISE 86.67），`mg_zn_y_2024/task_candidate`（REVISE 79.17）。
  - 草稿 `draft-al2618`、冒烟 `_smoke` 已从 `factory/tasks/` 删除。
  - 当前准合格 1 条（`al2618_hardness`），最终合格 0 条。

## 阶段 1：并行 Source Radar（进行中）

- 已启动子智能体：
  - 化工 scout：查找 4–5 个论文 + 绑定开放数据集，写 `factory/forge/chem_*` 来源卡/证据账/候选问题。
  - 医疗 scout：查找 4–5 个公开去标识化论文 + 绑定数据集，写 `factory/forge/med_*`。
  - 材料修题：`al2618_repeatability`、`al2618_hightemp` 按评审报告修复并复审。
  - 材料/Forge 修题：`ti64_lpbf_2022`、`mg_zn_y_2024` 修复并复审。
- 材料补源（1.5）在现有 5 条修后仍不足时启动。
