# Task Forge 原型评估

日期：2026-12-30

## 对比样本

| 方式 / 数据源 | 候选数 | 结构校验 | 独立审计 | 正式评审 | 关键结果 |
| --- | ---: | --- | --- | --- | --- |
| 手工 pilot（al2618 ×3） | — | PASS | 已人工整理 | 90.42 HUMAN_REVIEW / 76.25 REVISE / 80.83 REVISE | 质量高但需要人工找数据、抽表、写题 |
| `draft-task` 基线（draft-al2618） | 1 | PASS | 无 | precheck 拒绝（PLACEHOLDER/许可/not_for_upload） | 只是文本草稿，不能直接做题 |
| Task Forge · Ti64（`ti64_lpbf_2022`，S0→F3） | 4（选 1 构建） | PASS | **pass（34/34 matched）** | **86.67 REVISE**（68.75/96.25/95） | 真实数据、可复算；评审抓到 LED 单位 major 错误（J/m 标成 J/mm） |
| Task Forge · Mg-Zn-Y（`mg_zn_y_2024`，S0→F2） | 5（选 1 构建） | PASS | 未跑（F2 止步） | 未跑 | Analyst/Architect 约 127s 产出三阶段真实题包；含 XRD 峰面积对照 |

## 指标观察

- **候选产出**：每数据源 4–5 个候选角度（≥3 目标达成）；每源只构建 1 个，避免多候选烧 token。
- **结构完成**：2/2 候选题包 `validate-task` PASS；无 `PLACEHOLDER`；原始数据真实且可用脚本复算。
- **审计**：Ti64 34 项 checked_values 全部 matched；发现 1 个 minor README 不一致（已修）。
- **Solver**：Ti64 2 轮试做完成，报告明确指出阶段 3 晶粒数据必要、阶段 1 文件名有歧义、Archimedes SD 异常；未读取 reference。
- **正式评审**：Ti64 总分 86.67 但学科专家 68.75 < 75 → 严格拦截为 REVISE；证明“总分高但单角色低也不行”；候选未入库、`approved_for_roll=false`。
- **成本/耗时**：Analyst ~41s、Architect ~86s；Solver 2 轮 ~102s；Auditor ~43s；三角色评审 ~1–2min；单源可控制在几分钟级别。

## 角色/产物复盘

- **有效**：`source_card` + `evidence_ledger`（没有账本 Architect 会写空泛题）；Solver 隔离试做（能发现题面歧义/阶段依赖）；独立 Auditor（会自己写脚本、发现细节不一致）；三角色评审（发现单位错误这种隐藏 major）；`forge_manifest` 断点与错误追踪。
- **冗余/暂不需要**：Editor Agent——程序+人工已能初筛和汇总；`candidate_questions` 5 个偏多，3–4 个足够；`source_scorecard` 可以简化进 `source_card`（原型阶段保留以便对比）。
- **待改进**：
  1. Ti64 候选需修正 LED 单位（J/m vs J/mm）与竞争假设设计（prior-beta 晶粒范围窄）后重新进入评审；本轮不自动重审（每候选 1 次正式评审预算）。
  2. `mg_zn_y_2024` 候选尚未跑 F3 Solver/Auditor/Review；F4 预算内保留，下一轮优先补。
  3. Source Radar 目前是元数据+人工/程序评分短名单，尚非全自动语义筛选；3 个 shortlist 质量可用，但样本少，不能宣称通用召回率。
  4. 候选题包在评审前用 `not_for_upload:true`，送审复制时仅副本翻 false；该约定应写进后续接口文档，避免误把候选当正式题包。

## 下一阶段决定

**决定：保留 4 角色 + Source Radar 原型，继续小规模人工选源（Source Radar 提供 3–5 个短名单）+ Task Forge；暂不做全自动采集/无人干预生产，暂不增加 Editor Agent。**

理由：流程已经能产出真实可复算题包并触发真实评审，但 Ti64 候选题包仍被评审拦下（单位与设计问题）、Mg 候选未走完 F3；在扩大到自动采集前，应先完成 Ti64 修订复审 + Mg F3 以及 2–3 个数据源的稳定率评估。
