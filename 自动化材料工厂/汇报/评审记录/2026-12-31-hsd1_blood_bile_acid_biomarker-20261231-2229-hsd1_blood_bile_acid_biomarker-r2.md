# 题包评审报告：hsd1_blood_bile_acid_biomarker / 20261231-2229-hsd1_blood_bile_acid_biomarker-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:30:04+08:00 · 完成：2026-12-31T22:30:04+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 研究问题真实可证伪、机制与对照设置符合 11β-HSD1 内分泌药理学，单位/条件标注完整，抽查数据与参考答案数值一致且结论方向保守（明确否定比值优于绝对值、剂量-反应与普遍 X/G7oxoLCA 编码），仅有浓度绝对标度未交叉核实与 README 泄露审计结论等轻微问题。 |
| 科研协作设计专家 | 100.0 | pass | 三阶段从横断面推进到配对干预，再推进到独立复现与分解，逐层推翻比值优越性与剂量–反应等直觉结论；验收条件数值化、可复算，数据审计与交互可完成性设计扎实，仅参考答案有一处关于队列 A 尿比值列的次要表述错误。 |
| 证据审计专家 | 100.0 | pass | 独立脚本从公开 CSV 重算参考答案三阶段全部关键数值、审计计数、配对/联表与 AUC/相关，逐项吻合，仅两处渐近 p 的连续性校正口径未声明，无 blocker。 |

- **总分：97.92 / 100**（三角色等权平均，最低角色 93.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：检验已发表的血 GUDCA/G7oxoLCA 比值能否在人体检测 11β-HSD1 药理抑制（AZD4017），并明确拆成可反驳的子命题（比值 vs 绝对浓度、是否存在剂量-反应、第二条 X/G7oxoLCA 是否同样有效、能否替代尿读数）。机制表述与领域一致：11β-HSD1 把 7-氧代石胆酸（底物）还原为 CDCA/UDCA（产物），抑制剂使底物蓄积故产物/底物比值下降；把尿 (5α-THF+THF)/THE 作为经典读数、尿 F/E 作为特异性阴性对照（主要反映肾脏 11β-HSD2）均符合内分泌药理学常识。两队列设计（健康男性 7 天 prednisolone 背景 vs IIH 女性 12 周）与数据绑定明确。 | pack/task.md#L5; pack/task.md#L7-L10; pack/stages/2/goal.md#L20-L22; pack/stages/3/goal.md#L21-L27 |
| 量纲、单位与条件 | 25 | 3 | 主要单位与条件完整：胆汁酸绝对浓度为 nM、AZD4017 为 µM、比值为无量纲；剂量 400 mg bid、prednisolone 20 mg qd、疗程 7 天与 12 周、NCT 编号、时间点 Visit.2/Visit.4（7 天）与 Baseline/12 weeks 均已写明；G7oxoLCA 最小值 0.04 nM=LLOD/2、AZD4017 的 0.05=LLOD/2 均明确标注并提示百分比变化对下限敏感，血清/血浆基质差异与 Pre-Teatment 拼写异常均标注。扣分点：`AZD4017 uM` 与原始 4_5.csv 的 µg/mL 列存在约 2.38 倍量级差，题包只声明“不做跨表换算”，因此结论中“Active 浓度 116–484 µM、效应已饱和”的绝对标度未经独立核实，属未解决的量纲不确定性。 | pack/provenance.md#L37; pack/stages/3/public/data/README.md#L20-L23; pack/private/reference.md#L164-L169 |
| 对照与可比性 | 25 | 4 | 对照与可比性设计清晰：双盲安慰剂对照、同一受试者前-后配对（明确禁止把 60/56 行当独立样本）、两队列不合并、基线随机化均衡检验（队列 A 血比值 p≈0.84）；干预条件在两臂间一致（队列 A 两臂均接受 20 mg prednisolone，仅 AZD4017/安慰剂不同）；阴性对照尿 cortisol/cortisone 无组间差异（p≈0.17）且被正确定性为特异性对照；S05 同配对内 Serum/Plasma 基质不一致被识别并给出排除后敏感性分析（比值 p≈0.0054、G7oxoLCA 仍显著、GUDCA 仍不显著）；S22/S05 尿值疑似结转/填补导致零差值对被识别，并说明尿 Wilcoxon 的 n=14/11 是零差值剔除而非缺失；队列 A 血清表按 Name（非 ID）联表、T16 缺失被识别。唯一轻微不足：队列 B 基线 GUDCA 存在不平衡（Placebo 均值约 218 nM vs Active 约 80 nM，主要由 S106=1087 nM 驱动），参考未讨论，但因分析基于个体配对变化，不影响主结论。 | pack/acceptance.md#L26; pack/acceptance.md#L32-L35; pack/stages/3/public/data/README.md#L49; pack/stages/3/public/data/cohort_b_plasma.csv（S05 Pre=Serum、S22/S05 尿值 363/60/67/0.35/1.67/0.17、S106 Pre GUDCA=1087.51）; pack/private/reference.md#L107-L109 |
| 数据与结论一致性 | 25 | 4 | 抽查公开 CSV 与参考答案一致：队列 A 基线血比值均值 567.1/中位 455.4、尿比值中位 0.894；队列 B 结构 56 行/29 人、Group 17/15/12/12、S19/S102 仅基线、S05 Pre=Serum、可配对 27 人（15/12）；队列 B G7oxoLCA Active 基线均值 0.1567→终点均值 4.234、Placebo 0.315→0.238 与参考一致；AZD4017 Active 12 周均值 287.385、中位 244.02、范围 115.76–483.51 完全吻合。结论方向保守且明确自我否定：不称“比值优于绝对浓度”（AUC 0.96/0.98 vs 0.83/0.81）、不称剂量-反应（合并 r≈−0.74 但 Active 组内 r≈−0.004）、指出 GCDCA/G7oxoLCA 在队列 B 组间不显著（p≈0.13）、指出 0.04 nM LLOD/2 与 0.05 替换值对百分比/AUC 的影响、并写出人群/性别/疗程/样本量/无临床终点的外推边界，未见夸大外推或编造数值。 | pack/stages/1/public/data/cohort_a_baseline.csv; pack/stages/3/public/data/cohort_b_plasma.csv; pack/private/reference.md#L118-L169; pack/private/reference.md#L173-L179; pack/acceptance.md#L38-L40 |

关键问题：
- [minor] AZD4017 浓度的绝对标度存在未解决的单位不确定性：公开表 `AZD4017 uM` 与原始 4_5.csv 的 µg/mL 列相差约 2.38 倍，题包只声明不做换算，但参考答案仍据此给出“116–484 µM 暴露范围、效应已饱和”的绝对量级陈述。（证据：pack/provenance.md#L37；pack/private/reference.md#L164-L169；建议：在阶段 3 目标中明确要求暴露-反应只作表内相对高低比较，并注明绝对 µM 未与原始单位交叉核实；或给出该列的来源口径说明。）
- [minor] 阶段 3 公开 README 的“结构要点（供审计）”直接给出结论性审计发现（S19/S102 仅基线、1 行 Serum、配对 Active 15/Placebo 12、S05 基质不一致、S22/S05 尿值相同），削弱了任务要求的“自己审计并发现异常”这一核心能力考察。（证据：pack/stages/3/public/data/README.md#L25；pack/stages/3/public/data/README.md#L49；pack/stages/3/goal.md#L10-L12；建议：公开 README 只保留列含义与规则性提示（如“低于 LLOD 置为 LLOD/2”），把具体异常行/受试者代码移到 private 参考。）
- [minor] 队列 B 基线 GUDCA 存在约 2.7 倍组间不平衡（Placebo 均值 218.3 nM vs Active 80.4 nM，主要由 S106=1087.51 nM 驱动），参考未提及；因主分析基于配对变化而不影响结论，但若解题者比较终点绝对值会产生误读。（证据：pack/stages/3/public/data/cohort_b_plasma.csv（S106 Baseline GUDCA=1087.51；Placebo Pre 12 行均值 218.33）；pack/private/reference.md#L122-L123；建议：在参考与阶段 3 目标中增加一行基线组间平衡说明，并要求以配对变化而非终点绝对值做组间比较。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段采用不同的设计问题，并非同一问题换参数重复：阶段 1 为队列 A 基线横断面，检查覆盖与随机化平衡、分布偏态和基线相关结构；阶段 2 为同一批 30 人的 Visit.2/Visit.4 配对干预，检查个体变化、组间与臂内检验、阴性对照，以及相关结构在干预后如何变化；阶段 3 新增独立队列 B 与队列 A 血清绝对定量，检查独立复现、把比值分解为分子和分母、计算 AUC 判别力、做暴露–反应分析，并给出整合结论。每一步都比上一步回答更难的问题：阶段 2 说明比值显著下降，阶段 3 转向比值优于绝对浓度吗、剂量–反应存在吗等更深层问题，并给出否定答案。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增资料都能明显促使研究者追问或纠正假设：阶段 1 的 r≈0.38 基线相关直接引出“下一步需要同一个体内的配对数据”；阶段 2 发现终点相关 r≈0.83 与全样本 r≈0.70 升高，促使研究者追问这种升高是否是组间分离造成的，并意识到缺绝对浓度、独立队列和暴露数据；阶段 3 的绝对定量数据把“比值优于绝对浓度”反过来否定（G7oxoLCA AUC 0.96/0.98 > 比值 0.83/0.81），GUDCA 绝对值组间不显著说明信号来自分母，GCDCA/G7oxoLCA 在队列 B 未复现（p≈0.13），合并相关 r≈−0.74 而 Active 组内 r≈0 则是典型的辛普森悖论。这些新证据会改变下一轮假设和结论，不只是增加样本量。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 所有数据均以本地 CSV 提供，且列名、联接键 Name、审计提示都在 README 中标注：S19/S102 只有单次访视、S05 的基质异常、ID 不是受试者键、Pre-Teatment 拼写、0.05 是 LLOD/2、0.04 是 LLOD/2。读取 CSV 只需标准工具，代码可以脚本化运行，一轮或数轮即可完成审计、配对、联接、检验、AUC 与暴露相关；交付物格式也在各阶段 goal 中写明（证据 CSV + 可复现代码 + 报告小节）。任务量虽大，但结构化程度高，在有限轮次内可以完成。 | pack/stages/3/public/data/README.md; pack/stages/3/goal.md; pack/stages/2/goal.md; pack/stages/3/public/data/cohort_a_serum_abs.csv |
| 验收条件可检查性 | 20 | 4 | acceptance.md 的每项验收条件都对应可复算的产物要素：报告、代码、证据 CSV、具体数值带容差（中位 455.4/IQR 300.3–675.2、p≈0.015、AUC 0.83/0.81、r≈−0.74 等）、样本口径与配对 n（30、60、56、58 行，可配对 27 人，Active 15/Placebo 12 或 14，尿 Wilcoxon 有效 n=14/11 的解释）、审计发现（S19/S102、S05、T16、ID 不是受试者键、Pre-Teatment 拼写）、检验方法声明与并列处理，以及对错误结论的明确判错（GCDCA 比值显著复现、剂量–反应、比值优于绝对值、把终点相关当替代性证据）。p 值实现差异也已说明以方向和显著性判定。 | pack/acceptance.md; pack/private/reference.md; pack/stages/3/goal.md |
| 题目区分度 | 15 | 4 | 该题包围绕单篇 2023 年 Br J Pharmacol 的公开数据集，重点不在于“做一次统计”，也不只是普通的前后对照，而是围绕生物标志物方法学训练：用底物/产物比值解释机制，把比值分解为分子和分母，识别 LLOD/2 截断与以 0.04 nM 为基线的百分比敏感，发现原表标签与拼写异常，使用样本级 ID 而非受试者键，拒绝将合并相关当作剂量–反应，识别终点相关由分组驱动。这些审计与反直觉结论的组合，与泛泛的“某药某标志物前后比较”题包差异明显，不像是通过换参数做成的重复题。 | pack/task.md; pack/provenance.md; pack/private/reference.md; pack/stages/3/public/data/README.md |

关键问题：
- [minor] 参考答案在判别力表中对队列 A 血清的尿比值 AUC 标注“—（该表无此列）”，但公开表 cohort_a_serum_abs.csv 表头实际含有 Urine.aTHF.THF.THE.ratio 等尿列，且阶段 3 任务明确要求在 AUC 比较中包含尿比值（证据：pack/private/reference.md 判别力表第 153 行；pack/stages/3/public/data/cohort_a_serum_abs.csv 表头；pack/stages/3/goal.md 第 4 条；建议：若要保留该比较，请补算队列 A 血清尿比值 AUC，或注明“本表尿比值与阶段 2 同源、不予重复计算”；同时把参考表该行说明改为“未计算”而非“无此列”。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用独立纯 Python 实现（无 scipy，手写 average-rank Spearman + t 近似 p、精确符号翻转 Wilcoxon、DP 精确 Mann-Whitney U、成对胜率 AUC）重算了参考答案三阶段全部关键数值：阶段 1 的 27 列×30 行统计量（mean/sd/median/Q1/Q3/min/max）、3 个 Spearman r/p、3 个基线 Mann-Whitney U/p；阶段 2 的 5 指标×2 组配对变化、中位百分比、下降>50% 计数、Wilcoxon 精确 p、UMW 组间 p、三条相关（0.3815/0.8340/0.6965）；阶段 3 的队列 B 配对 27 人全部指标、S05 排除敏感性（U=30/p=0.0054、G7oxoLCA p≈1e-5、GUDCA p=0.33）、AUC（0.9611/0.8278/0.6722/0.4111/0.9417 与 0.9810/0.8095/0.9048/0.5905）、队列 A 血清分解（+2343.75% / GUDCA p=0.0554）、暴露相关（r=-0.7413/p=9.7e-6/n=27；Active r=-0.0036/p=0.990；r=0.0857/p=0.761；队列 A V4 r=-0.7719/p=9.4e-7）以及活性浓度统计（均值 287.385、sd 122.099、中位 244.02、IQR 196.745–393.025、范围 115.76–483.51）。逐项完全一致（差异仅在展示舍入位）。仅两个渐近 p 值与我的连续性校正实现略有差别（队列 B GCDCA 比值 0.130 vs 0.137；队列 A 血清 GCDCA 比值 0.000208 vs 0.000226），属参考答案未做连续性校正的口径差异，且其同时给出了精确 p（0.1385、6.82e-05，均与我重算一致），结论不受影响。 | audit/verify_reference.py; audit/check_b_corr.py; pack/stages/1/public/data/cohort_a_baseline.csv; pack/stages/2/public/data/cohort_a_paired.csv; pack/stages/3/public/data/cohort_b_plasma.csv; pack/stages/3/public/data/cohort_a_serum_abs.csv |
| 引用可追溯 | 25 | 4 | 每个数值块都注明了来源文件、口径与样本量：阶段 1/2 明确指向 cohort_a_baseline.csv / cohort_a_paired.csv 的列名和 n=15/15、n=30；阶段 3 明确区分队列 B（56 行、配对 27 人=15/12）与队列 A 血清表（58 行、按 Name 联表后 29 人=15/14），并给出每个受试者/样本级证据（S05 基质异常、S19/S102 单次访视、S22 与 S05 尿值相同、T16/JTserum31-32 缺失、G7oxoLCA=0.04 为 LLOD/2 分别在队列 B 6 行与队列 A 血清 11 行、AZD4017=0.05 在 12 周 Placebo 12/12 与全部基线 29/29）。我按 Participant/Name 逐行核对，以上定位全部可复现；列名与拼写（Pre-Teatment、Urine.aTHF.THF.THE.ratio 与阶段 1/2 的 Urine.a.THF.THF.THE.ratio 差异）均指向真实单元格。 | audit/verify_reference.py; pack/stages/3/public/data/cohort_b_plasma.csv; pack/stages/3/public/data/cohort_a_serum_abs.csv; pack/stages/2/public/data/cohort_a_paired.csv |
| 数据完整性 | 20 | 4 | 数据审计项全部与重算一致：阶段 1 30 行×27 列、30 名受试者、Visit.2 only、Active15/Placebo15、0 缺失单元格；阶段 2 60 行、30 人每人 2 访视、0 缺失；队列 B 56 行×20 列、29 人、Active32/Placebo24 行、Group 17/15/12/12、Plasma55+Serum1(S05,Placebo,Pre)、Time Pre-Teatment29/Post-Treatment27、Visit Baseline29/12 weeks27、单次访视 S19/S102；队列 A 血清 58 行×18 列、58 唯一 Name、58 唯一 ID、全 Serum、Visit.2 29/Visit.4 29、Group 15/15/14/14、58/58 Name 可联回阶段 2、缺失 T16(JTserum31/32)。缺测/截断与零差值处理正确：G7oxoLCA=0.04 计 6 行(B)/11 行(A)，AZD4017=0.05 计 41 行(29 基线+12 后安慰剂)，尿比值 Wilcoxon 有效 n=14/11 且明确说明是剔除零差值对（S22、S05 尿值 363/60/67/0.35/1.67/0.17 前后完全相同）而非缺失；配对口径（分母用配对 27/29 而非 56/58 行）贯彻一致。单位与量级口径（nM 绝对值、AZD4017 uM 不跨表换算）与 provenance/README 一致。 | audit/verify_reference.py; pack/stages/3/public/data/README.md; pack/stages/2/public/data/README.md; pack/provenance.md |
| 来源与许可 | 15 | 4 | 参考答案与 task/provenance 均明确给出论文 DOI（10.1111/bph.16251）、数据集 Zenodo 8403032 DOI（10.5281/zenodo.8403032）、发布版本日期（2023-09-23）、许可 CC-BY-4.0（provenance 说明以 Zenodo API metadata.license.id 核对，related_identifiers isDerivedFrom 绑定论文）、原始文件前缀与 SHA256SUMS 完整性记录，以及派生操作的具体文件映射（26_2→阶段1/2、28_2→队列B、28_1 删空列→队列A血清）。已公开文件与 provenance 中的行列数、表头、拼写差异、（28_2 vs 4_5 浓度列约 2.38 倍差异）全部自洽。唯一局限是无法离线访问 Zenodo/DOI 页面复核许可与元数据本身，仅能核对题包内部一致性。 | pack/provenance.md; pack/task.md; pack/private/reference.md |
| 不确定性与局限 | 10 | 4 | 参考答案主动列明并量化局限：样本量小（配对 12–15）、未做多重比较校正、p 值仅供描述；明确标注 G7oxoLCA 0.04 nM=LLOD/2 使 +1525%/+2344% 百分比变化对下限极敏感并要求同时看绝对变化与 AUC；明确区分“合并相关/终点相关”与“组内相关”，指出 r=-0.74 与 r=-0.77 属分组混杂（安慰剂全为 0.05 替换值、Active 浓度高且比值低）而非剂量-反应；明确否定“比值优于绝对值”（0.96/0.98 vs 0.83/0.81）、“所有 X/G7oxoLCA 比值等价”（队列 B GCDCA 比值 p=0.130）、“血比值可替代尿读数”（基线 r=0.38；队列 B 基线 −0.39，已复算为 −0.3945 于 29 基线行）；指出两队列人群/性别/干预时长/背景治疗不可合并、S05 基质不一致与排除敏感性、S19/S102 单次访视、T16 缺 1 人、Pre-Teatment 拼写、28_2 与 4_5 浓度单位差异、无临床终点/无长期安全性/无机制实验，并说明临床替代需外部证据。无越界外推。 | pack/private/reference.md; audit/check_b_corr.py; pack/acceptance.md |

关键问题：
- [minor] 两处标注为“渐近”的 Mann-Whitney p 与连续性校正口径略有出入：队列 B GCDCA/G7oxoLCA 比值 U=59，参考答案 0.130，我的连续性校正渐近为 0.1367（无校正渐近 0.1305，精确 0.1385）；队列 A 血清 GCDCA/G7oxoLCA 比值 U=20，参考答案 0.000208，我的连续性校正渐近 0.000226（无校正渐近 0.000207，精确 6.82e-05）。参考答案未在该处声明是否加连续性校正（别处声明了“渐近+连续性校正”）。（证据：audit/verify_reference.py 输出：GCDCA.G7oxoLCA.ratio 队列B U=59 exact=0.13854 asym(cc)=0.13669；队列A血清 U=20 exact=6.8155e-05 asym(cc)=0.00022613；参考答案 two locations: 'U=59，p=0.130（渐近；精确 0.1385）' 与 'U=20，p=0.000208（渐近；精确 6.82e-05）'。；建议：统一写明渐近 p 是否含连续性校正（该两处应为无校正），或直接以精确 p 作为主报告值；结论（显著/不显著）不变。）
- [minor] 阶段 1 基线平衡表中 GCDCA.G7oxoLCA.ratio 一行的 Active/Placebo 中位数留空为“— —”，但这两个中位数可直接重算（Active 3329.867、Placebo 3799.633），且同表 U=118、p=0.8381 与我的计算一致。（证据：audit/verify_reference.py：Baseline MW GCDCA.G7oxoLCA.ratio medA=3329.867 medP=3799.633 U(A>P)=118 exact_p=0.8381。；建议：补上该行两个中位数（3329.9 / 3799.6），避免表格出现无法解释的空值。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1：30 行、30 受试者、Visit.2 only、Active15/Placebo15，无缺失",
      "reference": "30/30/Visit.2/15/15/0 missing",
      "recomputed": "30/30/{Visit.2}/15/15/0 missing",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段 1：GUDCA.G7oxoLCA.ratio mean 567.109 sd 424.913 med 455.375 Q1 300.292 Q3 675.164 min 121.5692 max 2200.0274",
      "reference": "567.109/424.913/455.375/300.292/675.164/121.5692/2200.0274",
      "recomputed": "567.109/424.913/455.375/300.292/675.164/121.5692/2200.0274",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段 1：Urine.a.THF.THF.THE.ratio mean 0.943 med 0.894；GCDCA ratio mean 4063.570 med 3632.782",
      "reference": "0.943/0.894；4063.570/3632.782",
      "recomputed": "0.943/0.894；4063.570/3632.782",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段 1：Spearman 血GUDCA vs 尿 r=0.3815 p=0.0375；GCDCA vs 尿 r=0.2681 p=0.1521；GUDCA vs GCDCA r=0.5671 p=0.00108",
      "reference": "0.3815/0.0375；0.2681/0.1521；0.5671/0.00108",
      "recomputed": "0.3815/0.03749；0.2681/0.15206；0.5671/0.0010845",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段 1：基线 MW U=107 p=0.8381（GUDCA比值）、U=118 p=0.8381（GCDCA比值）、U=80 p=0.1873（尿）",
      "reference": "107/0.8381；118/0.8381；80/0.1873",
      "recomputed": "107/0.8381；118/0.8381；80/0.1873",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段 2：60 行、30 人×2 visit、无缺失、Active15/Placebo15",
      "reference": "60/30×2/0 missing/15/15",
      "recomputed": "60/30×2/0 missing/15/15",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段 2：GUDCA比值 Active 均值 491.622→29.353、中位变化 −459.925、−95.06%、15/15、Wilcoxon 6.1e−05；Placebo 642.596→539.964、−104.335、−21.80%、4/15、0.5995",
      "reference": "491.622/29.353/−459.925/−95.06%/15/15/6.1e−05；642.596/539.964/−104.335/−21.80%/4/15/0.5995",
      "recomputed": "491.622/29.353/−459.925/−95.06%/15/15/6.10e−05；642.596/539.964/−104.335/−21.80%/4/15/0.5995",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段 2：尿 aTHF+THF/THE Active −91.95% 15/15 Placebo +12.69% 0/15；尿 cortisol/cortisone Active −12.24% Placebo +11.57%",
      "reference": "−91.95%/15/15/+12.69%/0/15；−12.24%/+11.57%",
      "recomputed": "−91.95%/15/15/+12.69%/0/15；−12.24%/+11.57%",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段 2：组间 MW U（GUDCA 54/p0.0145 精确；GCDCA 32/p≈0.0009 校正；尿aTHF 0/p≈3.4e−06；尿THF 13/p≈4.0e−05；cortisol 79/p=0.1736）",
      "reference": "54/0.0145；32/≈0.0009（精确0.00048）；0/≈3.4e−06（精确1.3e−08）；13/≈4.0e−05（精确4.8e−06）；79/0.1736",
      "recomputed": "54/0.014519；32/asym0.000906 exact0.000478；0/asym3.39e−06 exact1.29e−08；13/asym4.02e−05 exact4.81e−06；79/0.17361",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段 2：Spearman 血-尿 Visit.2 r=0.3815、Visit.4 r=0.8340（p≈1e−8）、全部 r=0.6965（p=6.4e−10）",
      "reference": "0.3815/0.0375；0.8340/≈1e−8；0.6965/6.4e−10",
      "recomputed": "0.3815/0.03749；0.8340/1.04e−08；0.6965/6.41e−10",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段 3 队列 B 审计：56 行×20 列、29 人、Active32/Placebo24 行、Group 17/15/12/12、Plasma55+Serum1(S05)、Pre-Teatment29、单次访视 S19/S102、配对 27 人(15/12)",
      "reference": "56/29/32-24/(17,15,12,12)/55+1(S05)/29/S19,S102/27(15,12)",
      "recomputed": "56/29/32-24/(17,15,12,12)/55+1(S05,Placebo,Pre-Teatment,Baseline)/29/S19,S102/27(15,12)",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 B：GUDCA比值 Active 861.215→43.111、−508.14、−95.41%、15/15、6.1e−05；Placebo 832.545→802.264、−61.73、−2.42%、1/12、0.7334；组间 U=31 p=0.0031 精确",
      "reference": "861.215/43.111/−508.14/−95.41%/15/15/6.1e−05；832.545/802.264/−61.73/−2.42%/1/12/0.7334；U=31/0.0031",
      "recomputed": "861.215/43.111/−508.140/−95.41%/15/15/6.10e−05；832.545/802.264/−61.730/−2.42%/1/12/0.7334；U=31/exact 0.0030944",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 B：G7oxoLCA Active +1525%（均值 0.157→4.234）、6.1e−05；Placebo +19.32%、0.6367；组间 U=173 p=5.1e−05 精确",
      "reference": "+1525%/0.157→4.234/6.1e−05；+19.32%/0.6367；U=173/5.1e−05",
      "recomputed": "+1525.00%/0.157→4.234/6.10e−05；+19.32%/0.6367；U=173/exact 5.18e−06",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 B：GUDCA Active +7.64% p=0.8040、Placebo +18.38% p=0.6221；组间 U=74 p=0.456 精确",
      "reference": "+7.64%/0.8040；+18.38%/0.6221；U=74/0.456",
      "recomputed": "+7.64%/0.80396；+18.38%/0.62207；U=74/exact 0.45586",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 B：GCDCA比值 Placebo 中位 −36.85% p=0.0269；组间 U=59 p=0.130（渐近；精确 0.1385）不显著",
      "reference": "−36.85%/0.0269；U=59/p=0.130（精确0.1385）",
      "recomputed": "−36.85%/0.026855；U=59/asym(cc) 0.13669 或 asym(no cc) 0.1305；exact 0.13854",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 B：尿 aTHF+THF/THE Active −81.61% 14/15（n=14）Placebo −1.37% 0/12（n=11）；组间 U=10.5 p=0.0001",
      "reference": "−81.61%/14/15/n=14；−1.37%/0/12/n=11；U=10.5/0.0001",
      "recomputed": "−81.61%/14/15/n=14；−1.37%/0/12/n=11；U=10.5/exact 1.599e−05, asym 1.158e−04",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "S05 排除敏感性：比值 U=30 p=0.0054；G7oxoLCA p≈9e−05；GUDCA p=0.33",
      "reference": "U=30/0.0054；≈9e−05；0.33",
      "recomputed": "U=30/exact 0.005376；exact 1.165e−05（asym 9.92e−05）；0.33018",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 A 血清表审计：58 行×18 列、58 唯一 Name/ID、全 Serum、Visit.2/4 各 29、Group 15/15/14/14、Treatment 30/28、58/58 联回阶段 2、缺 T16(JTserum31/32)、配对 29(15/14)",
      "reference": "58/58/58/Serum/29-29/15,15,14,14/30-28/58/58/T16 缺/29(15,14)",
      "recomputed": "58/58/58/Serum/29-29/15,15,14,14/30-28/58/58/JTserum31-32 缺/29(15,14)",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "队列 A 血清：G7oxoLCA Active 0.127→3.249、+2.30、+2343.75%、6.1e−05；Placebo +42.78% p=0.5328；GUDCA Active +73.12% p=0.0554；Placebo +26.41% p=0.9515",
      "reference": "0.127→3.249/+2343.75%/6.1e−05；+42.78%/0.5328；+73.12%/0.0554；+26.41%/0.9515",
      "recomputed": "0.127→3.249/+2343.75%/6.10e−05；+42.78%/0.53284；+73.12%/0.055359；+26.41%/0.95154",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "队列 A 血清组间：G7oxoLCA U=206 p≈1e−05；GUDCA U=124 p=0.425 精确；GUDCA比值 U=40 p=0.0037；GCDCA比值 U=20 p=0.000208（精确 6.82e−05）",
      "reference": "206/≈1e−05；124/0.425；40/0.0037；20/0.000208(精确6.82e−05)",
      "recomputed": "206/exact 3.09e−07 asym 1.15e−05；124/exact 0.42526；40/exact 0.0037044；20/asym(no cc) 2.07e−04 asym(cc) 2.26e−04 exact 6.816e−05",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "AUC：队列 B G7oxoLCA 0.9611、尿 0.9417、GUDCA比值 0.8278、GCDCA比值 0.6722、GUDCA 0.4111；队列 A 血清 G7oxoLCA 0.9810、GUDCA比值 0.8095、GCDCA比值 0.9048、GUDCA 0.5905",
      "reference": "0.9611/0.9417/0.8278/0.6722/0.4111；0.9810/0.8095/0.9048/0.5905",
      "recomputed": "0.9611/0.9417/0.8278/0.6722/0.4111；0.9810/0.8095/0.9048/0.5905",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv, pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "暴露-反应 B：合并 12 周 r=−0.7413 p=9.7e−06 n=27；Active r=−0.0036 p=0.990 n=15；Active vs G7oxoLCA r=0.0857 p=0.761；LLOD 0.05 见 Placebo 12/12 与全部基线 29/29",
      "reference": "−0.7413/9.7e−06/27；−0.0036/0.990/15；0.0857/0.761；0.05 于 12/12 与 29/29",
      "recomputed": "−0.7413/9.72e−06/27；−0.0036/0.98992/15；0.0857/0.76133；0.05 于 12/12 与 29/29（共 41/56 行）",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "Active 12 周浓度：n=15 均值 287.385 sd 122.099 中位 244.02 Q1 196.745 Q3 393.025 范围 115.76–483.51 µM",
      "reference": "287.385/122.099/244.02/196.745/393.025/115.76–483.51",
      "recomputed": "287.385/122.099/244.020/196.745/393.025/115.76–483.51",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 A 血清暴露：V4 Active 中位 232.53（n=15，161.04–408.53），Active r=0.1643/p=0.558 vs 比值、r=0.425/p=0.114 vs G7oxoLCA；全部 V4 n=29 r=−0.7719/p=9.4e−07",
      "reference": "232.53/161.04–408.53；0.1643/0.558；0.425/0.114；−0.7719/9.4e−07",
      "recomputed": "232.53/161.04–408.53；0.1643/0.5585；0.4250/0.1143；−0.7719/9.42e−07",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "LLOD/2 计数：G7oxoLCA=0.04 队列 B 6 行、队列 A 血清 11 行",
      "reference": "6 行 / 11 行",
      "recomputed": "6 行 / 11 行",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv, pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "S22 与 S05 尿值完全相同（363/60/67/0.35/1.67/0.17），导致尿比值 Wilcoxon 有效 n=14/11",
      "reference": "两例相同值；n=14/11",
      "recomputed": "两例前后及彼此均为 363/60/67/0.35/1.67/0.17；Wilcoxon 有效 n=14/11",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 B 基线血比值 vs 尿比值 Spearman r≈−0.39",
      "reference": "−0.39",
      "recomputed": "−0.3945（29 基线行）；配对 27 行为 −0.4378",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 A 血清表比值联表可复现阶段 2 中位百分比变化（Active −95.06%，Placebo −21.10%，n=14）",
      "reference": "−95.06% / −21.10%",
      "recomputed": "−95.06% / −21.10%",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_a_serum_abs.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_b_corr.py"
  ],
  "limitations": "环境无 scipy/numpy，全部统计量以纯 Python 手写实现（平均秩 Spearman + t 近似 p、精确符号翻转 Wilcoxon、DP 精确 Mann-Whitney、成对胜率 AUC），已与参考答案逐项对齐，但不能排除两方在同一算法口径上共享同一偏差（如并列秩处理）。无法离线访问 Zenodo/DOI 页面或 source_data/，故许可 CC-BY-4.0、DOI 绑定、SHA256SUMS 完整性及原始 26_2/28_1/28_2 到公开文件的派生只能核对题包内文档自洽性，不能独立复核上游元数据；亦无法验证 provenance 提到的 4_5.csv 单位约 2.38 倍差异与作者 metadata 写 n=29 等上游说法。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-d5696df0ded8260c4e499782119c77499b153d25878b352d75fb3ba73f1d66cd`
- 科研协作设计专家：`local-a60cdf23a234d4dd18a09ca00ec33946d4dddfeec119104d95129cdbf7954317`
- 证据审计专家：`local-3ba98ffb65aaaeff28f95e45c4b0b09e6af3740bf70fa1e3f15497ca12055792`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2026-12-31 对话明确全部批准
- 时间：2026-12-31T22:57:59+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
