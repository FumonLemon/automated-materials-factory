# Task Forge F2 最小 Runner

日期：2026-12-30

## 实现

- `forge_runner.py`：`init_source` 建目录与 `forge_manifest.json`（可断点续跑、不覆盖已有产物）；`run_role` 以独立 Hermes session 运行角色，记录 query/stdout/stderr/session_id/耗时；失败时 manifest 置 `failed`、不默认成功。
- 角色提示词：`prompts/forge_analyst.md`、`prompts/forge_architect.md`。
- CLI：`bin/factory forge <source_id> [--roles analyst,architect] [--init-only] [--timeout N]`。
- 单测：`tests/test_forge.py` 覆盖 init/resume、fake runner 成功记录 session、缺产物失败、空源拒绝。

## 真实运行（第二数据源 `mg_zn_y_2024`）

- Analyst（session `local-176e1c1f...`）：写 `evidence/analyze.py` + `evidence_ledger.md`；识别 6 条件、Table 1–5、XRD/Figure 7 数据覆盖、编码损坏与缺失、DRX/晶粒/力学/腐蚀关系。
- Architect（session `local-f6db6324...`）：写 `candidate_questions.md`、`design_rationale.md` 和 `task_candidate/`（Mg-0.4Zn-1Y 快速凝固优势三阶段题包，含阶段数据 CSV、参考答案、验收、来源）。
- `validate-task forge/mg_zn_y_2024/task_candidate`：**PASS**；`not_for_upload` 保持 true。
- 运行日志/产物留在 `factory/forge/mg_zn_y_2024/`（gitignore）。

## 发现与修复

- Analyst 首次把 `evidence_ledger.md` 写到 `evidence/` 子目录，runner 失败并记录 `missing evidence_ledger.md`；已让 runner 识别并归一到根路径，重跑成功（保留失败教训）。
- F2.2 的 Solver/Auditor 角色在 F3 实现并验收；F2 目前完成 Analyst→Architect 顺序与状态追踪。
