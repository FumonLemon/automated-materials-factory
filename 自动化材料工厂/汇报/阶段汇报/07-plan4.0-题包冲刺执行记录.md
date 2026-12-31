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
- 材料补源（1.5）未启用：现有 5 条材料候选修复后全部达到准合格，已足够覆盖目标。

### 阶段 1 复核结果

| 领域 | source_id | 论文 / 数据 | 许可 | 硬门槛 | 状态 |
|---|---|---|---|---|---|
| 材料 | `al2618_hardness` | Zenodo 6787085 / Data in Brief 2023 | CC-BY-4.0 | 既有 | 准合格 90.42 |
| 材料 | `al2618_repeatability` | Zenodo 6787085 / Data in Brief 2023 | CC-BY-4.0 | 既有 | 准合格 88.75（r5） |
| 材料 | `al2618_hightemp` | Zenodo 6787085 / Data in Brief 2023 | CC-BY-4.0 | 既有 | 准合格 94.58（r3） |
| 材料 | `ti64_lpbf_2022` | Zenodo 6587905 / Additive Manufacturing 2022 | CC-BY-4.0 | 既有 | 准合格 95.42（r3） |
| 材料 | `mg_zn_y_2024` | Zenodo 12720516 / J. Magnesium Alloys 2024 | CC-BY-4.0 | 既有 | 准合格 96.67（r3） |
| 化工 | `chem_uio66_pfas_2024` | 10.1002/adma.202413120 / Zenodo 12634526 | CC-BY-4.0 | PASS / 93 | 构建中 |
| 化工 | `chem_eis_warburg_2024` | 10.1149/1945-7111/ad5707 / Zenodo 10497522 | CC-BY-4.0 | PASS / 88 | 构建中 |
| 化工 | `chem_merocyanine_thermo_2023` | 10.1002/chem.202300359 / Zenodo 7799082 | CC-BY-4.0 | PASS / 91 | 构建中 |
| 化工 | `chem_rde_oer_2024` | 10.1021/acscatal.4c05447 / Zenodo 16792846 | CC-BY-4.0 | PASS / 92 | 构建中 |
| 化工 | `chem_pim_mb_2018` | 10.1098/rsos.200741 / Dryad 10.5061/dryad.n2z34tmtq | CC0 | PASS / 83 | 构建中 |
| 医疗 | `med_exnoac_txa_2021` | 10.1371/journal.pmed.1003601 / Zenodo 4621031 | CC-BY-4.0 | PASS（来源卡） | 构建中 |
| 医疗 | `med_tomobreast_rt_2022` | 10.3390/cancers14246241 / Zenodo 5919956 | CC-BY-4.0 | PASS（来源卡） | 构建中 |
| 医疗 | `med_hypertension_children_2022` | 10.3389/fped.2022.877431 / Zenodo 6875087 | CC-BY-4.0 | PASS（来源卡） | 构建中 |
| 医疗 | `med_altitude_neocytolysis_2022` | 10.1111/apha.13647 / Zenodo 5832507 | CC-BY-4.0 | PASS（来源卡） | 构建中 |
| 医疗 | `med_hsd1_biomarker_2023` | 10.1111/bph.16251 / Zenodo 8403032 | CC-BY-4.0 | PASS（来源卡） | 构建中 |

## 阶段 2：材料修复与 Forge 构建（进行中）

- 材料 5 条全部达到 `HUMAN_REVIEW`（无 blocker、无 major gate 问题），待人工审批：
  - `al2618_hardness`：90.42（既有）
  - `al2618_repeatability`：88.75，`20261231-2133-al2618_repeatability-r5`
  - `al2618_hightemp`：94.58，`20261231-2131-al2618_hightemp-r3`
  - `ti64_lpbf_2022`：95.42，`20261231-2141-ti64_lpbf_psp-r3`
  - `mg_zn_y_2024`：96.67，`20261231-2143-mg_zn_y_rs_xrd-r3`
- 注意：`mg` 的 r1 评审曾怀疑 I-T4/RSHP-T6 标签互换，修复 agent 逐列复算确认原始数值正确，未按错误意见反转；已在题包中加入逐谱复算表与列顺序声明。
- 化工 5 源、医疗 5 源已由 4 个并行 builder 送 Forge；全部 10 个候选达到 `HUMAN_REVIEW`。

## 阶段 3：评审收口（完成，等待人工审批）

- 每个领域 5 条准合格，共 **15 条**；全部 `validate-task` PASS、无 blocker、总分 ≥85、三角色 ≥75、`HUMAN_REVIEW`；无 `not_for_upload` 改动，未复制到正式题库，未 Roll。
- 化工两条残余 major 的收口：
  - `uio66_os_coating_capacity_selectivity`：按 r5 `20261231-2253-...-r5` 收口 91.25（93.75 / 95.0 / 85.0）；修复 PFPA 链长 C3、链长 6 点口径、最大 qe 单重复/组均值口径、缺失派生脚本引用、答案泄漏；0 blocker。
  - `merocyanine_dimer_three_path`：按 r4 `20261231-2247-...-r4` 收口 98.75（100 / 96.25 / 100）；修复验收高浓度 K 区间与参考不一致；0 major/0 blocker。
- 审批简报已更新：`汇报/题包审批/题包审批列表.md`，含 15 张内容卡（题目、来源许可、研究问题、三阶段、参考结论、验收、评审意见、人工决定栏）。
- 当前最终合格 15 条（用户 2026-12-31 全部批准）；15 条已复制到 `factory/tasks/` 并设置 `not_for_upload=false`；开始阶段 4 Roll。

## 阶段 4：Roll（进行中）

- 15 条获批题包全部进入 Roll 队列；拟用 `bin/factory batch <15 task_ids> --workers 2 --max-turns 10`，优先保证材料/化工/医疗覆盖。
- Roll 结果回来后逐条 `validate`、`report`、`replay` 检查，低质量或空泛运行不纳入可上传清单；未上传 Trace Dock。
- Roll 批次 `20261231-2258-batch` 已结束：15/15 done，0 failed，平均 4.27 turns，跨 run 相似消息对 0；先用 workers=2 并发（未重启改并发）。初次 12/15 校验通过，3 个 FAIL 均为 `phone_cn` 正则误匹配小数值；已修复 validator 并重跑，15/15 PASS。
- 已对 15 个 run 生成 `运行报告.md` 与 `对话回放.md`，保存于 `汇报/运行记录/<run_id>/`；下一步做最终可上传候选清单与人工质量确认（未上传 Trace Dock）。

## 阶段 5：上传与归档（完成）

- 用户确认不替换旧版 3 条，上传新 12 条。
- Trace Dock Job `5196edecf502b974ce4565df3e6a10c8`：12/12 sessions、12/12 workspaces，`completed`、`crc64_verified`、50 个校验对象、0 排除。
- 已按仓库领域约定拆分同步到 `pj-trajs` 并 push：`935dd8b`（材料 2、化工 5、医疗 5）。
