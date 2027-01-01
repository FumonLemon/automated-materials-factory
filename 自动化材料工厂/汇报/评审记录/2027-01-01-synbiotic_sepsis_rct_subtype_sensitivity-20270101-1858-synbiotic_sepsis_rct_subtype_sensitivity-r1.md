# 题包评审报告：synbiotic_sepsis_rct_subtype_sensitivity / 20270101-1858-synbiotic_sepsis_rct_subtype_sensitivity-r1

- 轮次：r1 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:00:51+08:00 · 完成：2027-01-01T19:00:51+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 真实RCT二次分析设计合理、量纲和对照条件完整，主要数值与公开数据复算一致；仅最终判定中家庭分娩亚组表述与数据矛盾、死亡否定措辞偏强，属可修订的次要问题。 |
| 科研协作设计专家 | 96.25 | pass | 三阶段由真实 RCT 数据逐列释放，阶段间结论可被新证据实质改写（亚型差额33、失访不平衡与极端归因翻转、依从性/亚组无效应修饰），交付物可复算、验收以具体数值与文件级约束为主，仅有少量未覆盖锚点与口径歧义需小修。 |
| 证据审计专家 | 100.0 | pass | 参考答案中的全部关键数值、趋势与条件核对，经独立脚本基于公开 CSV 重算 216 项，其中 214 项精确匹配，其余 2 项属于舍入或字典键构造差异；来源、许可与数据完整性可核对，局限与不可判定项披露充分，仅有三处不影响结论的措辞/可复核性小问题。 |

- **总分：96.67 / 100**（三角色等权平均，最低角色 93.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题来自真实双盲安慰剂对照 RCT 的二次分析：复合终点由哪些脓毒症亚型驱动、死亡方向、依从性和失访能否解释疗效、亚组效应修饰是否成立。问题可证伪；题包要求提出竞争解释及预测，并明确无微生物组/免疫测量、无失访原因，不能证明机制。 | pack/task.md#研究背景; pack/stages/1/goal.md#任务5-6; pack/stages/2/goal.md#任务8; pack/private/reference.md#阶段1-阶段3 |
| 量纲、单位与条件 | 25 | 4 | 关键量纲完整：出生体重和生长体重单位为 g，胎龄为周，给药为每日1剂共7剂，随访60天，事件发生日龄为天，依从性为剂数/给药天数；报告口径明确了RR对数法95%CI、RD正态近似95%CI和Fisher检验，并标明百分比与RR精度。 | pack/task.md#研究背景; pack/stages/1/public/data/data_contract.md#列; pack/stages/2/public/data/data_contract.md#新增列; pack/stages/3/public/data/data_contract.md#新增列; pack/acceptance.md#验收条件 |
| 对照与可比性 | 25 | 4 | 对照条件明确：1:1随机、双盲、安慰剂对照，基线协变量按组比较并与论文主要终点对照；生长指标按组给出均值/SD/可用例数，说明wt60等缺失不平衡；依从性为随机化后变量、亚组为未校正分析、POP*不是per-protocol标记等可比性限制均有交代。 | pack/stages/1/goal.md#任务2-3; pack/stages/3/goal.md#任务2-7; pack/private/reference.md#阶段3; pack/stages/3/public/data/data_contract.md#已知限制 |
| 数据与结论一致性 | 25 | 3 | 主要数值、亚型加总、Bonferroni校正、失访极端归因和生长分析均可由公开CSV复算，且参考答案对死亡事件少、CULTPOS样本小和极端归因边界分析作了克制说明；但最终判定把“家庭分娩者更受益”列为被否定结论，与数据不符（家庭/ANM RR 0.794，95%CI 0.478–1.318，并不显著），前文实际显著亚组是B站；“死亡率降低被否定”在仅10例死亡时也略显绝对。 | pack/private/verify_output.json#stage1-primary; pack/private/verify_output.json#stage2-sepsis_partition; pack/private/verify_output.json#stage3-strata; pack/private/reference.md#阶段3-亚组与最终判定; pack/acceptance.md#阶段3必达数值 |

关键问题：
- [minor] 最终判定中“低出生体重/早产/家庭分娩者更受益”与亚组数据不一致：家庭/ANM分娩的RR为0.794（0.478–1.318），并非显著，实际单独显著的是B站（RR 0.292）。（证据：pack/private/reference.md#阶段3 亚组与最终判定；pack/private/verify_output.json#stage3-strata.home_anm；pack/acceptance.md#阶段3 必达数值；建议：将“家庭分娩更受益”改为“B站更受益”，或在最终判定中仅保留低出生体重、早产和B站，并注明均为未校正、事件少的探索性结果。）
- [minor] “死亡率降低”被列入“被削弱/否定”，但仅10例死亡，无法据此否定死亡率降低或确认安全性；该表述与同一文件“死亡安全性无法判定”存在张力。（证据：pack/private/reference.md#阶段2 DEATH 与阶段3 最终判定；pack/acceptance.md#阶段2必达数值；建议：将表述改为“无证据支持死亡率降低；因死亡事件仅10例，安全性无法判定”，避免把低功效结果写成已否定。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段围绕同一试验逐步增加数据列，并非只改阈值或换参数重跑。阶段1核对研究结构、基线分布与主要终点复算；阶段2拆解复合终点及其亚型，并做多重比较校正；阶段3在依从性、失访、子样本标记、亚组与生长数据上进行验证，并给出判定。阶段2依赖阶段1的组间设计，阶段3针对阶段2明确搁置的问题（依从性/失访归因、效应修饰）作答，符合探索→假设→验证的顺序。 | pack/stages/1/goal.md（任务1-4：结构核对、基线、主要终点复算、去重敏感性）; pack/stages/2/goal.md（任务1-8：复合终点分解、亚型、多重比较、绝对下降分解）; pack/stages/3/goal.md（任务1-8：依从性、失访敏感性、POP*、亚组、生长、最终判定）; pack/task.md（三阶段总述） |
| 新证据能改变下一步 | 25 | 4 | 每阶段的新增数据都会实质改变结论或假设。阶段2揭示 SEPSISB+SEPSISC=286≠SEPSIS=319，差额33例正是效应最强的 CULTPOS（RR 0.222），足以推翻“SEPSISB+SEPSISC 即全部脓毒症”的直观假设，并把机制讨论明确改为“一致不等于证明”；阶段3显示 LOSTFU 组间不平衡（129 vs 82, p≈0.0011）、依从性两层 RR 同为 0.603（交互 p≈0.998，否定“仅高依从性有效”假设）、POP* 并非 per-protocol 标记、极端归因下方向可翻转，这些结果都直接改写最终判定。 | pack/stages/2/goal.md（任务3：若不等请定位差额来源并解释为何不能把 SEPSISB+SEPSISC 当作全部脓毒症）; pack/private/reference.md 阶段2（55+231+33=319，差33例即 CULTPOS）; pack/private/reference.md 阶段3（失访 211，129 vs 82，p=0.00114；极端归因 RR 1.223 翻转/0.875 跨1）; pack/acceptance.md（阶段3必达数值：依从性分层 RR 0.603/0.603，交互 p≈0.998） |
| 可交互完成性 | 20 | 4 | 所有交付物均可由三个阶段 CSV 直接复算，所需方法（2×2、RR 对数CI、RD、Fisher、Bonferroni、log-RR 层间 z 检验、Welch 差值CI）都是标准统计操作，无需外部数据或实验。data_contract.md 给出列含义、DZ 编码规则与已知限制（GA 字符串、ALLCULT 三分类、缺失令牌），reference 与 verify_output 证明每项锚点数值都能由公开 CSV 复算，有限轮次内可完成三份报告、脚本与 ≥8 张证据表。唯一前提是执行环境能运行 Python 统计（Fisher 可用 math.comb 自实现）。 | pack/stages/3/public/data/data_contract.md（权重列缺失令牌 `.`/`NULL`/空字符串、POP* 语义说明）; pack/private/verify_reference.py（仅读 stages/*/public/data/*.csv 复算全部锚点）; pack/private/verify_output.json（stage1/2/3 全部数值锚点）; pack/acceptance.md（结构产物：3 份报告 + 脚本 + ≥8 张证据表） |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎逐项对应可检查项：明确的数值锚点（123/2,278 vs 206/2,278、RR 0.597 (0.481–0.741)、p≈2.4e-6 等）、方法口径（RR 对数法、RD 正态近似、Fisher、百分比 2 位、RR 3 位）、允许等价实现、文件级约束（只读公开 CSV / 各阶段可用列数 8/28/44 / 数据行数 4,556 与哈希）、证据表清单、三栏最终判定与局限。可检查性强，且与 verify_output.json 逐项吻合，未见题面与参考答案矛盾。扣分点仅在于少数锚点（如“22 个码跨两组”）未写入 verify_output.json，以及合并报告与“阶段1产物仅用 8 列”的边界需在执行时标注（见 critical_issues）。 | pack/acceptance.md（结构产物 5 条 + 阶段 1/2/3 必达数值各条目）; pack/private/verify_output.json（与 acceptance 数值逐项一致：如 stage3 lostfu 211、attribution 252 vs 206 RR 1.223）; pack/private/reference.md（与 acceptance 三栏最终判定一致） |
| 题目区分度 | 15 | 3 | 题面绑定单一真实数据集的结构性特征（2 个重复 Study_ID、GA 字符串子串陷阱、DZ 疾病码分区、ALLCULT 三分类、POP* 语义不明、三种缺失令牌），并采用三阶段按列释放的设计。这些特征不是可通过改阈值或换终点参数复现的模板化变体，但本评审看不到同批其他题包，无法确认与批量题目的重叠度，故给中等偏上分。 | pack/task.md（数据释放方式与禁止编造/外推约束）; pack/provenance.md（已知限制：重复ID、失访不平衡、gram 结构性缺失、POP* 为分析子样本）; pack/stages/2/public/data/data_contract.md（DZ 疾病码与列语义，特异性强） |

关键问题：
- [minor] 验收条件与参考答案中的“RCT_Code 22 个码跨两组”未在 verify_output.json 中复算（该文件只记录 rct_code_unique=155），属于未被验证脚本覆盖的数值锚点，若判分按锚点自动比对可能无据可依。（证据：pack/acceptance.md 第16行；pack/private/reference.md 第11行；pack/private/verify_output.json stage1 只有 rct_code_unique: 155；建议：在 verify_reference.py 中补算跨两组出现的 RCT_Code 个数并写入 verify_output.json，或将该数值从必达验收项改为“报告 RCT_Code 唯一取值数并说明其不能标识个体/组别”。）
- [minor] acceptance 允许将三阶段合并为一份分阶段报告，同时又要求“阶段1产物仅使用 stage1 CSV 的 8 列”，两者存在边界歧义：合并报告若统一用 stage3 CSV 计算阶段1表格是否算违规未界定。（证据：pack/acceptance.md 第7行（允许合并为一份分阶段报告）与第8行（阶段 1 产物仅使用 8 列，不得出现后续阶段字段）；建议：明确要求阶段 1 章节的所有数字须由 stage1 CSV 复算（可用脚本分别读取对应阶段文件），或明确合并报告中允许用 stage3 文件复算但需标注来源列。）
- [minor] 阶段 2 验收要求菌种计数写成“S. aureus 8、S. viridans 4、K. pneumoniae 2、其他 3”，而公开 CSV 中 CULTURE 原值使用全称或缩写混排（如 Staph. aureus、Strep. viridans、Kleb. pneumoniae），且 3 例“其他”实际为三种各 1 的例子，按名字聚合的规则未在 data_contract 或验收中写明，可能造成名称/合并口径不一致。（证据：pack/acceptance.md 第29行；pack/stages/2/public/data/data_contract.md 第17行（CULTURE 文本示例 E. coli、Staph. aureus）；pack/private/verify_output.json culture.species；建议：在 data_contract 或验收中给出菌种原值→报告名称的映射表，或改为核对“33 例培养阳性的完整菌种频数表（各菌种唯一取值与计数）”而不写死合并后的“其他 3”。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我独立编写了 audit/verify_reference.py，用纯标准库重算 216 项关键数值和条件核对，其中 214 项精确匹配。两份 CSV 的行列数与 SHA-256 均与 provenance 一致；主要终点（123/2278 vs 206/2278，RR 0.597，CI 0.481–0.741，RD −3.64pp，OR 0.574，Fisher p=2.41e-6）、组分与亚型（SEPSIS 117/202，RR 0.579；CULTPOS 6/27，RR 0.222；SEPSISB 55（19/36），RR 0.528；SEPSISC 231（92/139），RR 0.662）、其他感染终点、14 终点 Bonferroni 校正后仍显著的 6 个终点、依从性分层（0.603 与 0.538/0.641）、失访敏感性的 5 种归因、POP* 等价性、生长差值与 CI（wt60 +34.3g，2.8–65.7）全部复现。仅有的两处差异属于舍入或键构造：ADMIN 交互 p 的精确值为 0.4275（参考答案写作 0.428），并且 19 条不一致行中两条 LOSTFU 均确为 0（参考答案未声称相反）。 | audit/verify_reference.py; audit/verify_output.json; pack/private/reference.md; pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv; pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv; pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv |
| 引用可追溯 | 25 | 4 | 除远端论文数值与源文件辅助列外，每个关键数字都能回指到具体公开 CSV 的列、筛选条件与组别：亚型定义核对 DZ=2、DZ=1、DZ=11、DZ=20 均无一处不符；OTHINFECT 等于四个子项并集、无重叠（0 处不符）；WTDIFF 等于 wt60−BWT，0 处不符；POPSEP 与 POPBOTH 的等价规则均为 0 处不符；重复 Study_ID 精确落在公开 CSV 的第 1653、1654 行与第 2309、2310 行（从 1 开始计数，含表头）。仅两项细节无法从题包内复算：重复编号辅助列（POPBLOCK12、Mothers_parity、MOMPAR、MOMAGE）的差异描述，以及“源文件行号”（公开 CSV 行序与之一致，但源 CSV 不在 pack 内）。这两项均非关键数值。 | audit/verify_reference.py; audit/verify_output.json; pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv; pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv |
| 数据完整性 | 20 | 4 | 验证了 3 个公开 CSV 均为 4,556 行（4,557 行含表头）、列数为 8、28、44，且 SHA-256 与 provenance 表逐一相符；缺失令牌保持原样并已正确分类（gram 和 CULTURE 结构性缺失 4,523 行，wt7 用 `.` 9 个，wt60 和 WTDIFF 为空字符串 250 个，Weight_Day_28 用 `NULL` 198 个，ADMIN 缺失 6 个）；两个重复 Study_ID 在 TX、全部基线列与 SEPSISDEATH 上一致且均为非事件，去重后 123/2277 vs 206/2277 结论不变；RCT_Code 有 155 个取值，其中 22 个跨两组，已验证；泄漏标记仅出现在 private/reference.md 与 provenance.md 说明文字中，公开文件未出现。 | audit/verify_reference.py; audit/verify_output.json; pack/provenance.md; pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv; pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv; pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv |
| 来源与许可 | 15 | 4 | provenance.md 与 task.md 明确给出论文 DOI 10.1038/nature23480、Dryad DOI 10.5061/dryad.275d4（v1）与 Zenodo record 4957195（DOI 10.5281/zenodo.4957195）、许可 CC0-1.0（Dryad API 与 Zenodo metadata 两种来源一致）、数据链接关系与去标识化说明；公开 CSV 的 SHA-256 与 provenance 表完全匹配。源文件（source_data/）不在 pack 内，因此其哈希无法在题包内复核，但公开文件哈希与数据契约、构建脚本三者一致，没有 CC-BY 类许可缺口。 | pack/provenance.md; pack/task.md; pack/private/build_public_data.py; audit/verify_output.json |
| 不确定性与局限 | 10 | 4 | 参考答案在各阶段都列出了不可判定项：阶段 1 的五项不可判定与竞争解释；阶段 2 的“一致不等于证明机制”与暴露出的局限；阶段 3 的三栏最终判定与完整局限（死亡 10 例、培养阳性 33 例、失访 211 例，且 129 vs 82、p=0.00114，无微生物组数据，单地区单制剂、随访 60 天，依从性为随机化后变量，POP* 语义不明，gram 与 CULTURE 结构性缺失）；并明确极端归因是边界分析而非概率插补，“失访者与完成者同等风险”下结论才成立；同时给出三条可证伪的后续需求及判据。未发现过度声称。 | pack/private/reference.md; audit/verify_output.json |

关键问题：
- [minor] 参考答案开头声称“以下所有数值均可由 stages/*/public/data/*.csv 复算”，但重复编号对的辅助列差异（R012026 的 Mothers_parity、MOMPAR、MOMAGE、POPBLOCK12，R018002 的 POPBLOCK12）涉及的列不在任何公开 CSV 中，pack 内也没有源 CSV，因此无法在题包内复核；同样，它们对应的“源文件第 1653、1654 行与第 2309、2310 行”只能间接对上公开 CSV 的行号。（证据：pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv 只有 8 列（无 POPBLOCK12、Mothers_parity、MOMPAR、MOMAGE）；pack/provenance.md 只列出源文件哈希，未附 source_data/；audit/verify_output.json 中 duplicate_positions_in_public_csv_lines：R012026 第 1653、1654 行，R018002 第 2309、2310 行；建议：改为“除重复编号辅助列的描述外，其余数值均可由公开 CSV 复算”，或删去题包内无法核对的那几个辅助列细节。）
- [minor] “POP* 缺失主要来自失访（211）与死亡（10）”按列并不精确：POPDRR 的失访所致缺失为 206、POPLOC 为 210（并非 211）；POPDEA、POPOTH、POPDRR、POPLOC 另有 9 行 SEPSIS=1 且 LOSTFU=0 的行缺失（即“Lost to Follow-”或“Withdrew”与 STATUS=SEPS 的 9 条不一致行）。（证据：audit/inspect_extra2.py 输出：POPDEA missing 220（lostfu 211、death 0、sepsis 9）；POPOTH 230（211、10、9）；POPDRR 225（206、10、9）；POPLOC 229（210、10、9）；建议：改为逐列列出缺失的组成（失访、死亡与 19 条不一致行中的 9 条脓毒症行），至少注明 POPDRR 与 POPLOC 的失访所致缺失为 206 与 210。）
- [minor] 论文报告的 5.40% vs 9.04%、RR 0.60（0.48–0.74）、死亡 6 vs 4 只在 pack/task.md 与 provenance.md 的文字中出现，题包未附论文文本，因此无法在本工作区内独立核对；参考答案据此判断“与论文一致”，这属于对题包陈述的信任，而非对原始文献的核对。（证据：pack/task.md 第 9 行；pack/provenance.md 第 8 行；建议：保留现有对照，但在局限处注明该对照基于题包所载论文数值，未在本地复核论文原文。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "4,556 行，TX 1/0=2,278/2,278；站点 B 690(333/357)、R 3,866(1,945/1,921)",
      "reference": "4556; 2278/2278; 690(333/357); 3866(1945/1921)",
      "recomputed": "4556; 2278/2278; 690(333/357); 3866(1945/1921)",
      "status": "matched",
      "source": "pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv"
    },
    {
      "claim": "Study_ID 仅 4,554 个不同值，R012026/R018002 各 2 次且在 CSV 1653/1654 与 2309/2310 行",
      "reference": "4554 unique; duplicates at 1653/1654, 2309/2310",
      "recomputed": "4554 unique; CSV lines 1653/1654, 2309/2310（含表头）",
      "status": "matched",
      "source": "pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv"
    },
    {
      "claim": "RCT_Code 155 个取值、22 个跨两组",
      "reference": "155 unique, 22 cross-arm",
      "recomputed": "155 unique, 22 cross-arm",
      "status": "matched",
      "source": "pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv"
    },
    {
      "claim": "主要终点 123/2,278 (5.40%) vs 206/2,278 (9.04%)，RR 0.597 (0.481–0.741)，RD −3.64pp (−5.14, −2.14)，OR 0.574，p=2.41e-6",
      "reference": "123/2278 vs 206/2278; 0.597 (0.481,0.741); −3.64 (−5.14,−2.14); 0.574; 2.41e-6",
      "recomputed": "123/2278 vs 206/2278; 0.597 (0.481,0.741); −3.64 (−5.14,−2.14); 0.574; 2.41e-6",
      "status": "matched",
      "source": "pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv"
    },
    {
      "claim": "去重后 n=4,554，123/2,277 vs 206/2,277，RR 0.597 (0.481–0.741)",
      "reference": "4554; 123/2277 vs 206/2277; 0.597 (0.481,0.741)",
      "recomputed": "4554; 123/2277 vs 206/2277; 0.597 (0.481,0.741)",
      "status": "matched",
      "source": "pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv"
    },
    {
      "claim": "基线：男 1170(51.36%)/1144(50.22%) p=0.459；BWT 2803.7(SD354.0)/2799.9(355.6)，差 3.8(−16.8,24.4)；<2500 209/231 p=0.292；早产 212/229 p=0.423；医院 1952/1933 p=0.452；B 站 p=0.342",
      "reference": "as stated",
      "recomputed": "男 1170/1144 p=0.459；BWT 2803.7(SD354.0)/2799.9(355.6)，差 3.8(−16.8,24.4)；<2500 209/231 p=0.292；早产 212/229 p=0.423；医院 1952/1933 p=0.452；B 站 p=0.342",
      "status": "matched",
      "source": "pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv"
    },
    {
      "claim": "SEPSISDEATH==max(SEPSIS,DEATH) 4,556/4,556；SEPSIS/DEATH 重叠 0；仅死亡 10（6 vs 4）",
      "reference": "0 mismatches; overlap 0; death-only 10 (6/4)",
      "recomputed": "0 mismatches; overlap 0; death-only 10 (6/4)",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "SEPSIS 117/202，5.14%/8.87%，RR 0.579 (0.465–0.722)，RD −3.73(−5.21,−2.25)，p=9.45e-7",
      "reference": "as stated",
      "recomputed": "117/202; 5.14/8.87; 0.579 (0.465,0.722); −3.73 (−5.21,−2.25); 9.45e-7",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "DEATH 6/4，RR 1.50 (0.424–5.308)，RD +0.09pp (−0.18,0.36)，p=0.754",
      "reference": "as stated",
      "recomputed": "6/4; 1.50 (0.424,5.308); +0.09 (−0.18,0.36); 0.754",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "SEPSISB=DZ2 55(19/36) RR 0.528(0.304–0.917)；SEPSISC=DZ1/11 231(92/139) RR 0.662(0.512–0.856)；CULTPOS=DZ20 33(6/27) RR 0.222(0.092–0.537)；互斥、0 处不符、和为 319",
      "reference": "55/231/33; 19/36, 92/139, 6/27; RR 0.528/0.662/0.222; sum 319",
      "recomputed": "55/231/33; 19/36, 92/139, 6/27; RR 0.528/0.662/0.222; 定义 0 处不符；重叠 0；和 319",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "其他感染终点：DIARRHEA 12/59 RR 0.203；LOCINF 16/33 RR 0.485；OMPHA 3/13 RR 0.231；ABSCESS 5/11 RR 0.455；OTHINFECT 36/116 RR 0.310；RASH/JAUNDICE/WHEEZ 同表",
      "reference": "as stated in table",
      "recomputed": "全部事件数、RR、CI、Fisher p 与参考表一致（见 audit/verify_output.json）",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "OTHINFECT 152 = DIARRHEA(71)∪LOCINF(49)∪ABSCESS(16)∪OMPHA(16)，0 重叠；DZ 编码核对 LOCINF=DZ4(46)+DZ16(3) 等",
      "reference": "152; 71/49/16/16; union mismatch 0",
      "recomputed": "152; 71/49/16/16; 并集不符 0；重叠 0；DZ 各计数 46/3/16/16/71 一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "微生物学：E. coli 16(4/12)、S. aureus 8(1/7)、S. viridans 4(1/3)、K. pneumoniae 2(0/2)、其余 3 种各 1(0/1)；gram 阴性 20/阳性 13；gram 仅 CULTPOS=1 时有值，其余 4,523 行空；ALLCULT 0/1/2=20/13/4523",
      "reference": "as stated",
      "recomputed": "as stated",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "14 终点 Bonferroni α=0.00357，仍显著者 SEPSISDEATH/SEPSIS/SEPSISC/CULTPOS/DIARRHEA/OTHINFECT",
      "reference": "α=0.00357; 6 survivors",
      "recomputed": "α=0.003571; survivors = 同 6 个",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "绝对下降 83 = 17+47+21−2；SEPSISC 47/83≈57%，CULTPOS 21/83≈25%，SEPSISB 17/83≈20%",
      "reference": "83=17+47+21−2; 57%/25%/20%",
      "recomputed": "83=17+47+21−2; 56.6%/25.3%/20.5%",
      "status": "matched",
      "source": "pack/stages/2/public/data/panigrahi_sepsisf_stage2.csv"
    },
    {
      "claim": "依从性：7 剂 4,377(96.07%; 2195/2182)；均值 6.92/6.91；ADMIN 3=1,166/1,196、2=1,110/1,078、缺失 2/4；Treat_time 与 ADMIN 无矛盾",
      "reference": "as stated",
      "recomputed": "as stated（crosstab 6 组完全一致，0 矛盾）",
      "status": "matched",
      "source": "pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv"
    },
    {
      "claim": "依从性分层：7 剂 111/2195 vs 183/2182 RR 0.603(0.480–0.758)；<7 12/83 vs 23/96 RR 0.603(0.320–1.137)；交互 p=0.998；ADMIN3 54/1166 vs 103/1196 RR 0.538(0.391–0.740)；ADMIN2 68/1110 vs 103/1078 RR 0.641(0.478–0.861)；交互 p=0.428",
      "reference": "as stated",
      "recomputed": "RR/CI 全部一致；交互 p：doses 0.998（z≈0），ADMIN 0.4275（z=−0.79，四舍五入为 0.427 或 0.428）",
      "status": "matched",
      "source": "pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv"
    },
    {
      "claim": "失访 211(129/82) Fisher p=0.00114；STATUS ALIV 4016、SEPS 319、DEAD 10、LOST 180、WITH 31；Completed 4,326(2141/2185)、Died 10(6/4)、LTFU 188(112/76)、Withdrew 32(19/13)；19 条不一致（10 Died+LOSTFU=0、8 LTFU文本+SEPS、1 Withdrew+SEPS）；失访者观察事件 0/0/0，DIARRHEA 5(3/2)",
      "reference": "as stated",
      "recomputed": "全部一致；19 条不一致行的 LOSTFU 均为 0",
      "status": "matched",
      "source": "pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv"
    },
    {
      "claim": "失访敏感性：完整病例 123/2149 vs 206/2196 RR 0.610(0.492–0.757)；完成研究 115/2141 vs 195/2185 RR 0.602(0.482–0.752)；syn 全归事件 252 vs 206 RR 1.223(1.027–1.457)；pla 全归事件 123 vs 288 RR 0.427(0.349–0.523)；两组全归事件 252 vs 288 RR 0.875(0.747–1.026)",
      "reference": "as stated",
      "recomputed": "as stated",
      "status": "matched",
      "source": "pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv"
    },
    {
      "claim": "POP*：非缺失全 1，缺失 221/220/211/230/225/229；POPSEP⇔LOSTFU=0 且 DEATH=0，POPBOTH⇔LOSTFU=0，均 0 处不符",
      "reference": "as stated",
      "recomputed": "as stated（POPSEP 缺失集合=LOSTFU 或 DEATH 的并集）",
      "status": "matched",
      "source": "pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv"
    },
    {
      "claim": "亚组事件与 RR：男 73/1170 vs 126/1144 RR 0.566；女 50/1108 vs 80/1134 RR 0.640；BWT<2500 5/209 vs 17/231 RR 0.325(0.122–0.866)；早产 9/212 vs 22/229 RR 0.442(0.208–0.938)；B 站 6/333 vs 22/357 RR 0.292(0.120–0.712) 等",
      "reference": "as stated",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv"
    },
    {
      "claim": "交互检验 p：性别 0.589、BWT 0.210、早产 0.411、分娩地点 0.231、站点 0.103",
      "reference": "0.589/0.210/0.411/0.231/0.103",
      "recomputed": "0.589/0.210/0.411/0.231/0.103",
      "status": "matched",
      "source": "pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv"
    },
    {
      "claim": "生长：wt7 差 4.6(−17.2,26.5)、9 个 '.'；wt60 4621.4/4587.1 差 34.3(2.8,65.7)、缺失 250(145/105，其中 211 失访)；WTDIFF 1818.7/1788.2 差 30.5(2.6,58.4) 与 wt60−BWT 0 处不符；Weight_Day_28 差 18.1(−10.0,46.3)、缺失 198(NULL)",
      "reference": "as stated",
      "recomputed": "as stated（n: wt7 2273/2274，wt60 2133/2173，WDay28 2174/2184）",
      "status": "matched",
      "source": "pack/stages/3/public/data/panigrahi_sepsisf_stage3.csv"
    },
    {
      "claim": "公开 CSV 的 SHA-256 与 provenance 一致",
      "reference": "1bc16d8c…/5e07bb98…/fa97da09…",
      "recomputed": "3 个哈希逐一相符",
      "status": "matched",
      "source": "pack/provenance.md"
    },
    {
      "claim": "重复编号对的辅助列差异（POPBLOCK12、Mothers_parity、MOMPAR、MOMAGE）与源文件行号",
      "reference": "R012026 POPBLOCK12=1/0 等；源文件第 1653/1654、2309/2310 行",
      "recomputed": "公开 CSV 行号 1653/1654、2309/2310 一致；辅助列不在任何公开 CSV 中，无法从题包内核对",
      "status": "unchecked",
      "source": "pack/stages/1/public/data/panigrahi_sepsisf_stage1.csv"
    },
    {
      "claim": "论文报告 5.40% vs 9.04%、RR 0.60(0.48–0.74)、死亡 6 vs 4",
      "reference": "as stated",
      "recomputed": "无法在题包内核对论文原文（无 PDF），仅与 task.md 与 provenance.md 的记载一致",
      "status": "unchecked",
      "source": "pack/task.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/inspect_extra.py",
    "audit/inspect_extra2.py"
  ],
  "limitations": "本次审计仅使用 pack/ 内的公开 CSV、data_contract.md、provenance.md 与 task.md，未访问 Dryad/Zenodo 原始记录或论文原文，因此论文数值、源文件哈希与重复编号辅助列细节无法独立复核；审计未修改 pack/；置信区间采用与参考答案相同的对数法或正态近似法和 Fisher 双侧精确检验，交互检验用 log RR 差 z 检验（与验收允许的等价实现一致）；公开数据的行序假设与源 CSV 相同（build_public_data.py 逐行复制，且公开 CSV 行号与参考答案所述的源行号吻合，但无法在 pack 内直接核对源行序）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-822122a0b1b21b90aae1f09696b27362aacea40172bae95574afb1ce59633b17`
- 科研协作设计专家：`local-47da90900905d7d953f8a3a4045c0bed77d8f8c71d1fecf740f8a5f8b155b72b`
- 证据审计专家：`local-2f62adbf3dddcf5df4e211490874c1b023c9df6bbc38c3ae36829f86685be693`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
