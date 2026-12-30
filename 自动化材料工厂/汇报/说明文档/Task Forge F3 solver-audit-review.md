# Task Forge F3：Solver 试做、独立审计与正式评审

日期：2026-12-30  
对象：`ti64_lpbf_2022` 候选题包（S0 选中数据源 → F1 纸面构建 → F3 验证）

## 实际执行

### 1. Solver probe（红队模拟考生）

- 独立 session：`local-29f231f6aeda3dd96b0e3891c86b8225e242ed5e56bd0a45a0bb46af0dce873c`
- 隔离工作区：`forge/ti64_lpbf_2022/solver_probe/scratch`（只复制 `task.md` + 阶段 1/2 goal 与 public 数据；**无 reference/acceptance**）。
- 2 轮：阶段 1 完成发现（42 组、UTS 848.6–1113.0、set 41 最高/set 38 最低、V/LED 相关）；阶段 2 加入孔隙后自行算得 Avizo 孔隙 vs UTS r=-0.748、Archimedes r=-0.905、高/低孔隙组差 70.8 MPa，并指出孔隙不是全部（偏相关后 UTS–延伸率 r 仍 0.70），需要阶段 3 晶粒数据才能区分。
- 报告提出真实歧义/捷径：阶段 1 文件名 `turn1_report.md` vs `report.md` 不一致；Archimedes SD 恒定异常；缺失 7 组为整块实验设计；不能只看 41/38 就断言。
- 结论：阶段 1/2 可交互完成；总题不能一轮答完，阶段 3 新数据确实必要。报告已写入 `solver_probe/report.md`。

### 2. 独立证据审计（Auditor）

- session：`local-56b571b1f37ad2dabaf7e523aff3c206da3fd2bd2f86be891b0ff6c6c84b3ffc`
- 写独立脚本 `verification/verify_reference.py` / `audit_verify.py`，输出 `verify_output.json`；`audit_report.json`：`result=pass`，**34 项 checked_values 全部 matched**（42 组、各范围、极值、相关系数、匹配对照、原始重复行数等）。
- 发现 1 个 minor 文档不一致：`README_stage3.md` 写每 set 8–10 个压痕，实际 set 11/21/33 为 7 个（总数 390 正确）；已修正 README。
- 审计局限：审计时 Zenodo API 403/429，许可仅凭 provenance/source_card 与 xlsx 内文字核对；未重算图像/zip 内部；因果解释只是统计支持。

### 3. 正式三角色评审（`factory forge-review`）

- 评审：`reviews/ti64_lpbf_psp/20261230-2110-ti64_lpbf_psp-r1/`
- 总分 **86.67**；角色：学科专家 **68.75**、协作设计 **96.25**、证据审计 **95.0** → **REVISE**（任一角色 <75，即使总分≥85 也不能进人工复审）。
- 主要发现（REVISE 原因）：
  - **major（学科专家/审计）**：`linear_energy_density_j_mm` 列名/单位错误——数值实际为 P/V（V 取 m/s），即 **J/m**，标成 J/mm 放大 1000 倍（set 38 真实 0.1875 J/mm，不是 187.5）；需要修正列名/数据说明并重算相关表述。
  - minor：竞争假设（prior-beta 晶粒范围窄且 sd 大）检验力不足；匹配组同时有 LED 差异；7 组缺失非随机；Archimedes SD 恒定口径可疑；acceptance 提前泄露了 set 41/38 与匹配对；四张拉伸子表被称为“4 种 specimen type”不准确；摘要均值与原始重复在个别 set 不一致未说明。
- 候选原始 `task.json` 仍保持 `not_for_upload: true`；送审副本 `review_input/` 仅把该标记翻成 false；`approved_for_roll` 为 **false**，未人工 approve，未进入 `factory/tasks/`。
- 候选未通过（REVISE）；按 plan3.0 每候选最多 1 次正式评审，本轮不自动重审；修订项已记录为下一轮输入。

## 结论

F3 链路跑通：候选题包能进入既有三角色评审并严格按门槛被拦下；审计脚本/报告与 Solver 报告均为真实产物。`ti64_lpbf_2022` 候选当前不可入 Roll，需先修正单位错误与竞争假设设计后重新进入下一轮。
