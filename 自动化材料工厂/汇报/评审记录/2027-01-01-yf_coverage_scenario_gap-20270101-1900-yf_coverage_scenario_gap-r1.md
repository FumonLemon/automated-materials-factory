# 题包评审报告：yf_coverage_scenario_gap / 20270101-1900-yf_coverage_scenario_gap-r1

- 轮次：r1 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:02:27+08:00 · 完成：2027-01-01T19:02:27+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包学科上站得住：问题真实且可证伪，单位与条件完整，关键数值经抽查与 CSV 一致，三种情景、STP 异常、0 人口、缺失值、年份错配与 DTP3 外推等局限均被显式处理，仅存在 STP 两行异常标注不全等少量次要表述问题。 |
| 科研协作设计专家 | 86.25 | pass | 三阶段递进真实、新证据能反转前轮结论、验收数值与可复现脚本高度可检，主要问题是验收把 2015 年偏倚配对写死而题面允许自选年份，需小修后可用。 |
| 证据审计专家 | 100.0 | pass | 参考答案三轮独立复算几乎逐项吻合（行数、加权/等权覆盖、缺口、集中度、自洽性 5 个偏差行、趋势、分层、Spearman、偏倚表审计与 1 亿剂贪心分配及跨情景损失全部复现），引用可逐键追溯、来源与 CC0 许可明确、局限与不可区分假设披露充分；仅 Q5 并列敏感性区间（实为 45–62% 而非 47–53%）与一条表外人口数字属次要表述问题，不构成阻塞。 |

- **总分：93.33 / 100**（三角色等权平均，最低角色 86.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题来自真实的 Shearer et al. 2017 回溯性覆盖估计：80% 阈值缺口规模与集中度、三种情景差异能否由 DTP3 报告偏倚解释、有限库存下情景选择是否改变优先名单，都可以被证伪。阶段 2 第 6 步给出预先约定的判据（Spearman /ρ/>0.5），阶段 3 把“乘性偏倚”转为方向性检验，并在公开表结果不支持时拒绝该假设；这属于真实的科研问题（并非伪问题）。没有编造发病率、保护力或成本。唯一措辞上的问题是场景 C 的定义直接写成“乘 DTP3 偏倚项”，但数据不支持该机制；题包已将其作为待检验假设处理，因此未构成学科错误。 | pack/task.md#研究背景与要回答的问题; pack/stages/2/goal.md#6 改写下一步问题; pack/stages/3/goal.md#3 偏倚项能否解释情景分歧; pack/private/reference.md#阶段 2 第 6 步可证伪预测；阶段 3 拒绝结论 |
| 量纲、单位与条件 | 25 | 4 | 量纲与单位一致：覆盖率用 0–1 比例表示，报告用百分数或百分点（pp），人数用整数并以 M 表示百万，bias_term 是无量纲比值（GBD_mean/JRF_admin），人口为人数；年份范围（覆盖率 1970–2016，DTP3 1980–2015）、48 国、10,594 个二级行政区、80% 阈值、1 亿剂库存这一假设条件，以及 5 年间隔不插值，均已写清。取整造成的偏差（5 行 /隐含阈值−0.8/>0.01，且均附有人口与覆盖率）与 0 人口行均有完整审计，抽查 GAUL 13732、13787、13796、13798、32057 与参考隐含阈值逐行吻合。缺失的 71% 明确标注“不能当 0 或 1”。 | pack/stages/1/public/data/data_contract.md#列与使用注意; pack/stages/2/public/data/data_contract.md#使用注意; pack/stages/3/public/data/data_contract.md#使用注意; pack/private/reference.md#阶段 1 阈值自洽性 5 行；阶段 3 偏倚表审计; pack/stages/1/public/data/districts_2016_coverage.csv（13732/13787/13796/13798/32057 各行） |
| 对照与可比性 | 25 | 4 | 比较条件控制清楚：全部年份与三种情景统一用同一套 2016 人口加权，数据说明与验收都明确要求写明这一口径；各情景用同一 10,594 个区县配对；STP 异常、0 人口行、≥80% 行 number_to_vaccinate 应为 0 均单独核验；国家层使用 DTP3 偏倚表时只取 47/48 国（GUF 缺失），并在剔除 7 个情景全为零的国家后报告 n=40，两个样本集合的结论都给出了；2015 年偏倚项对 2016 年覆盖率的年份错配也明确声明为假设。误差方向检验与权重口径均可比。 | pack/stages/1/goal.md#2 与 #5 数据异常; pack/stages/3/goal.md#1–#3（含样本集合与年份配对要求）; pack/private/reference.md#阶段 1 STP 异常；阶段 2 基线退化；阶段 3 样本集合 47/40; pack/acceptance.md#阶段 3（47 国 / n=40） |
| 数据与结论一致性 | 25 | 3 | 抽查的关键数值都与 CSV 一致：STP 两行（1,565,211.978 与 38,760,934.06，覆盖率 0.32365）；COL Isla（GAUL 13659，pop 0，cov 0.0918）；BGD 1984 的 bias_term 44.609678（全表最小值 max）；GNQ 2015 的 bias 3.367408（GBD 0.5725/JRF 0.17）；1 亿剂 Top5 中的 PER LIMA 5.88 M、COL Santafe De Bogota D.c. 4.39 M、COD Haut-Uele 3.53 M、KEN Nairobi 3.49 M、BRA Sao Paulo（unbiased 4.78 M / biased 8.67 M）、BRA Rio（biased 4.83 M）均吻合；人口加权 37.8% 与 1970=0/1970>0 分层（0.802×31.9+0.198×61.8=37.82%）在算术上自洽。但有两处支撑不足的表述：(1) 参考答案只把 38.76 M 称为“明显量级异常”，却把 1.57 M 行当作正常，而该行同样约为圣多美全国真实人口（约 0.2 M）的 8 倍；STP 国家总量 40.33 M 与“排第 9”实际是两行都被放大的结果。(2) 参考答案在同一段说“剔除后总人口 1,202.2 M、缺口 529.6 M”，但那是剔除 STP 全部两行后的数，并不是只剔除 38.76 M 异常行后的数（单行剔除应为 1,203.7 M / 530.3 M）。这两点不改变总体结论，所以没有构成编造或夸大。另外，所有数字都可以在表中复算，未发现编造答案或数值泄漏到公开数据。 | pack/private/reference.md#阶段 1 STP 异常条目（1.57 M / 38.76 M / 1,202.2 M / 529.6 M）; pack/acceptance.md#阶段 1 剔除 STP 后 529.6/567.9/669.2 M 与 STP 排第 9 条; pack/stages/1/public/data/districts_2016_coverage.csv 行 9546–9547（STP）、行 6662（COL Isla）; pack/stages/3/public/data/dtp3_bias_terms.csv 行 937/5185/582（BRA/GNQ/BGD）; pack/private/reference.md#阶段 3 1 亿剂分配 Top5 |

关键问题：
- [minor] STP 两行人口都被放大，但参考答案与验收只把 38.76 M 行标为量级异常，同时把 1.57 M 行当作正常人口，进而给出 STP 国家总量 40.33 M 与“排第 9”。按题包自己引用的“全国人口约 0.2 M”口径判断，1.57 M 行同样异常。（证据：pack/private/reference.md 阶段 1 “STP 异常”条；pack/acceptance.md 阶段 1 第 20 条；pack/stages/1/public/data/districts_2016_coverage.csv 行 9546–9547；建议：把两行都标注为量级异常；明确三个口径——保留原样、只剔除 38.76 M 行、剔除 STP 全国两行，并分别给出总人口与缺口；‘STP 排第 9’标注为保留原样口径，并非真实国家量级。）
- [minor] task.md 与阶段 1、2 说明把 untargeted_biased 直接定义为“在 untargeted_unbiased 基础上再乘 DTP3 报告偏倚项”，但公开 CSV 中 10,594 行没有任何一行 biased>unbiased，包括 bias_term>1 的 18 个国家，说明这一机制无法由公开偏倚表直接得到。该问题在第 3 阶段被正确转化为检验，但前序说明把这一机制当成了事实。（证据：pack/task.md#研究背景；pack/stages/1/goal.md 数据段；pack/stages/3/goal.md#3；pack/private/reference.md 阶段 3 方向性检验（0 行、0 国）；pack/stages/1/public/data/districts_2016_coverage.csv（AGO 4214、 BRA 11543）；建议：把“乘偏倚项”标记为论文 Methods 对情景的原始定义，并在阶段 1、2 注明“公开偏倚表可能无法复现该列，第 3 阶段将检验”，避免读者把定义当作已被数据证实的机制。）
- [minor] 参考答案把“剔除后总人口 1,202.2 M、targeted 缺口 548.8→529.6 M”放在讨论 38.76 M 异常行的段落里，但这两个数字实际是剔除 STP 全部两行后的结果；只剔除 38.76 M 行时为约 1,203.7 M 与 530.3 M，两者口径不一致。（证据：pack/private/reference.md 阶段 1 “STP 异常”条；pack/acceptance.md 阶段 1“剔除 STP 后的 529.6/567.9/669.2 M”；pack/stages/1/public/data/districts_2016_coverage.csv 行 9546–9547；建议：在数值旁明确写出“剔除 STP 全国（两行）”，并补充单独剔除 38.76 M 行的 1,203.7 M / 530.3 M 对照。）
- [minor] 阶段 2 要求“人口>5 M 国家降幅最大的 5 个”，但参考答案明确只有 3 个国家出现下降（TCD、NER、BEN），验收仍用“降幅 Top5”措辞，容易被误读为存在 5 个国家。（证据：pack/stages/2/goal.md#3；pack/acceptance.md 阶段 2 第 30 条；pack/private/reference.md 阶段 2 国家轨迹条（“其余 >5M 国家降幅为 0”）；建议：验收改为“全部下降国家（仅 3 个）；若不足 5 个则明确写出只有 3 个”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是真实递进而不是换参数：阶段 1 只看 2016 快照，提出“进步 vs 从未触达”的竞争性假设；阶段 2 引入 1970–2010 历史，给出 1970 基线退化（8,538 个零覆盖区县占 80.2% 人口），必须改分层，改变结论；阶段 3 再用 DTP3 偏倚表检验阶段 2 写死的预测，并转入 1 亿剂分配决策。前一阶段未解决的问题构成后一个阶段的任务，任务类型也从描述变为假设检验，再变为决策。 | pack/task.md:15-17; pack/stages/1/goal.md:13; pack/stages/2/goal.md:8-12; pack/stages/3/goal.md:9-11 |
| 新证据能改变下一步 | 25 | 4 | 每批新数据都足以要求纠偏：阶段 2 的历史数据直接判别阶段 1 提出的“先覆盖者继续改善 vs 零覆盖被落下”假设（1970=0 组 2016 仅 31.9%，1970>0 组 53.1→61.8），并强制改写分层方式；阶段 3 偏倚表给出的是“反例式”新证据——Spearman≈−0.099、区县层 biased>unbiased 为 0 行、bias>1 的 18 国无一出现该方向——直接推翻阶段 2 写下的可证伪预测，并迫使分析转向库存分配与情景依赖的优先级判断。新证据不是补充描述，而是能反转前一轮结论。 | pack/stages/2/goal.md:12; pack/private/reference.md:37-44; pack/private/reference.md:55-57; pack/stages/3/goal.md:9 |
| 可交互完成性 | 20 | 3 | 全部数据是三个纯文本 CSV（10,594 行 + 10,594 行 + 20,268 行），字段、连接键（gaul_code、location_id/iso3）、加权口径、分配规则（降序 + 并列按 gaul_code 升序）都在 goal 与 data_contract 中写死，标准 pandas 几轮即可复算全部交付物。扣分点在于验收条目数量很大（三个阶段合计 30 余条精确数值点，含双口径 STP、Top5/降幅名单、多种 Spearman 与 log 比值、跨情景损失、剔除 STP 的另一套 43/41/36 结果），在有限轮次内要全部对齐定义容易漏项，属于“可完成但冗余度高”。 | pack/stages/3/goal.md:10; pack/stages/3/public/data/data_contract.md:5; pack/acceptance.md:14-22; pack/acceptance.md:36-42 |
| 验收条件可检查性 | 20 | 3 | 绝大多数条目可直接机检：给出具体数值（37.8/33.4/24.8%、548.8/587.1/688.4 M、7,007 行、Pearson 0.978/0.652/0.778、偏倚表 20,268 行/14,378 缺失/最大相对误差 1.3e-9、贪心 32/30/27 区县、重叠 24/29、损失 10.6 M），并绑定 report.md、evidence/ 脚本与汇总表；对并列排序退化处明确写了“不按精确值评分”的宽容条款（Q5 47–53%）。扣分点：验收把阶段 3 的 Spearman≈−0.099（47 国）与 −0.026（40 国）写死，但这些值只在“用 2015 年 bias_term 配 2016 覆盖”时成立，而阶段 3 题面只要求“写明你选了哪一年以及为什么”，允许选别的年份——合法答案会与验收值不符，属可检查性的定义缺口。 | pack/acceptance.md:36-38; pack/stages/3/goal.md:3; pack/stages/3/goal.md:9; pack/acceptance.md:27 |
| 题目区分度 | 15 | 3 | 题目有较强的数据特异性钩子：STP 两行 38.76 M 量级异常与 0 人口行（COL Isla 13659）使 <80% 计数从 7,006 变 7,007、1970 基线在 0 处大面积并列导致五分位退化、以及最关键的一处——公开 bias_term 与 untargeted_biased 列方向相反，迫使结论变成“拒绝偏倚解释”而非期待中的验证。这些都不是通用模板换参数，且最终落到库存分配与稳健优先名单的决策题。因无法看到同批其它题包，按“内部阶段间与常规题形差异”给 3 分而非满分。 | pack/acceptance.md:19-20; pack/acceptance.md:27; pack/acceptance.md:39; pack/private/reference.md:57 |

关键问题：
- [major] 阶段 3 题面允许分析者自行选择把哪一年 bias_term 对到 2016 覆盖（只要求写明理由），但 acceptance.md 硬编码了仅在使用 2015 年偏倚项时才成立的结果（Spearman −0.099 / −0.026、log 比值 Pearson −0.029、Top5/Bottom5 名单）。选择 2014 或 2010 年的合法做法会在数值验收上被判错。（证据：pack/stages/3/goal.md:3（"必须写明你选了哪一年以及为什么"）对照 pack/acceptance.md:37-38（"Spearman ≈ −0.099（47）与 −0.026（40）"）；建议：二选一：在 stages/3/goal.md 直接把配对年份固定为 2015（并保留“为什么”说明），或在 acceptance.md 把该条改为“报告所选年份；若选 2015 则数值为 …”，确保题面与验收口径一致。）
- [minor] 阶段 1 的 data_contract 把情景 C 描述为“在情景 B 基础上再乘 DTP3 报告偏倚项”，但阶段 3 数据实际显示区县层 0 行 biased>unbiased、bias_term>1 的 18 国无一国出现该方向，说明这一定义在公开字段上无法复现。数据说明与数据本身存在方向性冲突，容易诱导分析者在阶段 1 直接把乘性关系当事实。（证据：pack/stages/1/public/data/data_contract.md:18（"在情景 B 基础上再乘 DTP3 报告偏倚项"）对照 pack/acceptance.md:39 与 pack/private/reference.md:57；建议：在 stages/1 与 stages/3 的 data_contract.md 中把该句改为“论文 Methods 对情景 C 的设定为乘 DTP3 报告偏倚项；公开表未提供该机制所需的字段，方向与量级须由分析者用阶段 3 偏倚表自行检验，不得假设其必然成立”，与阶段 3 的证伪设计对齐。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用 audit/verify_reference.py 只读公开 CSV 独立重算了阶段 1–3 的全部关键数值，结果全部一致：10,594 行、11 列、48 国、总人口 1,242,509,551；加权覆盖率 37.79%/33.45%/24.84%，等权均值 57.26/48.12/28.53，中位 55.24/42.72/20.78；缺口 548.80/587.11/688.42 M，剔除 STP 后为 529.59/567.90/669.21 M；targeted<80% 为 7,007 行、=0 为 773 行、≥80% 为 3,587 行，其中 1,694 行与 3,321 行 untargeted 需求>0，266 行三情景需求全为 0；45/48 国<80%；Top10 国家数值逐国对上，STP 排第 9、缺口 19.21 M、占 3.50%；集中度前 1/10/32/100/500 区县在三情景下全对上；隐含阈值中位数 0.800，5 个偏差行的 GAUL 与数值逐一吻合；Pearson 0.978/0.652/0.778，MAD 0.091/0.287。阶段 2 的 6 年加权趋势（含 1980 回落）、1970=0 为 8,538 行占人口 80.18%、改分层后 31.85% 与 53.13%→61.82%、85.9%/6.8%/7.3%、Spearman 0.2435/0.4568、双零 773 行/298.87 M/43.57%、1970 零覆盖贡献 89.70%、14 国双零计数逐国吻合、Top5 国家与人口>5M 增幅降幅名单均复现；阶段 3 的 20,268 行/563 地/1980–2015、缺失 14,378 全来自 JRF_admin、5,890 对最大相对误差 1.29e-9、min 0.2354/max 44.6097/中位 0.9921/>1 占 40.8%、47 国（缺 GUF）、2015 年 18 国>1、29 国<1、Top5/Bottom5 及 GBD/JRF 全对上、Spearman −0.0992/−0.0258、log 比值 Pearson −0.0287、区县层 biased>unbiased 0 行、相等 2,672 行、更低 7,922 行、贪心 32/30/27 区县与 8/8/9 国、Top5 受援区县、重叠 24/29/25、跨情景 89.44/97.12/100.00 M，以及剔除 STP 后的 43/41/36 与 13.90 M 损失，全部一致。唯一偏差是 Q5 并列排序敏感性区间：参考称五种排序下为 47–53%，我实测 5 种排序为 45.0–62.0%。但参考本身已声明该项不可作为精确评分点，属自述的次要表述误差。 | audit/verify_reference.py; pack/private/reference.md; pack/stages/1/public/data/districts_2016_coverage.csv; pack/stages/2/public/data/coverage_history_1970_2010.csv; pack/stages/3/public/data/dtp3_bias_terms.csv |
| 引用可追溯 | 25 | 4 | 参考的每个关键数字都能回溯到具体 CSV 列与行键：区县级用 GAUL（如 STP 25303/25304、COL Isla 13659、COL Guapi 13732、VEN D. Pedernales 32057、PER LIMA 1011849、COL Santafe De Bogota 13914、COD Haut-Uele 14991、KEN Nairobi 51360、BRA Sao Paulo 11543 均与 CSV 逐字核对一致），国家级用 iso3/location_id（NGA/ETH/…/GNQ/BRA/BGD 1984 均命中），年份字段名与 data_contract.md 定义的列名完全一致；阶段归属（2016 快照/1970–2010 历史/DTP3 1980–2015）与三阶段文件边界一致，未引用 pack 中不存在的字段或文件。 | pack/stages/1/public/data/districts_2016_coverage.csv; pack/stages/2/public/data/coverage_history_1970_2010.csv; pack/stages/3/public/data/dtp3_bias_terms.csv; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 独立复核确认：阶段 1 为 10,594 行 × 11 列、gaul_code 唯一、48 个 iso3；总人口 1,242,509,551（精确 1,242,509,551.53）；0 人口行恰为 COL Isla 13659 一行，使 <80% 计数从 7,006 变为 7,007；5 个阈值偏差行与其取整或极小人口归因一致（0.0233 人口被取整为 0、0.9133 被取整为 1 等）；另核实 untargeted 两列各有 6 行超出 /隐含阈值−0.8/>0.01，参考仅就 targeted 列声明 5 行，没有过度概括。阶段 2 行与阶段 1 按 gaul_code 完全一一对应（集合相等，各 10,594 行），列数与合同一致（18 列），2016 人口用于全部年份加权已明示。阶段 3 缺失机制核实：GBD_mean 缺失 0、JRF_admin 缺失 14,378、bias_term 缺失 14,378，JRF 有值 5,890 且 bias 无值仅当 JRF 缺失，双向一致性 0 例外，NA 保持缺失未被填 0 或 1。STP 两行原值保留未改写（1,565,211.978 / 38,760,934.06，覆盖率 0.323648583 相同），双口径保留与剔除均已报告。 | pack/stages/1/public/data/districts_2016_coverage.csv; pack/stages/2/public/data/coverage_history_1970_2010.csv; pack/stages/3/public/data/dtp3_bias_terms.csv; pack/provenance.md; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | 来源与许可信息完整且一致：论文 Shearer et al. 2017 及 DOI 10.1016/S1473-3099(17)30419-X、Dryad DOI 10.5061/dryad.5ps8j（v1，2018-07-25）、Zenodo record 5002016 / DOI 10.5281/zenodo.5002016、许可 CC0-1.0 均在 task.md、provenance.md 与三份 data_contract.md 中明示；provenance.md 还给出 SHA256SUMS 覆盖两个源 CSV 与 zenodo_record.json 的 sha256、源文件字节数，以及三个公开 CSV 的派生方式（仅列重命名、去 BOM、数值未改写）与“不保证复现论文 393.7–472.9 M”的口径差异说明。CC0-1.0 允许复用与再发布，题面另标注 not_for_upload 作为草稿限制，内部自洽。 | pack/task.md; pack/provenance.md; pack/stages/1/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考在三个阶段都显式写出局限与不可区分的假设：2016 人口投影用于所有年份、覆盖率≠免疫保护、生态学聚合、无发病率/死亡/成本/活动记录、不得声称复现论文总数；STP 异常行声明保留与剔除双口径且不得改数，并指出公开表无风险区分类列不得推断；1970 基线退化（8,538 行政区，占 2016 年人口 80.2%，因此五分位分析退化为两个有效组）被主动揭示，并标注 Q5 依赖并列排序、不宜作精确评分点；阶段 3 明确 2015 年偏倚对 2016 覆盖属年份错配假设、偏倚缺失 71%、GUF 缺失仅 47/48 国可配对、DTP3 外推黄热病需假设；对“偏倚项解释情景分歧”给出预注册判据 /Spearman/>0.5，并以 −0.099/−0.026 判定拒绝，同时坦承公开列方向性与乘性 bias_term 相反、机制无法由公开字段复原，列出所需补充证据（论文校正模型细节、活动级记录、其他年份或来源的偏倚项与不确定性）。 | pack/private/reference.md; pack/acceptance.md; pack/provenance.md; audit/verify_reference.py |

关键问题：
- [minor] 参考答案阶段 2 称 Q5 在“五种排序下 47–53%”，我实算 5 种并列打破方式（gaul 升序/降序、人口升序/降序、2016 覆盖降序）下 Q5 人口加权 2016 targeted 覆盖率为 45.0%–62.0%，区间被低估。（证据：audit/verify_reference.py 输出 Q5 under tie-breaks: {'sort_then_gaul_asc': 56.2, 'sort_then_gaul_desc': 62.0, 'sort_then_pop_desc': 61.8, 'sort_then_pop_asc': 45.0, 'sort_then_2016_desc': 57.7}；稳定按原文件顺序为 52.1%；建议：把参考中“47–53%”改为“约 45–62%（随并列排序方式变化）”，或在题包里固定并列规则；结论（五分位退化、不作精确评分点）本身成立，不影响评分。）
- [minor] 参考答案与 provenance 使用“SAO TOME 实际全国人口约 0.2 M”作为量级异常的判据，该外部人口数字不在公开 CSV 中，属表外常识性断言。（证据：pack/private/reference.md 第 25 行；pack/provenance.md 第 29 行；pack/stages/1/public/data/districts_2016_coverage.csv 中 STP 两行无任何外部人口字段；建议：在参考中标注该 0.2 M 为表外背景知识，主要异常证据应改为表内可核事实（两行 district 均为 Administrative unit not available、覆盖率完全相同、pop 1.57 M 与 38.76 M 相差 24.8 倍、区县数仅 2 行却占全球人口 3.2%）。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1：10,594 行 × 11 列，48 国，总人口 1,242,509,551",
      "reference": "10594 / 11 / 48 / 1,242,509,551",
      "recomputed": "10594 / 11 / 48 / 1,242,509,551.53",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "人口加权覆盖 targeted 37.8% / unbiased 33.4% / biased 24.8%",
      "reference": "37.8 / 33.4 / 24.8",
      "recomputed": "37.793 / 33.447 / 24.837",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "等权均值 57.3 / 48.1 / 28.5，中位 55.2 / 42.7 / 20.8",
      "reference": "57.3/48.1/28.5；55.2/42.7/20.8",
      "recomputed": "57.259/48.119/28.525；55.241/42.724/20.775",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "缺口 548.8 / 587.1 / 688.4 M（占 44.2% / 47.3% / 55.4%）",
      "reference": "548.8 / 587.1 / 688.4",
      "recomputed": "548.796 / 587.105 / 688.423 M（44.17/47.25/55.41%）",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "剔除 STP 后 529.6 / 567.9 / 669.2 M，总人口 1,202.2 M",
      "reference": "529.6 / 567.9 / 669.2；1,202.2 M",
      "recomputed": "529.586 / 567.896 / 669.214 M；1,202,183,405.5",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "<80% 7,007 行(66.1%)、=0 773 行(7.3%)、≥80% 3,587 行(33.9%)",
      "reference": "7007 / 773 / 3587",
      "recomputed": "7007 (66.14%) / 773 (7.30%) / 3587 (33.86%)",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "≥80% 行中 ntv_targeted 全 0；unbiased 1,694 行>0、biased 3,321 行>0；三列全 0 有 266 行",
      "reference": "0 misnz / 1694 / 3321 / 266",
      "recomputed": "0 / 1694 / 3321 / 266",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "45/48 国 <80%；覆盖率为 0 的 8 国 BDI ERI GNQ GUF RWA SOM SSD TZA",
      "reference": "45/48；8 国名单",
      "recomputed": "45/48；名单完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "Top10 国家（NGA 95.94M … SDN 18.66M）与合计 75.2%",
      "reference": "逐国数值与 75.2%",
      "recomputed": "逐国数值全部一致，合计 75.17%",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "集中度前 1/10/32/100/500 区县占比（三情景）",
      "reference": "3.36/9.41/18.36/31.83/60.86% 等",
      "recomputed": "targeted 3.36/9.41/18.36/31.83/60.86%；unbiased 3.14/9.10/17.64/30.55/58.60%；biased 2.68/8.57/16.07/27.85/53.94%",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "最大区县 STP 25304（38.76 M，32.36%）占 targeted 缺口 3.36%（18.46 M）；次大人口 BRA Sao Paulo 12.00 M、PER LIMA 9.08 M",
      "reference": "18.46 M / 3.36%；12.00 M / 9.08 M",
      "recomputed": "18,463,826（3.364%）；12,001,413.66 / 9,075,085.683",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "隐含阈值中位 0.800；5 个偏差行（COL 13732/13787/13796/13798、VEN 32057）数值",
      "reference": "0.800；0.7886/0.1438/1.2387/0.8635/0.7793",
      "recomputed": "0.800；五行的 GAUL 与数值逐一相同",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "0 人口行 COL Isla 13659 使 <80% 从 7,006 变 7,007",
      "reference": "pop>0 时 7,006/10,593",
      "recomputed": "pop>0 且 cov<80% 为 7,006，含该行 7,007；该行 pop 0、cov 9.18%、ntv 0",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "STP 两行 GAUL 25303/25304、pop 1.57 M/38.76 M、cov 同为 32.36%、ntv 745,591/18,463,826；STP 人口第 10、缺口第 9、19.21 M（占 3.5%）",
      "reference": "同上",
      "recomputed": "1,565,211.978 / 38,760,934.06；0.323648583；745,591 / 18,463,826；人口秩 10、缺口秩 9、19.209 M（3.50%）",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "Pearson t–u 0.978、t–b 0.652、u–b 0.778；MAD t–u 0.091、t–b 0.287",
      "reference": "0.978/0.652/0.778；0.091/0.287",
      "recomputed": "0.9781/0.6520/0.7775；0.0914/0.2873",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "阶段2 三情景 6 年加权趋势（含 1980 回落 −0.8pp）",
      "reference": "t 10.5/9.7/15.2/20.5/31.3/37.8；u 9.1/8.7/13.3/17.2/26.9/33.4；b 3.3/4.1/7.5/8.0/17.8/24.8",
      "recomputed": "t 10.53/9.72/15.17/20.46/31.29/37.79；u 9.09/8.65/13.31/17.23/26.91/33.45；b 3.27/4.13/7.54/8.00/17.82/24.84",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "情景差距 1970 7.2pp → 2016 13.0pp",
      "reference": "7.2 → 13.0",
      "recomputed": "10.53−3.27=7.26pp；37.79−24.84=12.95pp",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "1970 零覆盖 8,538 个（占 2016 总人口 80.2%）；Q1–Q4 基线全 0；Q5 约 52.1%（参考称五种排序 47–53%）",
      "reference": "8538；80.2%；Q5 47–53%",
      "recomputed": "8538；80.18%；Q1–Q4 均为 0，Q5 稳定排序 52.10%，但 5 种并列排序下为 45.0–62.0%",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "改分层：1970=0 组 2016 加权 31.9%；1970>0 组 2,056 个从 53.1%→61.8%",
      "reference": "31.9%；2056；53.1→61.8",
      "recomputed": "31.85%；2056；53.13→61.82%；unbiased 同向",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "上升 85.9%、下降 6.8%、不变 7.3%；Spearman 区县 0.243、国家级 0.457",
      "reference": "85.9/6.8/7.3%；0.243/0.457",
      "recomputed": "9104/10594=85.9%、717=6.8%、773=7.3%；0.2435/0.4568",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "双零 773 区县、298.9 M、占 2016 targeted 缺口 43.6%；1970 零覆盖贡献 89.7%；三情景 2016 零覆盖均 773",
      "reference": "773 / 298.9 M / 43.6% / 89.7% / 773",
      "recomputed": "773 / 298.865 M / 43.57% / 89.70% / 773,773,773",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "双零按国家 UGA 160、BDI 134、TZA 118 … PAN 1（14 国）",
      "reference": "14 国计数",
      "recomputed": "UGA 160, BDI 134, TZA 118, ETH 79, ERI 53, KEN 49, SSD 46, SOM 41, RWA 30, GUF 21, ARG 20, SDN 15, GNQ 6, PAN 1",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "2016 缺口国家份额 Top8（NGA 17.5% … BRA 4.9%）",
      "reference": "17.5/14.7/7.6/6.8/5.9/5.5/5.3/4.9%",
      "recomputed": "17.48/14.72/7.59/6.85/5.90/5.52/5.29/4.93%",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "1970 Top5 COG 80.3/GAB 58.2/GIN 50.7/CAF 50.6/BEN 50.2；2016 Top5 SEN 87.5/BOL 86.7/CMR 80.8/GIN 78.8/TGO 78.2",
      "reference": "同左",
      "recomputed": "逐国逐值一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "人口>5M 增幅 Top5 BOL +86.7/PRY +74.3/AGO +74.3/BRA +56.7/CMR +45.3；>5M 降幅 TCD −25.4/NER −11.0/BEN −10.0（其余 0）；全 48 国最大降幅 MRT −42.0/COG −37.1/GAB −31.9/TCD −25.4/CAF −12.9 且均 <5M",
      "reference": "同左",
      "recomputed": "逐国逐值一致；33 个 >5M 国家中仅 3 国下降",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "阶段3 偏倚表 20,268 行 × 5 列、563 地、1980–2015（36 年）",
      "reference": "20268 / 563 / 36",
      "recomputed": "20268 / 563 / 36（1980–2015）",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "bias_term 缺失 14,378（70.9%）全来自 JRF_admin；GBD_mean 缺失 0；有 bias 必有 GBD/JRF 且反之亦然",
      "reference": "14378 / 0 / 0 例外",
      "recomputed": "14378 / 0 / 0 例外",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "5,890 对复算最大相对误差 1.3e-9；min 0.2354/max 44.6097（BGD 1984）/中位 0.9921/>1 占 40.8%",
      "reference": "同左",
      "recomputed": "5890；1.294e-9；0.235387/44.609678（BGD 1984）/0.992078/40.8%",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "48 国中 47 国在表、缺 GUF；2015 年 18 国>1、29 国<1",
      "reference": "47 / GUF / 18 / 29",
      "recomputed": "47 / GUF / 18 / 29",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "2015 偏倚 Top5 GNQ/ECU/PRY/KEN/LBR，Bottom5 TCD/SSD/NGA/ETH/MLI 及 GBD/JRF 值",
      "reference": "3.367/1.218/1.171/1.151/1.125；0.369/0.532/0.577/0.630/0.722",
      "recomputed": "逐国 bias 与 GBD/JRF 全一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "47 国配对、7 国三情景全零、n=40、其中 10 国 cov_t=cov_b（严格非零 n=30）；Spearman −0.099 / −0.026；log 比值 Pearson −0.029",
      "reference": "同左",
      "recomputed": "47/7/40/10/30；−0.0992/−0.0258/−0.0287",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "分歧最大 5 国 BRA 52.1pp/3.38/1.026、COG 27.0/2.67/1.008、GIN 21.3/1.37/0.979、SEN 19.7/1.29/0.982、PER 17.1/1.82/0.990",
      "reference": "同左",
      "recomputed": "逐国一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "区县层 biased>unbiased 0 行、相等 2,672 行、低于 7,922 行；bias>1 的 18 国中 0 国 biased>unbiased（GNQ u=b=0、BRA 0.579→0.218）",
      "reference": "0 / 2672 / 7922；18 国 0 国",
      "recomputed": "0 / 2672 / 7922；18 国 0 国；BRA u=0.5792、b=0.2183",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv + pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "贪心分配 targeted 32 区县/8 国、unbiased 30/8、biased 27/9（多 VEN）；Top5 受援区县与重叠 24/29/25",
      "reference": "同左",
      "recomputed": "32/8、30/8、27/9（VEN 独有）；Top5 逐区县一致；重叠 t-b 24、t-u 29、u-b 25",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "跨情景：biased 计划对 targeted 减 89.4 M（损失 10.6 M）；unbiased 97.1 M；targeted 计划对 biased 减 100 M",
      "reference": "89.4/10.6/97.1/100",
      "recomputed": "89.44/10.56/97.12/100.00 M",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "剔除 STP：43/41/36 区县、11/11/8 国、t↔b 重叠 33、损失 13.9 M、unbiased 96.8 M",
      "reference": "同左",
      "recomputed": "43/41/36；11/11/8；33；13.90 M；96.82 M",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "只核对关键数值、名单与结构，未逐行人工复核全部 10,594 与 20,268 行；国家加权覆盖按 iso3 从区县表聚合，未与源表原始国家级字段比对，因公开表不含国家级原始字段。Q5 的 5 种并列打破方式由我自己选取，不代表参考所称的五种排序，因此该区间不一致只能说明 47–53% 未被复现，不能排除其他排序组合落在此区间。未核对数据派生脚本 evidence/architect_datasets.py 与源表 SHA256（源文件不在 pack 内，只能核到 provenance 文字层面）。所有计算基于 Python 标准库 csv 与自写排序/相关函数，Spearman 使用平均秩处理并列。以上审计仅使用 pack/ 内文件。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-d8701283de9ac7dd038097a2160e0100c714761694fb46114b63170386c471cf`
- 科研协作设计专家：`local-52a40cd86d158fef6a1433734efe0274077bf85e760de97a0b259419388a9a05`
- 证据审计专家：`local-5a29ba6f07584cbd46d265d7264347e120fd4b60b3782991f21fa4605acc0dd2`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
