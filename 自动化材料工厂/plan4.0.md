---
tags: [项目计划, 自动化材料工厂, 题包冲刺, Roll]
status: 待确认
created: 2026-12-31
---

# 自动化材料工厂 4.0 — 今日题包冲刺与并行 Roll 计划

关联：[[plan3.0]] · [[任务清单3.0]] · [[代码框架功能总览]] · [[流水线工序（人话版）]]

> 本文件只制定计划，先不生成题包、不运行 Forge、不 Roll、不上传。确认后再按阶段执行。

## 0. 今天的目标

在本地生成 **材料、化工（仓库称 `chemistry`）、医疗（仓库称 `medicine`）各 3–5 条通过测评的题包**，再对通过题包 Roll，产出可上传的 workspace + session 轨迹。

| 领域 | 最低目标 | 正常目标 | 冲刺目标 |
|---|---:|---:|---:|
| 材料 | 3 | 4 | 5 |
| 化工 | 3 | 4 | 5 |
| 医疗 | 3 | 4 | 5 |
| **合计** | **9** | **12** | **15** |

Roll 目标：每个通过并获批的题包先产出一条候选轨迹；最低 9 条，正常 12 条，冲刺 15 条。若题包数量已达标且时间有余，再对高价值题包补第二轮 Roll，但先保证题目多样性，不靠重复题凑数。

## 1. 当前本地基线

### 已有题包

`factory/tasks/` 当前有 5 个目录：

| 题包 | 状态 |
|---|---|
| `al2618_hardness` | 已评审 `HUMAN_REVIEW`，总分 90.42，可进入人工确认 |
| `al2618_repeatability` | 已评审 `REVISE`，总分 76.25 |
| `al2618_hightemp` | 已评审 `REVISE`，总分 80.83 |
| `_smoke` | 冒烟题，`not_for_upload=true`，不可作为正式交付 |
| `draft-al2618` | 草稿，`not_for_upload=true`，不可作为正式交付 |

### Forge 候选题包

`factory/forge/` 下已有两个材料候选题源：

| 题源 | 状态 |
|---|---|
| `ti64_lpbf_2022` | `task_candidate` 已通过 `validate-task`；审计 34/34 pass；正式评审 `REVISE` 86.67，学科专家 68.75，主要问题是线能量密度单位 J/m 写成 J/mm |
| `mg_zn_y_2024` | 已到 Architect，`task_candidate` 已通过 `validate-task`；尚未跑 Solver、Auditor、正式评审 |

### 当前缺口

- 材料有可利用底子，但只有 1 条达到 `HUMAN_REVIEW`，另外 2 条需要修，2 条 Forge 候选需要补评审。
- 化工、医疗本地还没有题包、数据源或 Forge 目录，需要从 Source Radar 开始。
- 今天的瓶颈不是写题面，而是：**找得到合格题源、过得了三阶段验收、经得起独立评审、Roll 后对话质量够高**。

## 2. 口径：什么叫“通过测评”和“可上传”

### 通过测评

延续现有 `review_rubric.json`，不临时降低门槛：

- `validate-task` PASS；
- 三角色独立评审完成，无 blocker；
- 总分 ≥85；
- 三个角色得分均 ≥75；
- 评审结论为 `HUMAN_REVIEW`；
- 之后由用户明确 `approve`，才视为“可进入 Roll”。

> 自动评审达到 `HUMAN_REVIEW` 只是“通过测评”；**人工确认前不把 `approved_for_roll` 置为 true，不把 `not_for_upload` 改成 false**。`approved_for_roll` 仍由人工确认环节控制。

### 可上传轨迹

Roll 之后、上传之前逐条检查：

- `factory validate <run_id>` PASS；
- workspace 有真实分析脚本、证据文件、最终交付物；
- 对话回放有具体目标、数据、方法、约束、验收标准，能基于中间结果追问、纠偏或验证；
- 不出现只有“继续”“好的”“谢谢”的空泛有效输入；
- 无 `private/reference.md` 泄漏、无敏感信息、无密码/Token/服务端路径；
- 重复或高度相似输入按质量评估规则降权或剔除；
- Trace Dock dry-run 为 `snapshot`，排除项为 0；
- 上传前仍需用户确认。

## 3. 分阶段计划

### 阶段 0：确认与冻结（现在）

- 确认本计划；
- 确认“通过测评”按 `HUMAN_REVIEW` 门槛理解，最终 Roll 需要人工 approve；
- 确认医疗领域只使用公开、去标识化、许可清楚的聚合/科研数据，不使用患者隐私数据；
- 冻结本轮不在核心框架上做大改，只修阻塞执行的 bug 和题包内容。

**产出**：确认后的执行清单。  
**不做**：不启动子智能体、不查新题源、不跑 Forge。

### 阶段 1：三领域并行找题源（Source Radar）

使用 3 个 scout 子智能体并行，每个领域一个，互不写同一个目录。

#### 材料

不重新从零铺开，优先盘活已有资产：

- `al2618_hardness`：保留，等人工 approve；
- `al2618_repeatability`、`al2618_hightemp`：先检查评审意见，修 major/minor 后复审；
- `ti64_lpbf_2022`：修单位错误（J/m 与 J/mm）和竞争假设设计后送复审；
- `mg_zn_y_2024`：补齐 Solver → Auditor → 正式评审；
- 若上述不足 5 条，或者需要分散风险，再由材料 scout 补 1–2 个新题源。

#### 化工 / 化学

- 由 scout 找 6–8 个“研究论文 + 绑定公开数据集”候选，按 Source Radar 硬门槛筛；
- 优先方向：反应动力学/催化、谱学、电化学、热化学、流变/聚合物、吸附/分离等有条件和重复测量的数据；
- 目标产出 4–5 个可 build 的题源短名单，另留 2–3 个备份。

#### 医疗

- 由 scout 找 6–8 个公开、去标识化、许可清楚的“论文 + 数据集”候选；
- 只考虑科研数据/聚合数据/公开影像或信号数据，不碰需要申请或含个人隐私的患者级数据；
- 优先方向：公开生物医学检测、剂量-反应、临床检验/生理信号、医学影像特征、流行病学聚合数据等，要求可做三阶段分析而非只有一条统计结论；
- 目标产出 4–5 个可 build 题源 + 2–3 个备份。

**每个题源 scout 必须交付**：

```text
factory/forge/<source_id>/
├── source_data/          # 下载的数据与 readme/数据字典
├── source_card.md        # 论文、DOI、数据 DOI、许可、绑定关系
├── evidence_ledger.md    # 数据事实、字段、可复核计算
└── candidate_questions.md # 3–5 个候选问题，标明推荐顺序
```

**阶段验收**：每领域至少 4 个硬门槛全过的题源；不合格的题源只记录淘汰原因，不硬凑。

### 阶段 2：并行 Forge 建题包

按领域拆给 builder 子智能体，每个 builder 只写自己负责的 `factory/forge/<source_id>/`，不碰 `factory/tasks/`、不碰核心代码、不提交 Git。

#### 2A. 新材料题源（化工/医疗 + 材料补源）

对每个选中题源依次执行：

1. Analyst：`candidate_questions.md`、`design_rationale.md`、`evidence_ledger.md`；
2. Architect：生成 `task_candidate/`（`task.md`、`task.json`、三阶段 `goal.md` 和 `public/` 数据、`private/reference.md`、`acceptance.md`、`provenance.md`）；
3. `validate-task`；
4. Solver probe：隔离工作区试做，检查阶段依赖和任务可完成性；
5. Auditor：独立重算参考答案并写 `verification/audit_report.json`，blocker 即失败；
6. 修复通过后送 `forge-review`。

每个题源先只推 **1 个主候选**，避免一个题源产生多个高度相似题；如果主候选被否且时间允许，再启用该题源的第 2 个候选。

#### 2B. 材料已有题包（并行修）

- `al2618_repeatability`：按评审报告修 major/minor，重新 `review`；
- `al2618_hightemp`：同上；
- `ti64_lpbf_2022`：修单位、竞争假设和任何 minor，重新 `forge-review`；
- `mg_zn_y_2024`：补 Solver → Auditor → `forge-review`；
- `al2618_hardness`：记录评审结果，等人工确认，不重复造题。

**阶段验收**：每领域至少 3 个、目标 4–5 个候选题包达到 `HUMAN_REVIEW`；所有候选都有 `validate-task` PASS、审计报告、正式 review_id。

### 阶段 3：评审收口与人工批准

- 汇总每领域候选题包的 review_id、总分、三组分数、blocker/major/minor 列表；
- 对 `REVISE` 的题包只修影响 gate 的问题，再做复审；不超过配置的修订循环上限；
- 把通过 `HUMAN_REVIEW` 的题包列表交给用户确认；
- 用户明确批准后，才把它们推进正式 `factory/tasks/` 并允许 Roll；
- 未获批题包保持候选状态，不进入 Roll。

**阶段验收**：形成一张“领域 × task_id × review_id × 总分 × 是否人工批准 × 是否可 Roll”的清单。

### 阶段 4：并行 Roll 可上传轨迹

对已获人工批准的题包执行：

```bash
bin/factory batch <task_id_1> <task_id_2> ... --workers 2 --max-turns 10
```

执行规则：

- 优先每领域先跑 1 条，保证 3 个领域都覆盖；
- 用 `factory validate` 校验每个 run；
- 用 `factory report` 和 `factory replay` 检查对话与交付物；
- 对失败、过短、空泛或缺少交付物的 run，先分析原因，必要时 `retry` 一次；
- 如果某个题包 Roll 质量不达标，不把低质量 retry 凑进可上传清单；
- 所有可用 run 记录 run_id、任务、session id、验证结果。

**阶段验收**：最低 9 条、目标 12–15 条可上传候选轨迹。每条都能对应到一个通过测评并获批的题包。

### 阶段 5：上传前检查与归档（可选收尾）

- 对所有可上传 run 做 Trace Dock dry-run：
  - 模式应为 `snapshot`；
  - 排除项为 0；
  - workspace 清单与轨迹对应；
- 先给用户看可上传清单与 dry-run 结果；
- 用户确认后再实际上传 Trace Dock；
- 提醒并完成 Obsidian 汇报与 git 提交；如用户要求同步 `pj-trajs`，再按仓库规则归档到 `materials` / `chemistry` / `medicine`。

**默认边界**：本计划把“生成可上传轨迹”作为阶段 4 的产出；阶段 5 的实际上传、云端归档必须等用户单独确认，不在无人确认时自动做。

## 4. 子智能体并行方案

### 角色分配

| 阶段 | 子智能体数量 | 职责 | 写入范围 |
|---|---:|---|---|
| 找题源 | 3（材料/化工/医疗各 1） | Source Radar、下载数据、写来源卡、给短名单 | 各自领域的 `factory/forge/<source_id>/` |
| 建题包 | 3–6（每领域 1–2 个） | Analyst/Architect/Solver/Auditor/评审前修复 | 各自负责的 `factory/forge/<source_id>/` |
| 评审修复 | 按需 1 个/题包 | 读 review 报告，修题包再复审 | 对应 `factory/forge/<source_id>/` 或指定 `factory/tasks/<task_id>/` |
| 汇总与 Git | 1（父代理） | 决策、合并、人工批准关口、Git commit、Obsidian 汇报 | 共享文件和仓库 |

### 并行边界

- 子智能体**不执行 `git add/commit/push`**，由父代理统一提交，避免并发冲突；
- 子智能体**不上传 Trace Dock**，不接触 Token；
- 子智能体**不改核心代码、不改 prompts、不改 config**；如需修 runner bug，先报告给父代理，由父代理单独小改并 commit；
- 同一 `source_id`、同一 `task_id`、同一 review 目录不能被两个子智能体同时写；
- 默认最多同时 3 个 builder；如果 API 稳定且每个领域有 2 个独立题源，再扩到 6 个，避免限流和评审排队；
- 子智能体返回必须带**真实文件路径、命令结果、validate/review 结果、未解决问题**；没有文件证据的“完成”不算完成。

## 5. 优先级与降级顺序

如果在今天的时间窗口内无法全部完成，按以下顺序降级，不降低质量门槛：

1. 先保住材料 3 条（已有基础，最省时间）；
2. 再保化工 3 条、医疗 3 条；
3. 再把每领域从 3 条冲 4 条、5 条；
4. 最后再考虑第二轮 Roll 和实际上传；
5. 如果某领域找不到 3 个合格题源，如实报告差几条，不用低质量题或未过评审的题凑数。

## 6. 验收总表

| 项目 | 最低完成 | 正常完成 | 冲刺完成 |
|---|---|---|---|
| 材料通过测评 | 3 | 4 | 5 |
| 化工通过测评 | 3 | 4 | 5 |
| 医疗通过测评 | 3 | 4 | 5 |
| 通过测评合计 | 9 | 12 | 15 |
| 人工批准可 Roll | 9 | 12 | 15 |
| 可上传候选轨迹 | 9 | 12 | 15 |
| 每领域至少一条 Roll | 3/3 领域 | 3/3 领域 | 3/3 领域 |

## 7. 需要用户确认的口径

1. “通过测评”是否按 `HUMAN_REVIEW`（总分 ≥85、三个角色均 ≥75、无 blocker）算？
2. 是否同意对通过测评的题包**先汇总清单，再由你统一 approve**，然后才 Roll？
3. 化工领域是否按仓库的 `chemistry` 口径执行，医疗领域是否坚持只用公开、去标识化、开放许可数据？
4. 今天的时间不足时，是否接受“先保每领域 3 条，再冲 4–5 条”的降级顺序？

确认后，我从阶段 1 开始启动 3 个 scout 子智能体；现在只完成计划，不启动执行。
