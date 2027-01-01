# 题包评审报告：yf_coverage_scenario_gap / 20270101-1904-yf_coverage_scenario_gap-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:06:16+08:00 · 完成：2027-01-01T19:06:16+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | revise | 题包数据真实、数值可复算且高度自洽（关键指标逐项与 CSV 吻合、无编造与泄漏），但阶段 3 以 2015 单年偏倚项直接乘性检验的零结果宣称“偏倚项不能解释情景列”，属于超出数据支持的机制性否证，需改为限定表述并补充多年偏倚/活动年记录的判据，另有收敛判据与 STP 口径标注等小问题。 |
| 科研协作设计专家 | 90.0 | revise | 三阶段的研究链条真实递进，新证据能够推翻上一阶段的假设，验收条件也高度可核对；但验收条件和参考名单中的 UGA 与三情景名单自相矛盾，数据说明又把一个能被公开数据否定的“乘偏倚项”机制写成事实，因此需要修订后再入库。 |
| 证据审计专家 | 92.5 | revise | 参考数值几乎全部可由公开数据独立复现，引用与来源/许可/局限披露扎实，但需修正稳健优先名单误把 UGA 列为三情景核心（实际未进入任何贪心名单）以及 STP 对加权覆盖率影响方向的表述。 |

- **总分：90.0 / 100**（三角色等权平均，最低角色 87.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 研究问题真实（Shearer et al. 2017 的三种覆盖情景与 80% 缺口，检索与预注册式判据清晰），阶段 1 要求提两个相互竞争的可证伪假设、阶段 2 把阶段 3 预测写成 /Spearman/>0.5 的判据、阶段 3 给出拒绝条件，都属于可证伪的科学问题，未见明显学科错误（覆盖率按“曾接种比例”定义、80% 阈值与单剂次黄热病疫苗语境相符、明确禁止把生态学聚合外推到个体）。扣分点在于阶段 3 的假设检验的可操作化本身预设了“偏倚项按当年 bias_term 乘性校正”的单一函数形式，而情景列显然由历次活动的偏倚累积生成，因此判据与假设机制之间存在错配，削弱了假设的可检验性。 | pack/task.md#三阶段; pack/stages/2/goal.md#6 改写下一步问题; pack/stages/3/goal.md#3 偏倚项能否解释情景分歧; pack/private/reference.md#阶段3 方向性检验与拒绝结论（第 53–57 行） |
| 量纲、单位与条件 | 25 | 4 | 单位/量纲完整一致：覆盖率为 0–1 比例、人口为 2016 投影人数、`number_to_vaccinate_*` 为整数剂次、阈值固定 80%、库存固定 1 亿剂；明确指出 `number_to_vaccinate` 取整导致 5 行隐含阈值偏离 0.8 并逐行给出复算值（如 COL Guapi pop 26.3657/cov 0.1438/ntv 17→隐含 0.7886；Bahia Solano pop 0.0233→取整为 0），与 CSV 实际值完全吻合；缺失机制（`JRF_admin` 缺失导致 `bias_term` 缺失 14,378/20,268 = 70.9%）、`bias_term = GBD_mean/JRF_admin`（GNQ 0.5724594/0.17=3.3674）均与 `dtp3_bias_terms.csv` 复算一致；2015 年偏倚对 2016 覆盖的年份错配被明确写为假设而非表内事实。 | pack/stages/1/public/data/data_contract.md#使用注意; pack/stages/1/public/data/districts_2016_coverage.csv（GAUL 13659/13732/13787/13796/13798/32057 行）; pack/stages/3/public/data/dtp3_bias_terms.csv（GNQ 2015 行）; pack/stages/3/public/data/data_contract.md#使用注意 |
| 对照与可比性 | 25 | 4 | 三种情景在同一 10,594 个 GAUL 区县、同一 2016 年人口加权口径下比较，可比性有保障；历史年份统一用 2016 人口加权这一点被反复声明为数据口径（不是历史人口）；STP 两行（GAUL 25303 pop 1.565M / 25304 pop 38.76M，覆盖率同为 32.36%）给保留/剔除双口径而不改数；0 人口行 COL Isla（GAUL 13659）单独指出其对 <80% 计数的影响（7,006→7,007）；偏倚分析明确 47/48 国（GUF 全缺）以及 n=47/40/30 三套样本集合；国家级与区县级方向性检验都做了。唯一小的可改进处是 STP 的“剔除该国两行”与“剔除 38.76M 异常行”两个口径在文字上未严格区分（见 critical_issues）。 | pack/stages/1/public/data/districts_2016_coverage.csv（STP 25303/25304、COL 13659 行）; pack/private/reference.md#阶段1 STP 异常与阶段3 剔除 STP 双口径; pack/stages/2/public/data/data_contract.md#使用注意（2016 人口加权所有年份）; pack/stages/3/public/data/dtp3_bias_terms.csv（无 GUF 记录） |
| 数据与结论一致性 | 25 | 3 | 抽查的关键数值都能被公开 CSV 复算验证：STP 两行人口/覆盖/需接种数一致（745,591+18,463,826=19.209M，548.8−19.21=529.6M；STP 排第 9、占 3.5% 缺口）、5 个阈值偏差行的隐含阈值逐行吻合、BRA Sao Paulo 覆盖率 0.5524/0.4016/0.0779 与 GNQ/CIV 等偏倚值一致、1970=0 组 80.2% 人口 × 31.9% + 1970>0 组 × 61.8% 正好回推到 2016 加权 37.8%，说明按基线分层的加权覆盖（31.9% / 61.8%）与整体 37.8% 自洽，未见编造或答案泄漏（leak marker 只在 reference）。但结论层面有过度外推：由 2015 年单年 bias_term 与情景分歧不相关（ρ≈−0.099/−0.026）以及“bias>1 国 0 个出现 biased>unbiased”直接得出“拒绝：外部偏倚项不能解释该情景列”，超出了数据能支持的范围——观察到的原列方向（偏倚项<1 的 CIV 2015 bias=0.877、BRA 2015 bias=1.026，导致 biased 覆盖率分别约为 unbiased 的 0.96 与 0.38 倍，偏倚项越大降幅越大的关系呈多层次累积状态）恰好提示该情景列是用历年/活动年偏倚逐次折减生成，单年乘性检验必然得零；reference 自己也写了“机制无法由公开字段复原、需活动级记录”，前后表述不完全一致。 | pack/private/reference.md#阶段1 阈值自洽性与 STP 异常（第18–25行）; pack/private/reference.md#阶段2 改分层（第36–38行）; pack/private/reference.md#阶段3 情景分歧检验与方向性检验（第53–57行）; pack/stages/1/public/data/districts_2016_coverage.csv（BRA Sao Paulo 11543、CIV 14900/14911 行）; pack/stages/3/public/data/dtp3_bias_terms.csv（CIV 2015=0.876856、BRA 2015=1.025677 行） |

关键问题：
- [major] 阶段3 的结论“拒绝：外部偏倚项不能解释该情景列”超出数据支持范围。其依据是 2015 单年 bias_term 与国家级 cov_t−cov_b 的 Spearman≈−0.099/−0.026，以及“bias_term>1 的 18 国中 0 国出现 biased>unbiased”。但这两项检验都预设了“情景列只用 2015 当年 bias_term 做一次乘性/除性校正”的函数形式，而公开列的实际结构与之不符：CIV 2015 bias=0.877（<1）、BRA 2015 bias=1.026（≈1），两者的 biased 覆盖率仍分别降到 unbiased 的 0.96 与 0.38 倍，说明折减量来自活动年/历年的偏倚累积，与 2015 单年值必然弱相关。因此该检验只能判定“预注册的乘性预测不成立”，不能判定“偏倚项不解释情景差异”，否则会把一个真实机制误判为被否证。（证据：pack/private/reference.md 第 55–57 行；pack/stages/3/public/data/dtp3_bias_terms.csv（CIV 2015 bias_term=0.876855198，BRA 2015 bias_term=1.025677167）；pack/stages/1/public/data/districts_2016_coverage.csv（CIV 14900：u=0.38622339/b=0.371464069；BRA 11543：u=0.401583685/b=0.077871786）；建议：把结论改为限定式表述：只判定“以 2015 单年 bias_term 直接乘性校正的预注册预测被拒绝”，并指出当前数据无法区分“偏倚项逐年累积作用于情景列”与“情景列不依赖偏倚项”；另外补做一个不依赖函数形式的说明性检查（例如多年 bias_term 的均值/累积乘积）与判断阈值，同时保留“需活动级接种记录、逐年偏倚与论文校正模型细节才能复原该列”。）
- [minor] 用区县/国家级 Spearman 秩相关（0.243/0.457）作为“不是简单追赶/收敛”的主要判据不够严谨：秩相关低既可能来自追赶（低基线者上升更快），也可能来自发散，无法单独判别收敛；reference 自身给出的分层结果（1970=0 组 2016 加权 31.9% vs 1970>0 组 53.1%→61.8%，组间差 53.1pp→29.9pp）与“发散”表述方向相反（差距缩小但零覆盖组绝对水平仍极低）。（证据：pack/private/reference.md 第 37–38 行；pack/stages/2/goal.md 第 9 行；建议：改用与收敛定义一致的判据：beta 收敛（1970>0 组内 Δcov 与 1970 基线的关系）、组间差变化（53.1→29.9pp）与 773 个持续零覆盖区县并存，据此写成“部分追赶 + 大面积从未触达”，并保留 Spearman 作为“排名重排”的证据而非收敛判据。）
- [minor] STP 的两种口径在文字上混用：异常行影响的分析写成“剔除后总人口 1,202.2 M、缺口 548.8→529.6 M”，这实际是剔除 STP 全部两行（含 1.57M 的正规行，缺口 19.21 M）；若只剔 38.76 M 那一行（缺口 18.46 M），总人口应为 1,203.7 M、缺口 530.3 M。即“异常行的影响”被高报了约 0.75 M 缺口与 1.57 M 人口。（证据：pack/private/reference.md 第 11 行与第 25 行；pack/stages/1/public/data/districts_2016_coverage.csv 第 9546–9547 行（STP 25303 pop 1,565,211.978 / ntv 745,591；25304 pop 38,760,934.06 / ntv 18,463,826）；建议：把“异常单行（25304）”与“整个 STP 国家两行”明确区分为两套口径并各自给出总人口/加权覆盖/缺口数值，避免把国家剔除口径当作异常行影响。）
- [minor] 1 亿剂贪心分配隐含“1 剂 = 1 人、且需接种人数即为所需剂次”的假设，这一前提在题面/参考答案中未被显式写出（虽与黄热病单剂次免疫规划相符）；此外分配直接沿用含 STP 异常行与覆盖率为 0 人口行（COL Isla）的 2016 人口投影，未说明 0 人口行在排序中的处理。（证据：pack/stages/3/goal.md 第 4 条分配规则；pack/stages/3/public/data/data_contract.md#使用注意；pack/private/reference.md 第 59–65 行；建议：在分配规则处补一句“按单剂次免疫规划，1 剂对应 1 人，且采用 2016 人口投影，不含损耗/冷链”；并说明 0 人口区县需求为 0、自动排到末尾不影响名单。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是同一条研究链上的递进，不是换参数重复：阶段 1 对 2016 年快照做审计，并提出两个相互竞争、可证伪的假设；阶段 2 引入 1970–2010 年历史数据，把问题从“缺口在哪里”推进到“缺口从何而来”，并在发现 1970 年基线大量为 0、五分位分层失去区分度后改用分层比较；阶段 3 用外部 DTP3 偏倚表检验阶段 2 预先写明的可证伪预测，并把结果用于库存分配决策。阶段 2 第 6 步还明确要求改写阶段 3 要回答的问题和判定标准。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 每批新数据都实际改变了下一步研究：阶段 2 的历史数据暴露出 1970 年覆盖率为 0 的区县有 8,538 个，导致按 1970 年覆盖率做五分位分析失去区分度，分析者必须改为按 1970 年覆盖率为 0 和大于 0 分成两组比较，并把“66% 区县 <80%”从“进展缓慢”改写为“大面积从未触达，加上少数国家倒退”；阶段 3 的偏倚表把阶段 2 的预测变成可检验条件（/Spearman/>0.5），而实际观测接近 0；方向性检验还显示 bias>1 的国家反而出现 biased<unbiased，因此可以拒绝“偏倚项解释情景分歧”的假设，并把结论转向“需要接种活动级记录或校正模型细节”。 | pack/stages/2/goal.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 所有交付物都能只用三份 CSV 和 pandas/numpy 脚本算出；数据量小（10,594 行和 20,268 行），不需要外部工具或网络；规则也固定得足够明确，包括 80% 阈值、按需求降序且并列时按 gaul_code 升序的贪心分配、用 2015 年偏倚项配 2016 年覆盖率的假设，因此可以在有限轮次内完成。但工作量偏重：阶段 3 一个阶段就要完成偏倚表审计、国家级聚合、两种相关度量、区县与国家两层方向性检验、三种情景各一次贪心分配，再按保留或剔除 STP 跑两套口径，并计算名单重叠和跨情景损失；阶段 2 还包含点名列表和剔除最大区县的敏感性分析。分析者需要在有限轮次内一次写对脚本，容错空间较窄。 | pack/stages/3/goal.md; pack/stages/2/goal.md; pack/stages/3/public/data/data_contract.md |
| 验收条件可检查性 | 20 | 3 | 验收条件大多可以逐项核对，并且落到报告、可复现代码、汇总表和具体数值上，包括行数、人口加权覆盖率、缺口、中位隐含阈值、Pearson 与 Spearman、名单重叠数以及保留或剔除 STP 的两套口径；对于依赖并列排序的值（如 Q5 的 47–53%），验收条件也注明不按精确值评分，因此可检查性很强。但清单中有一条与参考答案自相矛盾：acceptance.md 和 private/reference.md 都把 UGA 列为三种情景 1 亿剂分配名单中的核心国家，而 reference 自己列出的三情景受援国家集合（targeted 和 unbiased 各 8 国，包含 BRA、COD、COL、ETH、KEN、NGA、PER、STP；biased 的 9 国再加 VEN）并不包含 UGA。按数据复算会得到与验收条件冲突的结果，导致无法判定通过。 | pack/acceptance.md; pack/private/reference.md; pack/stages/3/goal.md |
| 题目区分度 | 15 | 4 | 任务把性质不同的多个问题串在同一套真实公共卫生数据上：核查覆盖情景的语义与阈值规则是否自洽、缺口的地理集中度、基线退化后的历史分解、用外部偏倚项做可证伪检验，以及在库存约束下比较多情景分配损失。数据本身还带有特异性发现，例如 STP 两行存在约 28 倍量级差异的异常人口、0 人口行、5 行取整偏差、偏倚项缺失 71% 且无法复现情景列，因此同一数据集很难通过更换参数复用到其他题目，题目形态也不是“换个国家或年份”的重复题。 | pack/task.md; pack/provenance.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |

关键问题：
- [major] 验收条件与参考答案都把 UGA 列为“无论情景如何都出现在 1 亿剂分配名单中的核心国家”，但参考答案给出的三情景受援国家集合中并不包含 UGA：targeted 和 unbiased 均为 BRA、COD、COL、ETH、KEN、NGA、PER、STP，biased 在此基础上再加 VEN。按该任务包自身的贪心分配规则复算，无法得到 UGA，因此这一条验收条件无法满足。（证据：pack/acceptance.md 第 42 行“给出跨情景稳健优先国家/区县名单（如 NGA ETH KEN UGA COD COL PER）”；pack/private/reference.md 第 60–62 行的三情景国家清单和第 66 行“核心为 NGA、ETH、KEN、UGA、COD、COL、PER”；pack/stages/3/goal.md 第 5 步“出现在全部三种情景的 1 亿剂名单中”。；建议：先在公开数据上复算三种情景下 1 亿剂分配名单中的国家集合，再把 acceptance.md 第 42 行与 reference.md 第 66 行的稳健核心名单改成与三情景名单一致：或者去掉 UGA，或者补充说明它在什么口径或阈值下才会进入；同时保留“仅在某情景进入者（VEN、部分 BRA 区县）”的表述。）
- [major] 公开数据说明把 untargeted_biased 描述为“在 untargeted_unbiased 的基础上再乘 DTP3 报告偏倚项”，但表中全部 10,594 行都满足 biased 小于或等于 unbiased；并且 bias_term>1 的 18 个国家中，有 0 个国家出现 biased>unbiased。例如 GNQ 的 bias 为 3.367，但 u 和 b 都为 0。任务说明断言了一个机制，而分析者用公开数据就能否定它；按任务说明推理会得到自相矛盾的结果，只能通过“公开表无法复现该情景列”来化解。（证据：pack/stages/1/public/data/data_contract.md 第 18 行“情景 C：在情景 B 基础上再乘 DTP3 报告偏倚项”；pack/stages/3/goal.md 第 3 步的方向性检验；pack/private/reference.md 第 57 行“区县层 0 行 biased>unbiased、2,672 行相等、7,922 行更低……公开列不是简单的‘乘 bias_term’方向”。；建议：把两阶段的 data_contract.md 以及 task.md 第 17 行对 untargeted_biased 的描述改成“论文口径中经 DTP3 报告偏倚调整的情景，方向与量级以表中列为准，不可由公开 bias_term 逐国直接复算”，并在阶段 3 goal 第 3 步预先说明这是一个待检验的数据自洽性问题，避免把尚未成立的机制写成表内事实。）
- [minor] 阶段 3 的重复工作量较高：任务要求同时报告保留或剔除 STP 的两套口径，因此除偏倚表审计外，所有计算（三种情景的贪心分配、名单重叠、跨情景损失、稳健名单）都要各跑两遍；验收还要求给出 43/41/36 个区县、t↔b 重用 33、损失 13.9 M 等第二套精确数值。在有限轮次中，分析者容易只完成保留 STP 的口径，而漏掉剔除 STP 的口径。（证据：pack/stages/3/goal.md 第 4 步“给出对 STP 异常行（38.76 M 人口那一行）的处理方案（保留 / 剔除），并同时报告两种口径下的结果”；pack/acceptance.md 第 41 行“并给出剔除 STP 双口径（43/41/36 区县、t↔b 33、损失 13.9 M）”。；建议：把第二套口径的验收要求降级为“至少报告剔除 STP 口径下的区县数、主名单重叠数、跨情景损失三个关键量”；或者在阶段 3 goal 中限定剔除口径只重算与分配相关的指标，不重复相关性和方向性检验。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 绝大多数关键数值可用独立脚本从公开 CSV 精确复现（总分人口 1,242,509,551、三情景加权覆盖 37.79/33.45/24.84%、缺口 548.80/587.11/688.42 M、Top10、集中度、阈值自洽 5 行、STP 双口径、Pearson 0.978/0.652/0.778、历史趋势、1970 零覆盖 8,538、持续零覆盖 773/298.9 M/43.6%、89.7%、国家轨迹、DTP3 20,268 行/缺失 14,378/5,890 对/最大相对误差 1.29e-9、47 国/18>1/29<1、Spearman −0.099/−0.026/−0.029、方向 0/2672/7922、贪心 32/30/27、重叠 24/29/25、跨情景 89.4 M 与损失 10.6 M、剔除 STP 43/41/36 与 33 重叠、13.9 M 损失）。但有一处决策相关事实错误：参考答案第 66 行称 UGA 是“无论情景都在 1 亿剂名单中的核心”，而按公开数据以规定贪心规则重算，UGA 在三情景贪心名单中均未出现，三国名单交集为 BRA/COD/COL/ETH/KEN/NGA/PER/STP，不含 UGA；另第 25 行称 STP 异常“使全球人口加权覆盖率被抬高”，实际保留 STP 使加权覆盖率 37.975%→37.793%（被拉低）。 | audit/verify_reference.py; audit/verify_extra.py; audit/verify_output.txt; pack/stages/1/public/data/districts_2016_coverage.csv; pack/stages/2/public/data/coverage_history_1970_2010.csv; pack/stages/3/public/data/dtp3_bias_terms.csv |
| 引用可追溯 | 25 | 4 | 每个关键数字都能对应到明确的公开文件与字段；区县级引用附 GAUL 码（如 25304、13732、13786/13796/13798、32057、13659），国家级引用附 ISO3，年份与情景列名在 data_contract.md 中定义；三份 CSV 结构、列名、行数与引用一致。 | pack/stages/1/public/data/districts_2016_coverage.csv; pack/stages/2/public/data/coverage_history_1970_2010.csv; pack/stages/3/public/data/dtp3_bias_terms.csv; audit/verify_output.txt |
| 数据完整性 | 20 | 4 | 行数/列数（10,594×11、10,594×18、20,268×5）、48 国、10,594 唯一 gaul_code、阶段 1/2 gaul 集合完全一致、563 个 location_id×36 年、缺失 14,378 全部来自 JRF_admin（机制例外 0）、NA 不当作 0/1、0 人口行与 STP 异常双口径、取整导致的 5 行阈值偏差——全部独立复算与 provenance 一致；参考答案与 provenance 对行数、缺失、去重、单位的描述无矛盾。 | audit/verify_output.txt; pack/provenance.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 来源与许可 | 15 | 4 | 来源与许可完整：论文 DOI 10.1016/S1473-3099(17)30419-X、Dryad 10.5061/dryad.5ps8j（v1，2018-07-25）、Zenodo record 5002016（10.5281/zenodo.5002016）、CC0-1.0、SHA256 清单与文件大小，并说明绑定关系与派生方式；满足 CC0 的署名/来源标注要求。 | pack/provenance.md; pack/task.md |
| 不确定性与局限 | 10 | 4 | 局限披露充分且具体：覆盖率≠免疫保护、生态学聚合、2016 人口用于全部加权、偏倚表缺失 71% 且止于 2015 的年份错配假设、DTP3 外推假设、贪心非最优、STP 异常与 0 人口行、明确不得宣称复现论文 393.7–472.9 M；对“公开偏倚表无法复现该情景列”给出所需外部证据清单；情景分歧检验给出样本集合（47/40/30）与拒绝判据。 | pack/private/reference.md; pack/provenance.md; pack/acceptance.md |

关键问题：
- [major] 阶段 3 稳健优先名单结论错误：参考答案第 66 行称“无论情景都在 1 亿剂名单中的核心为 NGA、ETH、KEN、UGA、COD、COL、PER（及异常行 STP 25304）”，但按公开数据与规定贪心规则（降序、并列 gaul 升序）独立重算，UGA 在 targeted/untargeted_unbiased/untargeted_biased 三张 1 亿剂名单中均未出现；三国国家交集为 BRA、COD、COL、ETH、KEN、NGA、PER、STP。该错误位于最终决策结论且与自己的第 60–62 行名单内部矛盾。（证据：audit/verify_extra.py 输出：targeted UGA present: False; untargeted_unbiased UGA present: False; untargeted_biased UGA present: False; country intersection: ['BRA','COD','COL','ETH','KEN','NGA','PER','STP']；audit/verify_output.txt 第 139–145 行；pack/private/reference.md 第 66 行；建议：将稳健核心名单改为实际三情景交集 BRA、COD、COL、ETH、KEN、NGA、PER（加异常行 STP 25304），删除 UGA 或改为“UGA 仅在就近尾部、本例未进入 1 亿剂名单”；同步修正 acceptance.md 第 42 行的示例名单以免误导。）
- [minor] STP 异常行对人口加权覆盖率的方向描述反了：参考答案第 25 行称保留 STP 使“全球人口加权覆盖率与总缺口被抬高”，实际保留 STP 使加权覆盖率由 37.975% 降到 37.793%（STP 覆盖率 32.4%<整体），仅总人口与总缺口被抬高。（证据：audit/verify_output.txt 第 9、15 行：含 STP targeted 加权 37.7931%，剔除 STP 37.9752%；缺口 548.7957 M vs 529.5863 M；建议：改为“使总人口与总缺口被抬高、人口加权覆盖率被略微拉低（37.98%→37.79%）”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 10,594 行×11 列，48 国，10,594 唯一 gaul，总人口 1,242,509,551",
      "reference": "10594×11, 48, 10594, 1242509551",
      "recomputed": "10594×11, 48, 10594, 1242509551.53",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "人口加权覆盖 targeted/unbiased/biased = 37.8/33.4/24.8%",
      "reference": "37.8/33.4/24.8",
      "recomputed": "37.793/33.448/24.837",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "等权均值 57.3/48.1/28.5%，中位 55.2/42.7/20.8%",
      "reference": "57.3/48.1/28.5; 55.2/42.7/20.8",
      "recomputed": "57.259/48.119/28.525; 55.241/42.724/20.775",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "缺口 548.8/587.1/688.4 M，占人口 44.2/47.3/55.4%",
      "reference": "548.8/587.1/688.4",
      "recomputed": "548.796/587.105/688.423 M; 44.17/47.25/55.41%",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "剔除 STP 后 529.6/567.9/669.2 M，总人口 1,202.2 M",
      "reference": "529.6/567.9/669.2; 1202.2 M",
      "recomputed": "529.586/567.896/669.214 M; 1202.183 M",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "覆盖率<80% 7,007 行（66.1%）；=0 773；≥80 3,587（33.9%）；≥80 行 targeted 需接种全 0；≥80 中仅 266 行三列全 0；>0 人口时 7,006",
      "reference": "7007/773/3587/0/266/7006",
      "recomputed": "7007/773/3587/all0/266/7006",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "45/48 国<80%；覆盖率 0 的 8 国 BDI ERI GNQ GUF RWA SOM SSD TZA",
      "reference": "45/48, 8 国名单",
      "recomputed": "45/48, ['BDI','ERI','GNQ','GUF','RWA','SOM','SSD','TZA']",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "Top10 缺口国家数值（NGA 95.94 M 等）及合计 75.2%",
      "reference": "NGA 95.94/ETH 80.81/.../SDN 18.66; 75.2%",
      "recomputed": "全部一致，累计 75.178%",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "集中度前 1/10/32/100/500：3.36/9.41/18.36/31.83/60.86%（及三情景全部）",
      "reference": "3.36/9.41/18.36/31.83/60.86",
      "recomputed": "3.36/9.41/18.36/31.83/60.86（三情景全部一致）",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "最大区县 STP 25304 pop 38.76 M，单行占 3.36%（18.46 M）；次大人口 Sao Paulo 12.00 M、LIMA 9.08 M",
      "reference": "25304 38.76M/3.36%/18.46M",
      "recomputed": "25304 pop=38,760,934.06, share=3.3644%, ntv=18,463,826; Sao Paulo 12.001M; LIMA 9.075M",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "隐含阈值中位 0.800；5 行偏离（13732/13787/13796/13798/32057）",
      "reference": "0.800; 5 行",
      "recomputed": "0.80000005; 5 行数值一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "0 人口行 COL Isla 13659 cov 9.18% 使 <80% 计数 7,006→7,007",
      "reference": "13659",
      "recomputed": "COL Isla 13659 pop 0 cov 0.0918 ntv 0；<80 且 pop>0 为 7,006",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "情景 Pearson 0.978/0.652/0.778，平均绝对差 0.091/0.287",
      "reference": "0.978/0.652/0.778; 0.091/0.287",
      "recomputed": "0.9781/0.6520/0.7775; 0.0914/0.2873",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "阶段2 三情景六年加权趋势全部数值及 1980 回落",
      "reference": "10.5/9.7/15.2/20.5/31.3/37.8 等",
      "recomputed": "三情景全部一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv"
    },
    {
      "claim": "1970 零覆盖 8,538 区县占 2016 人口 80.2%；Q1–Q4 基线 0、Q5 约 52.1%",
      "reference": "8538, 80.2%, Q1-Q4 0, Q5 52.1",
      "recomputed": "8538, 80.179%, Q1-Q4 0.00%, Q5 52.10%",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv"
    },
    {
      "claim": "分层：1970=0 组 2016 加权 31.9%；1970>0 组 2,056 个 53.1%→61.8%",
      "reference": "31.9%; 2056; 53.1→61.8",
      "recomputed": "31.9%; 2056; 53.1→61.8（unbiased 方向相同）",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv"
    },
    {
      "claim": "上升/下降/不变 85.9/6.8/7.3%；Spearman 区县 0.243、国家 0.457",
      "reference": "85.9/6.8/7.3; 0.243/0.457",
      "recomputed": "85.94/6.77/7.30; 0.2435/0.4568",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv"
    },
    {
      "claim": "双零 773 区县、298.9 M、占缺口 43.6%；1970 零覆盖贡献 89.7%；三情景 2016 零覆盖均 773",
      "reference": "773; 298.9M; 43.6%; 89.7%; 773×3",
      "recomputed": "773; 298.865M; 43.567%; 89.699%; 773/773/773",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv"
    },
    {
      "claim": "双零国家计数 UGA 160、BDI 134、TZA 118 等 14 国",
      "reference": "UGA 160...PAN 1（14 国）",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/coverage_history_1970_2010.csv"
    },
    {
      "claim": "1970 Top5 COG 80.3/GAB 58.2/GIN 50.7/CAF 50.6/BEN 50.2；2016 Top5 SEN 87.5/BOL 86.7/CMR 80.8/GIN 78.8/TGO 78.2",
      "reference": "如上",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "人口>5M 增幅/降幅国家列表及全部国家最大降幅 MRT −42.0 等",
      "reference": "BOL +86.7...; TCD -25.4...; MRT -42.0",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "DTP3 表 20,268×5、563 地点、1980–2015 36 年；缺失 14,378（70.9%）全来自 JRF_admin；5,890 对最大相对误差 1.3e-9；min 0.2354/max 44.6097/中位 0.9921/>1 40.8%",
      "reference": "同左",
      "recomputed": "20,268×5; 563; 36 年; 14,378/14,378（机制例外 0）; 5,890; 1.294e-9; 0.2354/44.6097/0.9921; 40.81%",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "48 国中 47 国在表、GUF 缺失；2015 年 18 国>1、29 国<1；Top5/Bottom5 数值",
      "reference": "47/48, GUF; 18/29; GNQ 3.367...TCD 0.369...",
      "recomputed": "完全一致（含 GBD/JRF）",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "分歧检验 Spearman 47 国 −0.099、40 国 −0.026；log 比值 Pearson −0.029；7 国三情景全 0；严格非零 30 国",
      "reference": "-0.099/-0.026/-0.029; 7; 30",
      "recomputed": "-0.09915/-0.02581/-0.02868; 7 国; 30",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "分歧最大 5 国 BRA 52.1pp/3.38/1.026 等",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "方向性：区县 biased>unbiased 0 行、相等 2,672、< 7,922；bias>1 的 18 国中 0 国 biased>unbiased",
      "reference": "0/2672/7922; 0",
      "recomputed": "0/2672/7922; 0/18",
      "status": "matched",
      "source": "pack/stages/3/public/data/dtp3_bias_terms.csv"
    },
    {
      "claim": "贪心分配 32/30/27 区县，8/8/9 国，Top5 名单，重叠 24/29/25，跨情景 89.4 M（损失 10.6 M）/97.1 M/100 M",
      "reference": "同左",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "剔除 STP 贪心 43/41/36、t↔b 33、损失 13.9 M、unbiased 96.8 M",
      "reference": "同左",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "稳健核心名单含 UGA（“无论情景都在 1 亿剂名单中”）",
      "reference": "NGA ETH KEN UGA COD COL PER（+STP 25304）",
      "recomputed": "UGA 不在三情景任一贪心名单；三国交集为 BRA/COD/COL/ETH/KEN/NGA/PER/STP",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    },
    {
      "claim": "STP 异常使全球人口加权覆盖率被抬高",
      "reference": "被抬高",
      "recomputed": "保留 STP 加权 37.793% < 剔除 37.975%，被拉低；仅总人口与总缺口被抬高",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/districts_2016_coverage.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_extra.py"
  ],
  "limitations": "仅使用 pack/ 下三份公开 CSV 复算，未接触 source_data/ 或论文原文，无法独立核验 DOI/CC0 元数据与源文件 SHA256（仅核对 provenance.md 内部一致性）；参考答案中未列出的主观判断/叙述性结论（如“情景选择把资源从谁转向谁”的价值判断）不做重算；未复现论文 393.7–472.9 M（公开表无风险区列，本就不可复现）；审计限于数值、行数、缺失、连接与规则执行，未检验参考答案未引用到的隐藏派生脚本。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-2ec1aa44ff8b01d9b6b7a98e36e55334be85d80a3c8cbe50507c4f5e5acb2610`
- 科研协作设计专家：`local-91b54b3053631f23ad1e85f3fa36858030f42a8f7b2dbca4515bfbbfdc1bfbb6`
- 证据审计专家：`local-facb373ef93347f221650b0621ea0e39d99e203881a3103aa2d2b506fa0d613a`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2027-01-01 说“开始执行计划”，批准 plan5.0 的 29 条自动化 Roll 题包
- 时间：2027-01-01T22:51:32+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
