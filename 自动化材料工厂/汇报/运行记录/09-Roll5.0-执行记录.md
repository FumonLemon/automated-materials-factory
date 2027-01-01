---
tags: [Roll, 执行记录, 自动化材料工厂]
created: 2027-01-01
status: 完成（28/29 PASS + 1 DROP；已上传 Trace Dock/pj-trajs）
---

# Roll5.0 执行记录

关联：[[plan5.0]] · [[任务清单5.0]] · [[Roll5.0-任务表]]

## 总览

| 领域 | 自动化任务 | PASS | DROP | 平均轮数 |
|---|---:|---:|---:|---:|
| 材料 | 9 | 9 | 0 | 7.78 |
| 化工 | 10 | 10 | 0 | 7.30 |
| 医疗 | 10 | 9 | 1 | 7.33 |
| **合计** | **29** | **28** | **1** | **7.46** |

- **自动化可用 28/29**：达到最低目标 27（材料 ≥9、化工 ≥9、医疗 ≥9），未达冲刺目标 29；材料 9/9 全过。
- 加 3 条人工交互题（`mat_vitrimer_can_2026`、`chem2_luminophores_2023`、`med2_synbiotic_sepsis_rct`）后，总新增可用 **31/32**：达到最低 30，距总目标 32 差 1。
- 唯一 DROP：医疗 `hiv_lung_balf_proteome`（重试后阶段首条 870 字 > 800 硬上限，未再二次重试；旧 run 保留）。
- 旧 15 条最终合格题包未重跑、未替换；**未上传 Trace Dock、未同步 `pj-trajs`**。

## 阶段 0：审批、冻结与 Roll 清单（完成）

- 用户 2027-01-01 指令“开始执行计划”，据此批准 plan5.0 的 29 条自动化 Roll 题包；3 条人工交互题排除。
- 29 条逐条 `review-decide approve`，推进至 `factory/tasks/`，`not_for_upload=false`；`validate-task` 29/29 PASS；`factory/tasks/` 共 44 个题包（原 15 + 新 29）。
- 提示词冻结：`b3e716f` + `7090295`；`min_stage_turns=2`、首条上限 800、后续上限 1200；72 测试通过。
- 提交：`c483442 feat: approve and promote 29 automated Roll5 tasks`。

## 阶段 1：Pilot Roll（完成，GO）

| 领域 | task_id | run_id | 轮数 | 每阶段轮数 | 首条字数 | 后续字数 | validate | 结论 |
|---|---|---|---:|---|---|---|---|---|
| 材料 | `lis_pouch_aging_temperature_impedance` | `20270101-2252-lis_pouch_aging_temperature_impedance` | 8 | 3/3/2 | 567/683/651 | 538/495/667/479/575 | PASS | PASS |
| 化工 | `mos2_her_ph_exfoliation` | `20270101-2253-mos2_her_ph_exfoliation` | 7 | 2/2/3 | 623/701/679 | 630/939/757/450 | PASS | PASS |
| 医疗 | `amd_oct_fluid_visual_prognosis` | `20270101-2303-amd_oct_fluid_visual_prognosis`（重试） | 7 | 2/2/3 | 510/525/615 | 434/436/501/326 | PASS | PASS |

- 医疗首跑 `20270101-2254-amd_oct_fluid_visual_prognosis`：6 轮、每阶段 2/2/2、字数 575–716、对话质量达标；唯一失败为 `sensitive_scan: email in docs/README.rtf`。来源是公开任务包自带源文档中的作者邮箱，不是 agent 生成。
- 根因修复：扫描全部 29 条任务包，发现两处源文档邮箱：`amd_oct_fluid_visual_prognosis/stages/3/public/docs/README.rtf`、`haynes230_lpbf_hip_tradeoff/stages/1/public/data/originals/README - Data and Analysis.txt`；已在任务包和 forge 候选中脱敏为 `[redacted-email]`，其余任务无敏感项。
- 三条 pilot 均达到新提示词口径：6–9 轮、每阶段 ≥2 轮、首条 ≤800 字、后续 ≤1200 字、后续引用具体数值/文件自然追问；Go。

## 阶段 2：全量并行 Roll（完成）

- 3 个域监督子智能体完成剩余 26 条：材料 8、化工 9、医疗 9；每域 3 批、`--workers 2 --max-turns 12 --no-sync`，错峰启动，全系统并发 ≤6。
- 29/29 均有候选 run（pilot 3 + 全量 26）；无跨域/重复；3 条人工交互题未进入自动化批次。
- 初检 23/29 validate PASS；6 条失败（材料 2、化工 1、医疗 3）。

## 阶段 3：自动校验与 QA 审计（完成）

- QA 审计结论：**23 PASS / 6 RETRY / 0 DROP**。
- 质量指标（QA 审计旧 29 条 + 本轮复验）：
  - 每阶段至少 2 轮，且均有结果依赖的追问/质疑/验证；无空泛输入、无相邻重复；
  - 旧 29 条跨 run 用户消息最高相似度 0.221–0.256，≥0.90 配对 0；无答案泄漏、无真实敏感信息；
  - 失败项多为交付物命名/证据格式与 validator 口径冲突、`.venv` 扫描噪音、以及 800 字首条上限过紧。
- QA 发现 3 类代码/口径问题，已根因修复（commit `ce9f4e7`，75 tests OK）：
  1. 校验器只认 `submission/report.md` 和 CSV 证据，而题包声明的是 `stageN_report.md`/`report_stageN.md`、JSON 或脚本结果；改为接受任务声明的 report 命名及 CSV/JSON 证据。
  2. 校验器把 workspace 内 `.venv` 依赖文件计入 sensitive/leak 扫描；改为跳过 `.venv`/`venv`/`__pycache__`/`.git`/`node_modules`。
  3. `parse_scientist_output` 遇到畸形 JSON（含 `"action":`）会降级成 ASK，导致 hiv 阶段 2 的 ADVANCE 丢失；改为视为协议错误重试。
- 修复后复验现有 29 条：**26/29 PASS**（材料 9/9、化工 9/10、医疗 8/10）；仅余 3 条需重试。

## 阶段 4：失败处理与重试（完成，1 DROP）

| task_id | 旧 run/失败原因 | 新 run | 结果 |
|---|---|---|---|
| `chem2_co2rr_feni_chain_branching` | `20270101-2310-...` failed：首条 813>800 字 | `20270102-0029-chem2_co2rr_feni_chain_branching` | 7 轮，每阶段 2/2/3，首条 541/681/746，后续 585/698/627/644，**PASS** |
| `med2_pet_radiomics_nsclc` | `20270101-2346-...` failed：首条 847>800 + `.venv` 噪音 | `20270102-0040-med2_pet_radiomics_nsclc` | 7 轮，每阶段 2/3/2，首条 612/711/728，后续 703/666/542/558，**PASS** |
| `hiv_lung_balf_proteome` | `20270101-2339-...` done/stage2：畸形 JSON ADVANCE 丢失 + 外部数据 + `.venv` 噪音 | `20270102-0030-hiv_lung_balf_proteome` | 2 轮后 failed：首条 870>800 字；按每任务 1 次重试上限不再重试，**DROP** |

- 另保留中断残留 run：`20270102-0030-med2_pet_radiomics_nsclc`（subagent 前台超时被终止，status=running，未被采用）。
- 材料 9/9 全过，无缺口；化工补回 co2rr 后 10/10；医疗 pet 补回后 9/10、hiv DROP。
- 未提升 800 字首条上限（用户此前确认的口径）；如要将 29/29 补齐，建议另行确认把首条硬上限调到 900 后只重跑 hiv 一次；本轮不静默修改。

## 最终可用指标（28 条 PASS）

- 轮数：6 轮 3 条、7 轮 16 条、8 轮 3 条、9 轮 5 条、10 轮 1 条；平均 **7.46 轮**（旧 15 条基线平均 4.27 轮）。
- 84 个阶段：每阶段 2 轮 46 个、3 轮 35 个、4 轮 3 个；无 1 轮阶段。
- 209 条科学家用户消息：阶段首条最少 452、最多 799 字（≤800）；后续中位 579、最大 942 字（≤1200）。
- 文本相似度：run 内最高 0.176；跨 run 最高 0.256；≥0.90 配对 **0**。
- 28 条可用 run 均 `status=done`、`stop_reason=stop`、`stage=3`、validate 全过；报告/证据/代码齐全。

## 阶段 5：收尾与边界（完成；2027-01-02 追加上传）

- `Roll5.0-任务表.md` 已更新：29 条自动化状态（28 PASS / 1 DROP）与 3 条人工交互排除项。
- `任务清单5.0.md` 已勾选并写入证据；`qa_roll5/*.md` 为 QA 只读审计记录。
- **2027-01-02 按用户指令上传 28 条可用轨迹到 Trace Dock（3 个新 job，不替换旧 job）：**
  - 材料：`662c294a7b57368685461f438ff80df9`（9 workspaces / 9 sessions / 38 objects / 15.81 MiB）
  - 化工：`4be1562450efbb021bb7f808680f4745`（10 / 10 / 42 / 15.55 MiB）
  - 医疗：`2dc57e57c2fb308f58daa63316300fe0`（9 / 9 / 38 / 14.77 MiB）
  - 全部 `completed · crc64_verified`，排除 0、异常 0；唯一 DROP `hiv_lung_balf_proteome` 未上传。
- `pj-trajs` 已按领域拆成 3 个归档目录并 push：`materials/2027-01/zzq-20270102-9workspaces-9sessions`（`17ea88b`）、`chemistry/2027-01/zzq-20270102-10workspaces-10sessions`（`8146327`）、`medicine/2027-01/zzq-20270102-9workspaces-9sessions`（`4a2f8ca`）；manifest SHA-256 全部校验通过，无 receipt/服务端路径。
- 回执记录：`汇报/运行记录/上传回执-2027-01-02.md`；主仓库同步 push 到 `origin/main`。
- DROP 的 hiv 仍不计入可用清单，除非用户批准调整首条上限后重跑并验证通过。
