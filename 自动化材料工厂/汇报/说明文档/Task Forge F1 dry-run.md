# Task Forge F1 纸面 dry-run

日期：2026-12-30  
数据源：`ti64_lpbf_2022`（Zenodo 6587905 + Additive Manufacturing 2022，CC-BY-4.0）  
产物目录：`factory/forge/ti64_lpbf_2022/`（运行区，不提交 git）

## 产物

- `source_card.md`：论文/数据 DOI、许可、绑定关系、文件 SHA-256、数据字典、派生说明。
- `evidence_ledger.md` + `evidence/analyze.py`：42 组工艺参数；35 组孔隙；关键范围与相关性（Avizo 孔隙率 vs UTS r=-0.748；晶粒 vs UTS r=+0.173；匹配对照 set 41 vs 37、36 vs 38）。
- `candidate_questions.md`：4 个候选角度（C1 孔隙 vs 晶粒、C2 工艺窗口、C3 硬度预测、C4 速度-孔隙非单调），初筛选 C1。
- `task_candidate/`：完整三阶段候选题包，`validate-task` **PASS**；`precheck_task` 仅剩 `not_for_upload` 一项（符合候选未入库状态）。
- `design_rationale.md`：为何选 C1、放弃其他候选、三阶段信息释放与已知局限。

## 纸面复盘

### 有效、保留

1. `source_card` + `evidence_ledger` 必须先于出题：没有真实数字，Architect 很容易写出泛泛题面。
2. 候选问题 3–5 个足够；C1 的三阶段天然对应“工艺+力学 → 加孔隙/粗糙度 → 加晶粒+原始重复”，数据释放自然。
3. “同晶粒不同孔隙”的匹配对照（42 组全表）让最终决策阶段有真实证据，而不是只算相关系数。
4. 候选题包沿用现有 `tasks/` 结构，`validate-task` 直接 PASS；不污染题库。

### 发现的问题 / 修剪

1. **`not_for_upload` 与 `factory review` 前置门的冲突**：候选题包按 plan 要求 `not_for_upload: true`，但现有 review `precheck_task` 会拒绝该标记。F3 送审时需增加“候选送审副本”（仅送审目录翻成 false，原候选保留 true），或给 review 增加显式 candidate 模式；不能直接把 drafts/smoke 放行。
2. **原始 xlsx 需要解析器**：系统 Python 没有 openpyxl，本次用 stdlib 解析；F2 runner 应允许角色写/运行自己的解析脚本，或携带最小 xlsx 读取 helper。
3. **候选问题不必 5 个**：4 个已足够，最终只构建 1 个；F2 运行时不需强求全部候选都进构建。
4. **Editor Agent 暂不需要**：程序 + 人工已经能完成初筛与汇总；保持 4 角色 + Source Radar。

## 结论

F1 纸面 dry-run 通过。建议进入 F2 最小 Runner；F2 先在第二个数据源（`mg_zn_y_2024`）走真实角色会话，同时保留 `ti64_lpbf_2022` 作为 F3 端到端候选/评审对象。
