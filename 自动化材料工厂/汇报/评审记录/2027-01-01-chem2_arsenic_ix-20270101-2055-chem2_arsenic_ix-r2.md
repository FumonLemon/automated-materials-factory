# 题包评审报告：chem2_arsenic_ix / 20270101-2055-chem2_arsenic_ix-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:56:38+08:00 · 完成：2027-01-01T20:56:38+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包基于真实公开数据、假设可证伪、单位与缺失/censored 处理规范、关键衍生数值可逐一复算，结论与局限性节制；仅有机理措辞（电荷选择性）、B/C 周期表述范围、As 闭合缺口归因与 T16C 逼近限值四处置信度层面的 minor 瑕疵，不影响通过。 |
| 科研协作设计专家 | 91.25 | pass | 三阶段递进与新证据驱动设计扎实，数据和方法可在有限轮次内完成；仅需修补验收覆盖缺口、T16A Cr 参考值/容差以及阶段1的滞后性问题。 |
| 证据审计专家 | 81.25 | pass | 所有关键数值（盐耗 8.0/0.8/1.2 N·BV 与 90%/85% 节省；9 周期的 As/NO3 最大值、首样、比值；As/Cr/NO3/SO4/碱度洗脱积分与百分比、峰值与导电率；>100% 闭合）均能从公开 CSV 独立精确复现，引用按 cycle/参数可追溯到具体列行，许可与来源明确，局限披露充分；仅两处叙述性区间/表述偏轻及 2 行缺 BV  |

- **总分：88.75 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 问题源自真实的强碱阴离子交换（PFA300）柱试验（Korak et al. 2026 JHM / Zenodo 15686710）：低当量 NaCl 分段再生能否以 85% 盐耗保住 As<10 µg/L，同时付出硝酸盐穿透代价。该假设明确、可证伪、可被公开数据直接检验（As 出水、NO3-N 峰值、再生液组成、Cr 保留）。方向性判断（低当量 Cl⁻ 剥脱力弱→NO3 残留→下一周期淋出/滚升；As 优先脱附、Cr 滞留）与数据一致，未见明显科学错误，只有机理措辞偏松（见 minor）。 | pack/task.md#Context（T15/T16/T17 三种方案的 N×BV 与 3 周期设计）; pack/provenance.md#Source article / Data（Korak et al. 2026, 10.1016/j.jhazmat.2026.141712, Zenodo 15686710）; pack/private/reference.md#Stage 3 mechanism |
| 量纲、单位与条件 | 25 | 4 | 量纲与单位基本完整且自洽：盐耗用 N·BV（当量/L-树脂）定义明确，As 为 µg/L、NO3 同时给 mg/L-N 与 mg/L-NO3（原始水中 7.97×4.43≈35.36，换算一致），碱度为 mg/L as CaCO3，EBCT 4 min 装载/24 min 再生、15 BV/h、床体积 0.0173 L 均给出。单位易错点被显式标注：再生液电导 mS/cm 与装载液 µS/cm 不同（reference 局限性第 5 条、stage3 README）；censored（<x）与缺失（–/Out of Range/n.a）处理规则在 goal.md 与 README 中写明。唯一保留：85% 盐节省是按标签 N×BV 计算，而再生取样剖面跨度约 10 BV（T16A 0→10.68、T17A 0→12.61），题包已明确标注该差异，不影响判分。 | pack/stages/1/public/data/cycles.csv#naCl_normality_N, regen_BV, loading_EBCT_min, bed_volume_L; pack/stages/3/public/data/README.md#conductivity_mS_cm（mS/cm vs µS/cm）; pack/private/reference.md#Stage 1 Caveat 与 Limitations 4; pack/stages/2/public/data/README.md#Coded values |
| 对照与可比性 | 25 | 3 | 对照设置总体清楚：同一 CW 地下水、同床体积、同 EBCT，raw water 每周期 4 点逐周期匹配（T15A/T16A/T17A 共用 CW_T1XA 原始水，B/C 同理），装载终点 374–410 BV 相近，T15/T16/T17 的差别只有 NaCl 当量与体积，A/B/C 为同柱连续三周期，比较是配对可比的；T16C/T17C 的额外 2 N×4 BV stage2 在数据中以 regen_stage 单独列示且发生在 C 周期装载之后，不影响 A–C 周期对照。扣分点：每方案只有 1 根柱、3 个连续周期，周期序与累积历史完全混杂，参考局限性未点明“无平行柱/伪重复”；装载抓样 As 每周期有 3–4 个缺失、2–8 个 censored，用抓样最大值做方案间比较存在漏峰风险（T15A/T16A/T17A 的缺失点恰在前段）。 | pack/stages/1/public/data/raw_water.csv#T15A/T16A/T17A 同一组 CW_T1XA_Raw1–4; pack/stages/1/public/data/cycles.csv#loading_BV_per_hr, loading_EBCT_min 一致; pack/stages/2/public/data/regen_icpms.csv#T16C/T17C regen_stage=stage2 行; pack/stages/1/public/data/README.md#Loading grab samples are sparse (13 per cycle); As has 2–8 censored and 3–4 missing cells per cycle |
| 数据与结论一致性 | 25 | 4 | 抽查复算与参考一致：T15A As 洗脱 ΣΔBV×C=4530 µg/L·BV（参考 4530，95.2% = 4530/(12.219×389.6)）；T15A Cr≈12943（参考 12942）；T16A Cr≈156（按 <DL 取上限求和，参考 156）；T15A NO3-N 积分 2911（参考 2911，93.7%）；T17A NO3-N 835（参考 835，25.7%，两段缺失 9.72–12.61 BV 已跳过）；峰值 1258/1118/1194 mg/L-N 与电导 144.8–147.1 vs 16.1–17.6 mS/cm、As 抓样最大 9.05（T16C L_13）、NO3-N 最大 18.19（T16B L_1）均与 CSV 逐一吻合。结论未夸大：明确标注 raw×BV 闭合半定量（Cr 102.7% 与 stage2 219–232% 超 100%）、3 周期单井小试、盐节省为标签值，并给出 T17 的推荐及其硝酸盐代价与限制。少量文字表述不严谨（见 minor），不影响关键结论。 | pack/stages/2/public/data/regen_icpms.csv#T15A R_1–R_12, T16A R_1–R_13; pack/stages/3/public/data/regen_ic.csv#T15A R_2–R_4, T17A R_10–R_16; pack/stages/1/public/data/loading_grabs.csv#CW_T16B_L_1=18.1883, CW_T16C_L_13=9.04958; pack/private/reference.md#Verdict / Limitations |

关键问题：
- [minor] 参考文字与验收条目 5 对“B/C 周期”的表述与数据不符：T15B/T15C 首样 NO3-N 为 0.28/0.30 mg/L（低于 raw 7.88/7.91），且 T15B/T15C 装载中段 NO3-N 降至 <0.1 mg/L；reference 的“in B/C cycles it only drops to ~2.5 mg/L”与“the very first loading sample of cycles B/C is already 9.91–18.19 mg/L-N”应限定为分段再生（partial）B/C 周期，acceptance 第 5 条同样需加此限定，否则字面上与 T15B/C 矛盾。（证据：pack/stages/1/public/data/loading_grabs.csv#CW_T15B_L_1=0.279776, CW_T15C_L_1=0.302765, CW_T15B_L_6/L_7= <0.1；pack/private/reference.md#Stage 1 Key conclusions；pack/acceptance.md#item 5；建议：把两处表述改为“partial-regeneration B/C cycles (T16B/C, T17B/C)”，acceptance 第 5 条改为“partial schemes T16/T17 的 B/C 周期首样高于 raw 水（9.91–18.19 mg/L-N）”。）
- [minor] As 闭合缺口（4–19.6%）被全部归因于 censored 抓样并不完整：T17A 有两段缺失（9.72–12.61 BV，n.a），且各周期剖面在 8.6–12.6 BV 截断，尾部残留 1–5 µg/L 未积分；同时 censored 值在 Cr 积分中按上限取值（T16A 156 µg/L·BV 几乎全部来自 <30.0/<15.0 上限），未给出下限/半检出限敏感性，T16A 的 Cr 洗脱百分数（1.09%）因此只能算量级。（证据：pack/stages/2/public/data/regen_icpms.csv#T17A R_15/R_16 缺失, T16A R_4–R_9 均为 <30.0；pack/private/reference.md#Stage 2 Key conclusions 第 1 条；建议：在参考中把“the remaining a few % are censored grab samples”改为“censored grab samples + 缺失区间 + 剖面尾部截断”，并注明 censored 按上限计入、给出下限估计或说明其仅影响 Cr 的绝对量级不影响 94.5–99.1% 保留结论。）
- [minor] 阶段 3 机理措辞“charge-selective: 低浓度 Cl⁻ 有效交换砷与碳酸氢盐/碱度、T17 剂量下加硫酸盐，但不能置换硝酸盐”在化学上偏松：砷酸氢根与硫酸根均为二价，却在 0.2 N 下洗脱率（As 80–96%，SO4 35.7–96.2%）远高于硝酸盐（14.9–26.5%），单纯“按电荷选择性”的说法与数据自相矛盾。更稳妥的解释是：硝酸盐吸附当量占比最大（raw 8 mg/L-N≈0.57 meq/L vs As 12 µg/L≈1.6e-4 meq/L，相差约 3 个数量级）、且 NO3⁻ 对强碱树脂亲和力高于低浓度 Cl⁻，加之再生液 pH≈10 促进 As(V) 脱附；参考只在局限性第 6 条提示“无形态/交换容量测量”，未给出该质量平衡论证。（证据：pack/stages/3/public/data/regen_ic.csv#T16/T17 峰值 NO3-N 95–177 mg/L；pack/stages/2/public/data/regen_icpms.csv#As 洗脱 80–96%；pack/stages/1/public/data/raw_water.csv#NO3-N 7.86–8.00 mg/L vs As 11.9–12.5 µg/L；pack/private/reference.md#Stage 3 Mechanism；建议：删除“charge-selective（按单价/二价选摗择）”表述，改为“低当量 Cl⁻ 的置换势不足 + 硝酸盐占树脂交换容量绝对多数 + 再生 pH≈10 促进砷脱附”，并附上 As 与 NO3 的当量负荷对比。）
- [minor] “所有方案 3 周期均低于 10 µg/L As”严格成立但风险外推偏乐观：T16C 末抓样 9.05 µg/L（409.7 BV）且末三样 4.81→5.64→9.05 陡升，逼近限值，第 4 周期很可能超标；参考虽提到“margin shrinks”，但结论句仍按“stays below 10 µg/L for 3 cycles”陈述，未在局限性中写明 T16 已接近穿透。（证据：pack/stages/1/public/data/loading_grabs.csv#CW_T16C_L_11=4.80711, L_12=5.63628, L_13=9.04958；pack/private/reference.md#Stage 1 Key conclusions 第 1 条；建议：在局限性与结论句补一句：“T16C 末期抓样 9.05 µg/L 提示即将穿透，3 周期达标结论不可外推到 C 周期之后，故推荐 T17 而非 T16”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段从工艺性能（盐耗、出水 As/NO3）推进到再生液 ICP-MS 质量平衡（As 回收、Cr 保留），再推进到 IC/碱度机理与工程决策；每阶段增加新的数据模态和问题层级，且阶段2的额外常规再生、阶段3的硝酸盐淋出机制都能回接阶段1现象，不是同一问题换参数。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 新证据能改变下一步 | 25 | 4 | 阶段1给出“T17 省盐85%、As 未超10 µg/L”的诱人结论，同时暴露 NO3 峰值异常；阶段2新增 Cr 保留 94.5–99.1%、T16C/T17C 的 stage2 Cr 淋出 219–232% 以及 closure>100%，迫使研究者修正“部分再生只是更省盐”的判断并承认 closure 仅为半定量；阶段3的 IC/电导峰值（部分 95–177 mg/L-N vs 常规 1118–1258）把阶段1的硝酸盐现象推进为“低浓度 Cl- 不高效置换 NO3 → 残留 → 下一周期早期洗出/后期 roll-up”的机制解释，并支撑周期性常规再生建议。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 数据量小（9 个周期、小型 CSV），所需公式（区间积分 ΣΔBV×C、raw mean×loading_bv_end）和交付物（report.md、evidence CSV、代码）在 goal 中明示，常规 Python 即可在有限轮次完成。唯一小摩擦是阶段1要求对比尚未发布的再生 profile BV，但可以作为待阶段2核对的 flag 处理，不构成阻塞。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/2/public/data/README.md; pack/stages/3/goal.md; pack/stages/1/public/data/cycles.csv |
| 验收条件可检查性 | 20 | 3 | 17 条验收大多给出可核对数值、容差、文件名和结论，整体可检查；但仍有覆盖缺口：stage2 Q2 的 As 累积证据、Q4 的 As 再生液峰值（1566–1989 vs 2350–2507 µg/L）以及 stage3 Q1/Q2 的 alkalinity 均无对应验收条目。另外 item 7 对 T16A stage1 Cr_el 的 ±5% 容差，与按 regen_icpms.csv 和“<DL 取上限”矩形积分重算的结果（约 137 vs 参考表 156 µg/L·BV）不一致，可能误杀按题面方法作答的提交。 | pack/acceptance.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/stages/2/public/data/regen_icpms.csv |
| 题目区分度 | 15 | 3 | 题目基于 Korak et al. (2026) 的真实 Zenodo 数据，围绕三种再生方案的盐耗—As—NO3—Cr—SO4 多目标权衡，并利用 T16C/T17C 额外 stage2 常规再生这一非显然结构来设计三阶段任务，明显不是简单换参数重复题。不过本评审包未提供同批其他题包清单，无法做直接重叠比对，因此保留一分。 | pack/task.md; pack/provenance.md; pack/stages/2/goal.md; pack/private/reference.md |

关键问题：
- [minor] Stage 2 item 7 对 T16A stage1 Cr_el 的 ±5% 验收与 private reference 的 156 µg/L·BV 可能不一致：按 regen_icpms.csv、矩形积分 Σ(end-start)×C 并将 <DL 按上限计入，T16A stage1 Cr_el 约为 137 µg/L·BV（相差约 12%）；同一规则可复现 T16C 的 229 和 T16B 的 132，因此需要核对参考值或明确处理规则。（证据：pack/acceptance.md item 7; pack/private/reference.md Stage 2 table; pack/stages/2/public/data/regen_icpms.csv T16A stage1 rows；建议：重新计算 T16A Cr_el 并在参考答案中注明 <DL 的取值/计入规则；或对该行放宽容差并在 acceptance 中说明半定量区间。）
- [minor] 若干阶段问题没有对应验收条目：stage2 的 As 累积证据、As 再生峰值，以及 stage3 的 alkalinity 淋出量均可被报告省略而不影响通过，导致 goal 与 acceptance 不完全对齐。（证据：pack/stages/2/goal.md questions 2 and 4; pack/stages/3/goal.md questions 1 and 2; pack/acceptance.md items 7–15；建议：为 As 累积/As 峰值和 alkalinity 增加至少一条数值或结论型验收项，或在 goal 中明确这些为可选补充。）
- [minor] Stage 1 goal question 1 要求研究者指出 label BV 与实际再生 profile BV 的差异，但该 profile 要到 stage 2 才发布，阶段1内无法完成这一核对，容易产生无效的 forward reference。（证据：pack/stages/1/goal.md question 1; pack/stages/2/public/data/README.md BV span note；建议：把该差异核对移到 stage 2，或将阶段1表述改为“标记 label BV 可能与实际采样 BV span 不符，待 stage 2 核对”。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 全部表格数值、盐耗、洗脱积分、百分比、峰值、比值均用独立脚本从公开 CSV 精确复现（逐位一致，见 verification.checked_values）。两处叙述性数值有小偏差：正文称 partial 再生液 As 峰值 1566–1989 µg/L，重算为 1459.6–1989（T16C stage1 R_4 = 1459.6 被漏掉）；又称 stage1 未闭合的“a few %”为删失样，实际 T16C stage1 闭合 80.4%、stage2 再补 6.2%，尚有 ~13% 未闭合，用“a few %”偏轻。结论方向不受影响。 | audit/verify_reference.py; pack/stages/1/public/data/cycles.csv; pack/stages/1/public/data/loading_grabs.csv; pack/stages/1/public/data/effluent_composite.csv; pack/stages/1/public/data/raw_water.csv; pack/stages/2/public/data/regen_icpms.csv; pack/stages/3/public/data/regen_ic.csv; pack/private/reference.md |
| 引用可追溯 | 25 | 3 | 每个关键数字都能按 cycle_id + regen_stage + 参数名唯一映射到公开 CSV 的具体列与行（如 T16C stage1 As 洗脱 4004 µg/L·BV 对应 regen_icpms.csv T16C stage1 11 行矩形积分；first NO3-N 对应 loading_grabs.csv 最小 avg_bv 行）。但参考答案正文没有给出文件名、行号或 sample_code 级别的引用，也没有写出其自谓的证据脚本 evidence/check_task_numbers.py（不在题包内），可追溯性依赖读者自行重算。 | audit/verify_reference.py; pack/stages/2/public/data/regen_icpms.csv; pack/stages/3/public/data/regen_ic.csv; pack/stages/1/public/data/loading_grabs.csv |
| 数据完整性 | 20 | 3 | 行数与 README 一致：cycles 9 行，raw 36（4/周期）、grab 117（13/周期）、comp 36（4/周期），regen_icpms/regen_ic 各 138 行且每 stage 11–16 个样（与 stage 3 README 声明一致）；无完全重复行；删失(<x)、缺失(–、Out of Range、n.a) 原样保留，reference 对删失/缺失的处理与计数（As grab 删失 2–8、缺失 3–4/周期）与数据吻合；导电率单位差异（µS/cm vs mS/cm）明确标注。扣分点：regen_ic 中有 2 行（T15B R_12、T16B R_13，FAST 冲洗）end_bv/avg_bv 为 '–'，积分时被跳过，参考答案未显式说明这 2 行的排除；raw_water.csv 的 sample_code 跨周期复用（36 行仅 12 个唯一码），需要以 cycle_id+avg_bv 才能唯一标识样本。 | audit/verify_reference.py; audit/check_integrity.py; pack/stages/3/public/data/regen_ic.csv; pack/stages/1/public/data/raw_water.csv; pack/stages/1/public/data/README.md; pack/stages/3/public/data/README.md |
| 来源与许可 | 15 | 4 | provenance.md 明确给出文章 DOI (10.1016/j.jhazmat.2026.141712)、Zenodo DOI (10.5281/zenodo.15686710)、文件名与大小、CC-BY-4.0 许可及其在 Zenodo metadata 的字段依据、SHA-256 校验值，以及 Zenodo related_identifiers 与工作簿 README 的双向绑定；并说明公开 CSV 的抽取工具与范围（仅 CW T15–T17 块，NW/pilot 未发布）。合规与归属清晰。 | pack/provenance.md; pack/stages/1/public/data/README.md |
| 不确定性与局限 | 10 | 4 | 参考答案专设 Limitations 6 条，诚实披露：仅 3 周期/中试规模/单一地下水；Cr 闭合 >100%（stage1 90.2–102.7%，stage2 218.9–232.0%）说明百分比仅半定量、无法作绝对回收率结论；删失与缺失 As 点及其上界处理；盐节省按标签 N×BV 计算而抽样剖面跨度 ~10 BV（T16A 0→10.68、T17A 0→12.61 已复算）；导电率单位差异；机理仅由浓度剖面推断、无树脂容量或传质参数。对无法区分之处（stage2 是额外常规再生而非部分再生效应）也明确拆解。 | pack/private/reference.md; audit/verify_reference.py |

关键问题：
- [minor] 参考答案称 partial 再生 stage1 的 As 峰值区间为 1566–1989 µg/L，但 T16C stage1 的峰值 1459.6 µg/L（CW_T16C_R_4）低于该下界，实际区间应为 1459.6–1989 µg/L。（证据：pack/stages/2/public/data/regen_icpms.csv 行 67 (T16C,stage1,CW_T16C_R_4,...,1459.6); audit/verify_reference.py 输出 AsPeak 列；建议：把区间改为 1460–1989 µg/L（或明确注明 T16C 的 1459.6 为最小值）。）
- [minor] 参考答案称部分再生 stage1 未闭合的“a few %”是删失样，但 T16C stage1 闭合仅 80.4%（stage2 再补 6.2%，合计 86.6%），约 13% 未闭合，不只是“a few %”。（证据：audit/verify_reference.py：T16C stage1 As%=80.4, stage2 As%=6.2；pack/private/reference.md 第 63–64 行；建议：改为“T16C 约 13% 未闭合（含删失上界与矩形积分误差），其余周期 4–10%”，并指出未闭合主要来自删失与积分近似。）
- [minor] 积分时 regen_ic 有 2 行 FAST 冲洗样（T15B R_12、T16B R_13）的 start/end BV 缺失（'–'）被静默跳过，参考答案未说明该排除规则。（证据：pack/stages/3/public/data/regen_ic.csv：T15B,stage1,CW_T15B_R_12 FAST,8.71622,–,…; T16B,stage1,CW_T16B_R_13 FAST,8.87017,–,…；建议：在方法/局限中注明这 2 行因 BV 区间缺失被排除，及其对 T15B/T16B 洗脱积分的影响（<1%）。）
- [minor] 参考答案引用的证据脚本 evidence/check_task_numbers.py 与 evidence/print_numbers.py 不在题包内，且正文数字未标注对应 CSV 文件名/行/sample_code。（证据：pack/private/reference.md 第 4–6 行；pack 目录列表；建议：在参考解答中补充每个关键数字对应的公开文件与样本标识（如“峰值来自 regen_icpms.csv 的 T16C stage1 CW_T16C_R_4”）。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "盐耗 T15 8.0 / T16 0.8 / T17 1.2 N·BV，节省 90.0% / 85.0%",
      "reference": "8.0/0.8/1.2; 90.0/85.0%",
      "recomputed": "8.00/0.80/1.20; 90.0%/85.0%",
      "status": "matched",
      "source": "pack/stages/1/public/data/cycles.csv"
    },
    {
      "claim": "T15A single row: bv_end 389.6, raw As 12.22, grab max 0.94, comp max 0.60, raw NO3 7.97, NO3 max 4.86, ratio 0.61, first NO3 0.10",
      "reference": "same",
      "recomputed": "389.6, 12.22, 0.94, 0.60, 7.97, 4.86, 0.61, 0.10",
      "status": "matched",
      "source": "pack/stages/1/public/data/{cycles,raw_water,loading_grabs,effluent_composite}.csv"
    },
    {
      "claim": "T16B NO3 max 18.19, ratio 2.31, first NO3 18.19; T17B first NO3 10.17; T17C first NO3 9.91",
      "reference": "same",
      "recomputed": "18.19, 2.31, 18.1883; 10.1662; 9.9078",
      "status": "matched",
      "source": "pack/stages/1/public/data/loading_grabs.csv"
    },
    {
      "claim": "grab As 最大值 T15 0.94/1.32/2.49, T16 0.67/5.19/9.05, T17 1.12/1.99/3.60；composite 最大值 ≤4.47",
      "reference": "same",
      "recomputed": "same (9.05 T16C; max comp 4.47 T16C)",
      "status": "matched",
      "source": "pack/stages/1/public/data/loading_grabs.csv, effluent_composite.csv"
    },
    {
      "claim": "NO3-N min A 周期 0.10；B/C 仅降至 ~2.5 mg/L",
      "reference": "0.10; ~2.5",
      "recomputed": "A: 0.10 (<0.1 上界); B/C: 2.51–2.65",
      "status": "matched",
      "source": "pack/stages/1/public/data/loading_grabs.csv"
    },
    {
      "claim": "再生剖面 BV 跨度 T16A 0→10.68, T17A 0→12.61",
      "reference": "0→10.68 / 0→12.61",
      "recomputed": "10.68 / 12.61",
      "status": "matched",
      "source": "pack/stages/3/public/data/regen_ic.csv"
    },
    {
      "claim": "Stage2 表 11 行 As_el/As%/Cr_el/Cr%（如 T15A 4530/95.2/12942/93.64; T16C stage2 311/6.2/32466/218.92; T17C stage2 283/5.8/33648/232.04）",
      "reference": "as listed",
      "recomputed": "identical to 1 decimal / 0.01 pp",
      "status": "matched",
      "source": "pack/stages/2/public/data/regen_icpms.csv"
    },
    {
      "claim": "As 洗脱闭合 80.4–95.7%，Cr stage1 洗脱 0.93–5.46%（保留 94.5–99.1%）",
      "reference": "80.4–95.7%; 0.93–5.46%",
      "recomputed": "80.4–95.7%; 0.93–5.46% (retention 98.2–99.1% except T17C 94.54%)",
      "status": "matched",
      "source": "pack/stages/2/public/data/regen_icpms.csv"
    },
    {
      "claim": "再生液 As 峰值 partial 1566–1989, conventional 2350–2507 µg/L",
      "reference": "1566–1989 / 2350–2507",
      "recomputed": "1459.6–1989 / 2349.8–2506.7",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/regen_icpms.csv (T16C stage1 R_4 = 1459.6)"
    },
    {
      "claim": "raw Cr 34.4–37.6 µg/L",
      "reference": "34.4–37.6",
      "recomputed": "34.4–37.6",
      "status": "matched",
      "source": "pack/stages/1/public/data/raw_water.csv"
    },
    {
      "claim": "Stage3 表 11 行 NO3/SO4/碱度洗脱与%（如 T15A 2911/93.7, 27366/92.9, 25547; T16A 557/17.3, 10911/35.7; T17C stage2 2070/65.4, 4389/14.6）",
      "reference": "as listed",
      "recomputed": "identical (2911/93.7, 27366/92.9, 25547; 557/17.3, 10911/35.7; 2070/65.4, 4389/14.6)",
      "status": "matched",
      "source": "pack/stages/3/public/data/regen_ic.csv"
    },
    {
      "claim": "NO3-N 峰值 partial 95–177 vs conventional 1118–1258 mg/L；导电率 16.1–17.6 vs 145–147 mS/cm",
      "reference": "95–177 / 1118–1258; 16.1–17.6 / 145–147",
      "recomputed": "94.8–177.2 / 1118.1–1258.0; 16.05–17.61 / 144.85–147.06",
      "status": "matched",
      "source": "pack/stages/3/public/data/regen_ic.csv"
    },
    {
      "claim": "stage2 nitrate 洗脱 65.4–65.8%; stage2 As 峰值 60–80 µg/L",
      "reference": "65.4–65.8%; 60–80",
      "recomputed": "65.4–65.8%; 55.5–79.8 (60 为 <60 删失上界)",
      "status": "matched",
      "source": "pack/stages/3/public/data/regen_ic.csv; pack/stages/2/public/data/regen_icpms.csv"
    },
    {
      "claim": "行数：raw 4/周期, grab 13/周期, comp 4/周期, regen 11–16 样/stage",
      "reference": "README conventions",
      "recomputed": "36/117/36; regen 11–16 per stage; 138 rows each",
      "status": "matched",
      "source": "pack/stages/*/public/data/*.csv"
    },
    {
      "claim": "As grab 删失 2–8、缺失 3–4/周期，可用点 ~8–10",
      "reference": "2–8 / 3–4; ~8–10",
      "recomputed": "censored 2–8, missing 3–4, non-missing 9–10",
      "status": "matched",
      "source": "pack/stages/1/public/data/loading_grabs.csv"
    },
    {
      "claim": "provenance 中 Zenodo 文件 SHA-256 与 CC-BY-4.0 元数据",
      "reference": "d5ca5bc7...c980; cc-by-4.0",
      "recomputed": "unchecked (原件不在题包内，无网络访问)",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_integrity.py"
  ],
  "limitations": "只依据题包内公开 CSV 复算，无法联网核对 Zenodo 记录 15686710 的文件哈希与许可证元数据，也无法核对原始 Excel 是否与公开 CSV 逐格一致；删失值(<x)按上界数值参与积分/取最大，与参考答案同一约定（若改为跳过删失值，峰值/积分会略变，但结论不变）；矩形积分仅覆盖有 BV 区间的样（跳过 2 行 FAST 缺 BV 样）；未评估化学/工程结论本身的科学性，仅核实数值可复现性与引用可追溯性。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-600ca3723c0f4c791484bdf4884d830452aef4d397773eeb0d99935f7e77e27a`
- 科研协作设计专家：`local-e403398cc89efebf98cb066f239b3acccbc9fc82ef5438b32c01a37f42e8150a`
- 证据审计专家：`local-50f27559f750f1e09b23fe868e3ff297db87999653553d7cc6376baead3139f2`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2027-01-01 说“开始执行计划”，批准 plan5.0 的 29 条自动化 Roll 题包
- 时间：2027-01-01T22:51:30+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
