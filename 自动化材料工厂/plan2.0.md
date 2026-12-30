---
tags: [项目计划, 自动化材料工厂, 三角色评审, Rubric]
status: 待确认
created: 2026-12-30
---

# 自动化材料工厂 2.0 — 三角色专家评审流水线计划

关联：[[碎碎念1.0]] · [[plan1.0]] · [[任务清单2.0]] · [[汇报/说明文档/选题机器人与评审机制说明]]

## 0. 这一版只做什么

把 **“题包进入题库前的专家会审”** 做成可重复执行的流水线：

```text
候选题包（已整理好、有真实数据）
        ↓
程序前置检查（结构 / 占位符 / 泄漏 / 许可字段）
        ↓
三个独立评审角色各自打分（独立会话、互不可见）
        ↓
程序汇总得分 → 重新出题 / 修改后复审 / 人工复审
        ↓
人工抽检并明确批准 → 入库（可进入 Roll）
```

**明确不在本计划范围内**（按 12 月 30 日讨论暂时搁置）：

- 自动采集论文和数据、自动综合选题、自动生成真实题包——这部分不确定性太高，先不强行流程化；
- 不升级现在的 `draft-task` 选题机器人，它继续只是草稿生成器；
- 不把“生成器自检/自评”当成正式评审分；生成器内部怎么自检可以另议；
- 不改动已经跑通的 Roll、校验、上传流水线，只新增评审模块。通过评审的题包后续再接 Roll 门禁。

## 1. 起点与现有资产

- 评审对象是一个已经齐备的题包 `factory/tasks/<task_id>/`：
  `task.md`、三阶段 `stages/{1,2,3}/goal.md` + `public/`、`private/reference.md`、`acceptance.md`、`provenance.md`、`task.json`。
- 现有 3 个真实 pilot `al2618_hardness`、`al2618_repeatability`、`al2618_hightemp` 可作为第一批评审/校准样本。
- `_smoke`（合成数据）和 `draft-al2618`（占位数据、`not_for_upload: true`）保留为负样本，用来验证程序前置门能拦住它们。
- 可复用：`taskpack.validate_task()`、`hermes_agents._run_hermes()` 的独立 Hermes 会话调用、`validator.py` 的敏感信息/泄漏检查思路、Obsidian `汇报/` 的同步约定。
- 评审器产生的 Hermes 会话是**内部质检会话**，不是要上传的科研轨迹；只保存 session id 供审计。

## 2. 三个评审角色

角色来自 PPT 第 7 页，但把职责拆成可打分的 rubric：

| 角色 id | 关注点 | 核心问题 | 读取权限 |
| --- | --- | --- | --- |
| `domain_expert` 学科专家 | 研究假设、量纲、单位、对照条件、科学合理性 | 这道题在学科上站得住吗？参考答案的结论有没有超出现有数据支持？ | 完整题包副本，只读、无终端 |
| `collab_designer` 科研协作设计专家 | 新证据能否改变下一轮研究、三阶段递进、可交互性 | 每一阶段的新资料是否真的改变下一步决策？题目是否可被科研 Agent 通过交互完成？ | 完整题包副本，只读、无终端 |
| `evidence_auditor` 证据审计专家 | 回查原始数据、用代码核实参考答案、来源与许可 | 参考答案里的数字、趋势、行号、条件能不能从公开数据独立复现？有没有编造？ | 完整题包副本只读 + 自己的可写审计目录（可运行代码） |

程序负责的客观检查不算第四个角色，放在评审前后两端：`validate_task`、`PLACEHOLDER` 检查、`not_for_upload` 拦截、答案泄漏检查、provenance/许可字段检查、跨题包相似度检查（后期可加）。

## 3. Rubric 初稿

### 3.1 计分规则

每个 rubric 条目由评审者打 **0–4 分**：

- 0：缺失或严重错误
- 1：勉强有，但不可靠
- 2：基本合格，有明显缺口
- 3：良好，仅少量小问题
- 4：优秀，有充分证据

每个角色内按权重折算成百分制：

```text
role_score = Σ(条目权重 × 条目得分 / 4)
total = 三个 role_score 的等权平均
```

默认三个角色等权；条目和权重放在 `factory/review_rubric.json`，方便用真实样本校准后调整，不把权重写死在提示词里。

### 3.2 各角色条目（初稿，权重大致按 PPT 关注点分配）

**学科专家（100）**

| 条目 | 权重 | 看什么 |
| --- | ---: | --- |
| 研究假设的科学合理性 | 25 | 问题是否是真实、可证伪的科研问题，是否有明显学科错误 |
| 量纲、单位与条件 | 25 | 温度/时间/浓度/硬度等单位与量纲正确，条件描述完整 |
| 对照与可比性 | 25 | 试样状态、热历史、测量指标是否可比较，对照条件是否明确 |
| 数据与结论一致性 | 25 | 参考答案的结论是否被题包中真实数据支持，是否夸大了外推范围 |

**科研协作设计专家（100）**

| 条目 | 权重 | 看什么 |
| --- | ---: | --- |
| 三阶段递进 | 20 | 探索 → 假设 → 验证/决策是否自然递进，不是同一问题换参数重复三遍 |
| 新证据能改变下一步 | 25 | 每阶段新增资料是否让研究者有理由追问、纠偏或改变假设（PPT 原话） |
| 可交互完成性 | 20 | 科研 Agent 是否能用现有数据和工具在有限轮次内产出交付物 |
| 验收条件可检查性 | 20 | `acceptance.md` 是否能对应报告、代码、证据表、具体数值和引用 |
| 题目区分度 | 15 | 与已有题包的差异是否足够，避免只换参数的重复题 |

**证据审计专家（100）**

| 条目 | 权重 | 看什么 |
| --- | ---: | --- |
| 参考答案数值可复现 | 30 | 用独立代码从公开数据重算，关键数字/趋势/行数是否对得上 |
| 引用可追溯 | 25 | 每个关键引用能否对应到具体文件、行、试样/条件 |
| 数据完整性 | 20 | 行数、单位、缺测处理、重复值、条件筛选是否与 provenance 一致 |
| 来源与许可 | 15 | DOI/URL/版本/许可是否明确，是否满足 CC-BY 等要求 |
| 不确定性与局限 | 10 | 参考答案是否说明了数据不足、无法区分的假设和所需补充证据 |

### 3.3 硬失败项（blocker）

以下任何一项出现，**不得进入人工复审**，由程序或评审者记入 `critical_issues`：

| blocker | 处理 |
| --- | --- |
| 公开数据仍是 `PLACEHOLDER`/占位文件 | 直接拒绝送审 |
| `task.json` 的 `not_for_upload: true`（`_smoke`/草稿） | 直接拒绝送审 |
| 公开资料中出现参考答案/答案 marker | 直接拒绝送审 |
| provenance 缺失或许可为“许可待核对” | 不得通过，至少需要修改来源记录 |
| 证据审计无法复现参考答案关键数值 | 至少 `REVISE`；若属于编造/无数据支持，按 `REGENERATE` |
| 评审输出无法解析、评审会话异常 | 整轮 `ERROR`，不得默认通过 |

### 3.4 决定门槛（对应 PPT 第 7 页）

```text
总分 < 70                                      → REGENERATE（重新出题）
总分 ≥ 70 且（总分 < 85 或任一角色 < 75）        → REVISE（修改后复审）
总分 ≥ 85 且三个角色都 ≥ 75 且无 blocker         → HUMAN_REVIEW（人工复审）
存在 blocker                                    → 至少 REVISE；严重者 REGENERATE
```

边界按 70/85/75 精确执行；以上是初始口径，校准阶段可用真实样本微调，但修改任何门槛都要在计划/任务清单里留记录。

## 4. 独立性与防“监守自盗”

- **生成与评审分离**：评审器只接收最终题包内容，不接收生成过程、生成器提示词、生成器自评或草稿对话。
- **三角色彼此独立**：每个角色一个全新的 Hermes 会话、独立提示词、并行执行，互不看到对方分数；汇总在程序里做，不让某个评审模型看到其他角色答案后再“综合打分”。
- **盲审**：隐藏题包是谁生成的、上一轮得了多少分；修改后的复审也重新起三个全新会话，不沿用上一轮。
- **模型可切换**：在 `config.json` 增加 `reviewers.<role>.{provider,model}`；先用当前 `deepseek/deepseek-flash` 跑通，后续可把某个角色换到不同模型/provider 降低同源自偏好。默认配置和实际使用了什么模型都写进评审 manifest。
- **证据审计不靠嘴**：`evidence_auditor` 必须有可写审计目录，允许写并运行验证脚本；输出里附上检查的值、命令/脚本路径和结果；它使用的题包副本只读，不能改任务包。
- **人工最后把关**：`HUMAN_REVIEW` 只是“可以交给人看”，不是“自动入库”。只有人工明确 `approve` 才写 `approved_for_roll`；人工 `revise` 进入下一轮，人工 `reject` 关闭。

## 5. 流程与数据契约

### 5.1 单轮流程

```text
review <task_id>
  1. 程序前置检查（validate_task + placeholder/not_for_upload/leak/provenance）
     └─ 失败 → 记录 review 状态 PRE_REJECT，不调用评审模型
  2. 把题包复制到 review_workspaces/<review_id>/<role>/pack（只读）
  3. 并行启动三个评审会话（独立 Hermes session，各自写入 roles/<role>.json）
  4. 解析 JSON；失败重试 1 次；仍失败 → ERROR
  5. 程序聚合：算 role_score、total、blocker、decision；生成 report.md
  6. 写入 manifest.json；同步 Obsidian 汇报
```

### 5.2 评审输出 JSON（每个角色）

```json
{
  "role": "domain_expert",
  "scores": [
    {
      "id": "hypothesis",
      "name": "研究假设的科学合理性",
      "weight": 25,
      "score": 3,
      "reason": "……",
      "evidence": ["task.md#研究问题", "private/reference.md#阶段 2"]
    }
  ],
  "role_score": 75,
  "critical_issues": [
    {"severity": "blocker|major|minor", "issue": "……", "evidence": "……", "suggested_fix": "……"}
  ],
  "verdict": "pass|revise|reject",
  "summary": "……"
}
```

`evidence_auditor` 另加 `verification` 字段：`checked_values`（对照值/重算值）、`scripts`（审计脚本路径）、`limitations`。评审输出一律只写 JSON 到指定目录，失败不覆盖文件。

### 5.3 目录与文件

```text
factory/
├── review.py                  # 前置检查、三角色调用、聚合、报告
├── review_rubric.json         # 三角色条目、权重、门槛（可校准）
├── prompts/
│   ├── review_domain.md
│   ├── review_design.md
│   └── review_audit.md
├── reviews/<task_id>/<review_id>/
│   ├── manifest.json          # task_id、轮次、模型、session ids、分数、决定、人工决定
│   ├── verdict.json           # 聚合结果（机器读）
│   ├── report.md              # 人类可读评审报告
│   ├── roles/{domain_expert,collab_designer,evidence_auditor}.json
│   └── logs/*.log
└── review_workspaces/<review_id>/
    ├── <role>/pack/           # 送审题包副本（只读）
    └── audit/                 # 证据审计可写：验证脚本、输出
```

`review_id` 建议格式：`YYYYMMDD-HHMM-<task_id>-r<round>`。`review/` 与 `review_workspaces/` 属于运行产物，加入 `.gitignore`（与 `runs/` 一样）；结论报告同步到 Obsidian `汇报/评审记录/`。

### 5.4 CLI

```bash
bin/factory review <task_id>                         # 跑一轮三角色评审
bin/factory review-show <review_id>                  # 看分数、blocker、证据
bin/factory review-decide <review_id> \
    --decision approve|revise|reject --note "人工意见"
```

人工决定写入 manifest；`approve` 后才写 `approved_for_roll: true`（后续 Roll 入口可据此加门禁）。需要 `review-history <task_id>` 时再补，v1 先直接看目录。

## 6. 分阶段实施（Phase R0–R4）

按“先纯程序、再真实模型、最后校准”的顺序，避免一开始就把不可验证的模型输出接进主流程。

### R0：确认口径与冻结契约（0.5 天）

- 确认 rubric 条目/权重、三个门槛、blocker 列表、人工审批方式。
- 写 `factory/review_rubric.json`（纯配置），不调用任何模型。
- **验收**：你确认或修改本计划；rubric JSON 能被程序加载；不改动现有 Roll/任务包。

### R1：程序前置门 + 汇总器 + 数据结构（1 天，纯程序）

- 实现 `review.py` 的：前置检查、rubric 加载、三角色 JSON 解析、加权计算、决定表、报告生成。
- 用 fake 评审结果写单测：
  - `69.9 → REGENERATE`；`70 → REVISE`；`84.9 → REVISE`；`85 且三角色 ≥75 → HUMAN_REVIEW`；
  - 任一角色 `<75`（即使总分 ≥85）→ `REVISE`；
  - blocker 覆盖分数，不允许 `HUMAN_REVIEW`；
  - 缺角色/坏 JSON/超时 → `ERROR`，不默认通过；
  - `_smoke`、`draft-al2618` 被前置检查拒绝；`al2618_*` 通过前置检查。
- **验收**：`python3 -m unittest discover -s tests` 全通过；不调用 LLM 即可跑完整“假评审”流程。

### R2：三个独立评审提示词 + Hermes 会话执行（1–2 天）

- 写三个 review prompt（角色 + rubric + 只输出 JSON 的要求），用 `review_workspaces` 里的只读副本作为输入。
- 接入真实 Hermes：每角色独立 session，隐藏生成过程；证据审计拿到可写 `audit/` 并能跑验证脚本；解析失败重试一次后置 `ERROR`。
- 记录每个角色的 session id、模型、耗时、原始输出到 `reviews/.../manifest.json`。
- **验收**：对 `al2618_hardness` 跑通一轮真实三角色评审（3 个不同 session id），生成 `report.md`、`verdict.json`、三份 `roles/*.json`；`draft-al2618` 在调用模型前被拒绝；审计角色留下的验证脚本可重跑。

### R3：复审轮次 + 人工决定 + Obsidian 同步（1 天）

- 支持修改题包后 `round+1` 复审：新 review_id、新三角色会话、盲审不继承上一轮分数；保留历史。
- `review-decide` 记录人工决定和 note；`approve` 才写 `approved_for_roll`。
- `report.md` 同步到 `汇报/评审记录/<date>-<task>-<review_id>.md`，包含分数表、blocker、分歧点、证据审计核对结果、人工决定。
- **验收**：用 fake/真实流程走通 `REVISE → 修改 → 新轮次 → HUMAN_REVIEW → approve`；不 approve 时状态不会变成可 Roll。

### R4：三个 pilot + 负样本校准（0.5–1 天）

- 对三个 `al2618_*` 跑评审；把结果与你的人工判断对照，检查是否存在：
  - 三个角色分数都虚高/趋同；
  - 证据审计发现参考答案不可复现但没有触发 blocker；
  - 设计专家没有区分“同一数据不同切法”的同源题。
- 调整 rubric 措辞/权重（记录变更），必要时换一个评审模型；不为了通过而改门槛。
- **验收**：得到一份“评审器 vs 人工判断”对照报告；至少一个负样本（如 `draft-al2618` 或故意改坏参考答案的副本）被正确拒绝；确认下一步是否接入 Roll 门禁。

## 7. 测试与证据

- 纯程序单测放 `factory/tests/test_review.py`，阈值边界、blocker、解析失败、前置拒绝必须覆盖。
- 真实评审证据：`reviews/<task_id>/<review_id>/`（manifest、roles JSON、报告、审计脚本/session id），汇总报告同步 Obsidian。
- 不把评审器内部 Hermes 会话上传 Trace Dock；只有后续题包通过评审并进入 Roll 产生的科研轨迹才上传。

## 8. 风险与待确认

1. **Rubric 权重和门槛**：当前数值是初稿；需要你用 3 个 pilot 校准后再定稿。
2. **同源自偏好**：先在同模型下靠独立会话/盲审/证据审计降低；若你希望正式评审必须用不同模型，R0 确认可用 provider。
3. **证据审计权限**：审计角色需要终端/代码执行；如果只给文件工具，它无法“用代码核对”。计划是给可写审计目录但题包只读，是否接受？
4. **修改复审由谁改**：本计划只负责“改完再评”；修改者是人工还是后续生成智能体另行决定。
5. **Roll 门禁强度**：先记录 `approved_for_roll`，是否让 `factory run` 强制要求评审通过，等 R3 后再决定（避免影响当前 pilot）。
6. **题包生成自动化**：明确暂缓，等评审器稳定后再讨论“采集 → 选题 → 生成”工具链。

**下一步**：你确认本计划后，我先落 `任务清单2.0`（把 R0–R4 拆成可勾选验收项），再从 R1 的纯程序部分开始实现。
