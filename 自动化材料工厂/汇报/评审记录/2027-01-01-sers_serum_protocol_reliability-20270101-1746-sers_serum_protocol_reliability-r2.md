# 题包评审报告：sers_serum_protocol_reliability / 20270101-1746-sers_serum_protocol_reliability-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T17:48:20+08:00 · 完成：2027-01-01T17:48:20+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包科学问题真实、假设可证伪，单位与条件披露充分，参考结论与公开数据一致；仅存在跨方案配对、PCA 口径表述及基线插值约定的轻微瑕疵，不影响总体通过。 |
| 科研协作设计专家 | 81.25 | pass | 三阶段围绕“强度/重复性/谱形能否互替”自然推进，新数据（p3 削顶与日期混淆、p4 相邻日期预测检验）能实质推翻先前结论；验收数值具体可核，仅存在字段清单表述、PCA 口径证据落盘与预测判定主观性三处轻微问题。 |
| 证据审计专家 | 92.5 | pass | 参考中所有关键数值（重复性、5×5 相似度矩阵、强度中位数、削顶审计、p5/p1 比值、波段占比、两种 PCA 的 PC1 方差与均值）均用独立标准库脚本从公开 CSV 复现，结构/完整性/来源/诚实性都达标；主要瑕疵是中心化 PCA 得分的缩放口径未声明，与验收的 ±0.03 容差可能误伤标准 PCA 实现，另有 CH₂ 波段 ≤0.004 的小偏差。 |

- **总分：89.17 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实：五种人血清 SERS 方案在强度、重复性、谱形和波段组成上的差异；纯强度缩放、制备/AgNP 聚集导致批次不均、制样化学改变蛋白冠或波段占比等假设相互竞争且可证伪，并区分数据支持与机制推测，无明显学科错误。 | pack/task.md#五种血清SERS方案; pack/stages/1/goal.md#5 提出至少两个相互竞争假设; pack/private/reference.md#阶段1 期望假设 H1-H4; pack/acceptance.md#阶段1 提出至少两个竞争假设 |
| 量纲、单位与条件 | 25 | 4 | 波数（cm-1）、counts、波数窗和 705 点网格等量纲一致；激光功率、AgNP 浓度、积分时间等缺失条件均显式声明且未编造；全范围 raw max 与 400-1800 窗 max 区分清楚；计数受仪器增益影响、p3 削顶、p2 的 950-1050 占比为截负伪影等限制均正确标注。 | pack/stages/1/public/data/data_contract_stage1.md#metadata_stage1.csv; pack/provenance.md#未纳入公开数据; pack/private/reference.md#关键局限; pack/acceptance.md#阶段2 削顶审计 |
| 对照与可比性 | 25 | 3 | 同制备与跨制备分解、重复测量与独立生物样本区分、p3/p4 日期与方案混淆、削顶与基线伪影处理均到位；但 p5/p1 按 sample_id 匹配假设跨方案同编号样块对应同一制备，Instructions 只说明每方案有各自 3 个制备样品，该配对未见元数据证实；另缺少测量顺序或日内漂移等控制信息。 | pack/stages/1/public/docs/Instructions.docx#Each protocol ... 3 different prepared samples; pack/stages/1/goal.md#3 按 sample_id 分块; pack/private/reference.md#p5/p1 匹配 sample_id 的 raw max 比值; pack/acceptance.md#p5/p1 匹配样本 raw max 比 |
| 数据与结论一致性 | 25 | 4 | 抽查 stage1 各方案 raw_max 与 400-1800 窗 max 中位数、p4 强度中位数、p5/p1 比值中位 1.464，均与 metadata CSV 一致；5x5 相似度、波段占比与重复性结论可由 spectra 和 reference_stats 复算；p5 只是 p1 增益放大不成立、所有方案共享同一指纹仅局部成立，结论受数据支持且未外推到诊断性能。 | pack/evidence/reference_stats.json#stage1/stage3/raw_max_diagnostics; pack/stages/1/public/data/metadata_stage1.csv; pack/stages/3/public/data/metadata_stage3.csv; pack/private/reference.md#完整 5x5 平均谱 r |

关键问题：
- [minor] p5/p1 缩放检验把跨方案同 sample_id 当同一制备配对，但 Instructions 只说明每方案各有 3 个自制样品，未保证 p1 与 p5 的 01-05/06-10/11-15 对应同一制备；比值范围 0.815-2.306 可能部分来自任意配对。（证据：pack/stages/1/public/docs/Instructions.docx；pack/acceptance.md#阶段1 p5/p1 匹配样本 raw max 比；pack/private/reference.md#阶段1 p5/p1 比值；建议：在报告中声明该配对仅按编号索引对应、非确证同一样品；或以不配对分布和同日期方案间强度分布比较支持非恒定增益结论。）
- [minor] PCA 主口径在 reference.md 与 acceptance.md 中不一致：acceptance 指定标准中心化 PCA 为主口径，reference.md 阶段2/3 却将未中心化 PCA 加粗前置，标准中心化仅作补充；两套数值均给出且结论方向不冲突，但易造成评分口径混乱。（证据：pack/acceptance.md#阶段2 PCA 标准中心化为主口径；pack/private/reference.md#阶段2 PCA（60 谱，未中心化）；建议：统一以标准中心化 PCA 为主口径，未中心化仅作敏感性分析，并同步 reference.md 与 reference_stats.json 的字段命名。）
- [minor] 参考数值敏感于端点线性基线在 705 点数组索引而非波数轴上插值这一非物理约定：换为按波数插值会使 p2 pairwise mean r 从 0.736 变到约 0.815。虽已披露并给稳健判定，仍应避免把索引插值表述为唯一正确做法。（证据：pack/stages/1/public/data/data_contract_stage1.md#若用端点均值线性基线；pack/private/reference.md#复算约定 (i)；pack/acceptance.md#阶段1 p2 对基线插值轴敏感；建议：明确索引插值是匹配参考数值的复现约定而非物理上更优；主文鼓励报告按波数插值或 ALS 的稳健判定，并将容差锚定在方案间相对关系。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 题目沿着“建立基线并做强度、重复性分解 → 加入新测量日方案，对削顶做审计并引出日期与方案混淆 → 加入相邻日期 p4，检验前阶段预测并给出方案判定”递进；三个阶段的研究对象和认识目标确实在变，不是同一问题换参数。扣分点在于阶段 2 与阶段 3 的分析步骤高度重叠：重复性、EMA/PCA、波段占比在阶段 3 只是把第 5 个方案加入统计矩阵再算一遍，真正新增的只有对阶段 2 预测（p4–p3 是否最高）的检验。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新证据能实质改变结论：阶段 2 的 p3 全范围 raw_max 在 15 条谱中恒为 64,210.67 counts、位置恒在 206.1 cm⁻¹、84 像素 ≥64,000（metadata_stage2.csv 第 2 行即见 64210.7/206.1/84），迫使研究者推翻“p3 信号最强”；同时 07-06 与 06-13 的日期差异把“方案效应”改成“方案与日期不可分离”，并产生对 p4 的可证伪预测。阶段 3 的 p4（07-05）结果（p4–p3 0.684 最高但波段占比与 p3 明显不同）又同时削弱“纯缩放”和“纯日期”两条简单解释，要求给多维取舍与局限。唯一不足是日期与方案混淆在本数据内永远无法解开，纠偏空间有限。 | pack/stages/2/public/data/metadata_stage2.csv; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 可交互完成性 | 20 | 3 | 数据规模小（75×705 点），任务清单具体，工具只需标准统计库，Agent 有限轮次内可交付 report.md、汇总表与可复现代码。但“复现参考数值”依赖三条分散约定（基线在采样点索引而非波数上插值、波段面积按点等权非梯形、PCA 是否中心化），它们在 data_contract_stage1.md 与任务提示中出现、但极易被忽略，忽略后 p2 的 mean r 从 0.736 跳到 0.815、PCA 解释率从 50.3% 跳到 76.5%，会显著增加来回轮次。 | pack/stages/1/public/data/data_contract_stage1.md; pack/private/reference.md; pack/stages/1/goal.md |
| 验收条件可检查性 | 20 | 3 | 验收条件高度可检查：逐阶段给出具体数值与容差（如 p1 22,778±10%、p2 mean r 0.736±0.02、5×5 r 矩阵、PC1 50.3%/51.4%±3pp、波段占比±0.05）、明确交付物（report.md、evidence 汇总表、analysis.py）、引用与保密边界，数值与 reference.md、reference_stats.json 核对一致。扣分点：一是 PCA “主口径”在 acceptance 中是中心化（50.3/51.4），而 reference_stats.json 只存未中心化（76.5/74.7），按该证据文件自动核验会与验收条件冲突；二是“阶段 2 预测得到支持/被削弱”的判定（p4–p3 0.684 vs p4–p5 0.572 仅差 0.11）较主观，容差内可给出不同合理措辞；三是双重口径并存使评分脚本复杂。 | pack/acceptance.md; pack/evidence/reference_stats.json; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 题目建立在真实 Zenodo 数据集（11143059）与可核对论文的基础上，核心区分点明确：数据自带的探测器削顶伪影（15 谱恒定 64,210.67 counts）、全范围 raw max 落在低波数边缘、以及 07-05/07-06 与 06-13 的日期与方案混淆，这些不是参数化改写能复制的。无法看到同批其他题包，故只能确认其相对通用“光谱比对”题有足够辨识度，但波段占比/PCA/基线敏感性这类分析骨架在同类拉曼任务中常见，且本批是否复用同一数据集无法核对。 | pack/provenance.md; pack/task.md; pack/acceptance.md |

关键问题：
- [minor] 阶段 1 goal.md 列出的 metadata 字段缺少 raw_max_wavenumber_cm1，但验收与参考结论要求定位 raw max 所在波数（p1/p5 约 96–240 cm⁻¹、p2 约 0.6 cm⁻¹、p3 恒 206.1 cm⁻¹），字段实际存在于 CSV 与 data_contract 中，描述不一致。（证据：pack/stages/1/goal.md 第 5 行列字段清单 vs pack/stages/1/public/data/data_contract_stage1.md 第 28 行与 pack/stages/1/public/data/metadata_stage1.csv 表头；建议：在 pack/stages/1/goal.md 的 metadata 字段清单中补上 raw_max_wavenumber_cm1。）
- [minor] PCA 口径在验收条件与证据文件之间不一致：acceptance.md 规定“标准中心化 PCA 为主口径”（PC1 50.3%/51.4%），而 evidence/reference_stats.json 的 pca.pc1_pct 仅为未中心化值（76.5/74.7），中心化数值只写在私有 reference.md 正文中，按证据 JSON 自动核验会误判。（证据：pack/acceptance.md 阶段 2/3 PCA 条目 vs pack/evidence/reference_stats.json 第 173–182、287–297 行 vs pack/private/reference.md 第 30、55 行；建议：在 reference_stats.json 中同时写入 centered（pc1_pct 50.3/51.4 与各方案均值）与 uncentered 两套 PCA 数值，并注明主口径。）
- [minor] 阶段 3 要求判定“阶段 2 预测支持还是削弱日期主导”，但实际 p4–p3=0.684 对 p4–p5=0.572 差距仅 0.11，容差 ±0.03 内两种方向性解读都合理，验收措辞对解题方的评定偏主观。（证据：pack/acceptance.md 阶段 3 第 32 行与 pack/stages/3/goal.md 第 9 行；建议：把该条改为可核验要素式判定（必须给出 p4–p3 与 p4–p1/p2/p5 的具体 r、指出方向支持日期但 p4–p3<0.75 且波段占比与 p3 不同、并声明不能分离），避免按定性结论打分。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我用纯标准库独立脚本从公开 CSV 采用同一套流程重算（逐谱减最小值→700/20 点端点均值按索引插值做线性基线→截去负值→L2 归一），参考中的关键数值几乎都能精确复现：45、60、75 谱的重复性（p1 0.9913/min 0.9790，p2 0.7358/min 0.3435，p3 0.9840/min 0.8986，p4 0.9074/min 0.7218，p5 0.9913/min 0.9787）、同制备与跨制备（p2 0.8507 vs 0.6898 等）、5×5 平均谱 r（全部 10 对：0.6952/0.6602/0.4336/0.8976/0.2702/0.1609/0.5773/0.6836/0.5754/0.5718）、强度中位数（p5 33,566 / p1 22,778 / p2 14,067 / p4 18,154 / p3 窗内 50,456）、p5/p1 比值（中位 1.464、范围 0.815–2.306、均值 1.507）、p3 削顶（15 谱恒为 64,210.7 @206.1，≥64,000 像素中位 84、范围 81–88）、负值点 2.65%/2.17%、未中心化 PCA 的 PC1 76.48%/74.69% 与各方案均值、中心化 PCA 的 PC1 50.35%/51.41%、基线按波数插值的敏感度（p2 0.7358→0.8154，min 0.3435→0.5508）。折扣点：(1) 参考给出的中心化 PCA 各方案得分均值（p2 0.177 等）只有在使用单位范数左奇异向量 U 的口径下才能复现；标准 PCA 得分 U·S 的数值是它的 √λ1≈3.25 倍（p2 0.574），文中没有说明这一点，按 ±0.03 的容差用 sklearn 等标准实现会对不上。(2) 1380–1500 CH₂ 波段占比系统性偏低 0.002–0.004（p3 0.099 vs 重算 0.101，p4 0.160 vs 0.164），其余三个波段与参考完全一致，原因不明但不影响任何排序。 | audit/verify_reference.py; audit/verify_output.txt; audit/verify_probes.py; audit/verify_probes2.py; pack/stages/1/public/data/spectra_stage1.csv; pack/stages/2/public/data/spectra_stage2.csv; pack/stages/3/public/data/spectra_stage3.csv; pack/private/reference.md |
| 引用可追溯 | 25 | 4 | 每个关键数字都能对应到具体阶段文件、列与谱文件：raw_max 类指标来自 metadata_stage{1,2,3}.csv 的 raw_max_counts / raw_max_wavenumber_cm1 / raw_max_counts_400_1800 / pixels_ge_64000 / negative_points / n_pixels；谱形与重复性指标来自 spectra_stage{1,2,3}.csv 的 dark_subtracted_counts（以 spectrum_file 定位，如 01_01_p1_2022-06-13_.txt）；具体个例可核对，例如 01_01_p2 在 1003.8 cm⁻¹ 处的原始值重算为 2466.3 counts，与“约 2466 counts”一致；p2 的 950–1050 预处理器结果（减最小值+端点线性基线+截负）在 15 条谱中全部恰为 0，而原始值在 950–1050 区的最小 max 为 1878.0（>0），支持其“伪影非缺失”判断；文件名、日期与 sample_id 分组（01–05/06–10/11–15）均可复核。有小瑕疵：参考引用的 evidence/architect_datasets.py、evidence/reference_stats.json 与 source_data/SHA256SUMS.txt 不在解题方可见的公开题包中，属于私有侧产物，读者只能通过 CSV 复算数值本身。 | audit/verify_probes.py; audit/verify_probes2.py; pack/stages/1/public/data/spectra_stage1.csv; pack/stages/1/public/data/metadata_stage1.csv; pack/provenance.md |
| 数据完整性 | 20 | 4 | 重算确认结构问题全部成立：stage1 31,725 行/45 谱、stage2 10,575 行/15 谱、stage3 10,575 行/15 谱，每谱恰 705 点、公共波数网格在全部谱间完全一致、0 重复键（spectrum_file,wavenumber）、0 空值/NaN；metadata 45/15/15 行且 n_pixels 恒 2048；日期与参考一致（p1/p2/p5 2022-06-13，p4 2022-07-05，p3 2022-07-06）；负值点比例 stage1 2.65%、全 75 谱 2.17%（与参考答案及 provenance 的“约 2.2%”一致）；削顶审计（p3 全部 15 条 raw_max=64210.7、位置 206.1、ge64000 中位 84）与 metadata 完全一致；派生说明中“6 位有效数字/1 位小数/未改数值”的约定没有发现不相容之处。unused 的 median_pos_area 字段在 reference_stats.json 中无对应口径说明，但不在参考答案正文中，不构成数据不一致。 | audit/verify_probes3.py; audit/verify_reference.py; pack/stages/1/public/data/data_contract_stage1.md |
| 来源与许可 | 15 | 4 | 来源信息齐全且内部一致：Zenodo record 11143059、DOI 10.5281/zenodo.11143059、记录页 URL、发布日 2024-05-08、许可 CC-BY-4.0（说明取自 zenodo_record.json 的 metadata.license.id）、文件清单与 4 个 SHA256（含 2 个官方文件哈希与 1 个本地自述哈希）、论文完整引文与 DOI 10.1016/j.saa.2024.124390、related_identifiers isSupplementTo 绑定验证；task.md / acceptance.md / provenance.md / reference.md 四处引用一致，报告要求写明来源与 CC-BY 归属，满足 CC-BY 要求。局限：审计为离线审查，无法访问 Zenodo 复核哈希/DOI/许可是否属实，题包内也没有 source_data 原文件可供校验。 | pack/provenance.md; pack/task.md; pack/acceptance.md; pack/private/reference.md |
| 不确定性与局限 | 10 | 4 | 诚实性充分：明确写出只有 3 个制备样品/1 个血清批次、重复为同制备重复、方案化学参数不在数据内、日期与方案完全混淆无法分离、线性基线 vs ALS 会改数值、counts 依赖仪器增益、不能推出诊断性能；主动揭示 p2 950–1050 占比为 0 是预处理伪影而非苯丙氨酸缺失（并给出原始 ~1003.8 峰的 2466 counts 证据，经重算核实）；揭示 p3 全范围 raw max 是削顶平台不可当真实信号；对 H1–H4 竞争假设和对 p4 的预测写明推翻条件；并诚实标注两种 PCA 口径差异（50.3%/51.4% 中心化 vs 76.5%/74.7% 未中心化）及未公开列清单。唯二不足是中心化 PCA 得分口径未在括号内说明、以及“p3 酰胺 I 约为 p1 的 1/3”表述偏松（重算 0.091/0.246≈0.37）。 | pack/private/reference.md; audit/verify_reference.py; audit/verify_probes.py |

关键问题：
- [major] 参考答案的正交中心化 PCA 各方案得分均值（60 谱 p1 −0.008/p2 0.197/p3 −0.155/p5 −0.034；75 谱 0.053/0.177/−0.113/−0.135/0.018）只有在“得分=单位范数左奇异向量 U”这一非标准口径下才能复现；参考只对未中心化 PCA 声明了该口径。标准 PCA 得分（U·S，如 sklearn.decomposition.PCA.transform）重算为 p1 0.172/p2 0.574/p3 −0.367/p4 −0.438/p5 0.059，绝对值是参考数值的 √λ1≈3.25 倍，符号相反也更谈不上逐值匹配；而 acceptance.md 要求 ±0.03 容差，若解题方用标准 PCA 实现将无辜超差，验收标准也不公平。（证据：重算脚本 audit/verify_probes.py 输出：centered PCA 75 谱 PC1=51.41%，sqrt(λ1)=3.2514，U 单位范数均值 = {p1 0.053, p2 0.177, p3 −0.113, p4 −0.135, p5 0.018}（与参考逐值一致），U·S 均值 = {0.172, 0.574, −0.367, −0.438, 0.059}；60 谱同理（PC1 50.35%）。参考资料为 pack/private/reference.md 第 5、30、55 行，验收条款为 pack/acceptance.md 第 25、34 行。；建议：在 reference.md 与 acceptance.md 中明确写出中心化 PCA 的得分定义（推荐直接用符号/分组模式判据：p2 vs p3/p4 的符号分化与批次分组、PC1 解释率 ±3pp），或同时给出两种缩放下的参考数值区间，并在容差判定中注明得分可整体缩放。）
- [minor] 1380–1500 cm⁻¹ CH₂ 波段占比的参考中位数比按参考自述口径重算值系统性低 0.002–0.004（p1 0.045 vs 0.047，p2 0.060 vs 0.060，p3 0.099 vs 0.101，p4 0.160 vs 0.164，p5 0.081 vs 0.083）；其余三个波段（450–700/950–1050/1600–1700）与重算逐值一致（误差 ≤0.001），说明参考脚本在该波段用了不同的边界/求和细节，而文档未记录。（证据：audit/verify_probes.py 边界变体输出：1380–1500 闭区间 p1=0.047/p3=0.101/p4=0.164/p5=0.083；改用 1380–1490（0.042/0.096/0.156/0.078）或 1390–1500（0.038/0.088/0.142/0.071）均只会更低，无法解释参考值；参考值见 pack/evidence/reference_stats.json 的 band_area_fractions 与 pack/private/reference.md 第 32–35、57 行。；建议：核对 evidence/architect_datasets.py 中 CH₂ 波段的实际边界与求和方式，并把边界点包含规则写入复算约定；如不影响任何排序与结论，也可在参考中注明该波段可差 ≤0.005。）
- [minor] 参考答案把数据来源与校验链指向私有侧产物（evidence/architect_datasets.py、evidence/reference_stats.json、source_data/SHA256SUMS.txt、zenodo_record.json），这些不在解题方可见的公开题包中；解题报告只能写“数值可由公开 CSV 重算”，无法独立验证哈希/许可/DOI。（证据：pack/provenance.md 第 5–11、18 行；pack/private/reference.md 第 3 行；题包内没有 source_data/ 目录。；建议：在 provenance.md 中补一句“公开包不包含 source_data 与校验文件，哈希仅供上游出处审计”，或在公开 docs 中附上目标 ID/许可/论文 DOI 的静态记录，使许可声明可被解题方溯源。）
- [minor] 参考答案正文“p3 的苯丙氨酸区占比约为 p1 的 5 倍、酰胺 I 区约为 p1 的 1/3”中后者偏松：重算为 0.091/0.246 = 0.37，更接近 1/2.7 而非 1/3（苯丙氨酸 0.068/0.014 = 4.86 的“5 倍”表述正确）。（证据：audit/verify_output.txt 的 bands 输出（p1 ami=0.246±0.012、p3 ami=0.091±0.006、p1 phe=0.014±0.004、p3 phe=0.068±0.006）；参考来源已核实为 pack/private/reference.md 第 36 行。；建议：把“约 1/3”改为“约 0.37（约 1/2.7）”，或在参考中直接给比值 0.37。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1 结构：3 方案 × 15 谱 = 45 谱，3 制备样品（sample_id 01–05/06–10/11–15），每谱 705 点，无 NaN",
      "reference": "45 谱 / 705 点 / 无 NaN",
      "recomputed": "45 谱，每谱 705 点，公共网格在 45 谱完全一致，0 个 NaN，31,725 行，0 个重复的 (spectrum_file,wavenumber)",
      "status": "matched",
      "source": "pack/stages/1/public/data/spectra_stage1.csv"
    },
    {
      "claim": "负值点比例：阶段 1 约 2.65%，全 75 谱约 2.17%",
      "reference": "2.65% / 2.17%",
      "recomputed": "2.65%（stage1，n=45×2048 像素）/ 2.17%（n=75×2048 像素）",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/metadata_stage*.csv"
    },
    {
      "claim": "全范围 raw_max 中位：p5 33,566 > p1 22,778 > p4 18,154 > p2 14,067",
      "reference": "33,566 / 22,778 / 18,154 / 14,067",
      "recomputed": "33566.0 / 22778.0 / 18154.0 / 14067.3",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/metadata_stage*.csv"
    },
    {
      "claim": "400–1800 窗内 max 中位：p5 9,855 / p1 5,542 / p4 3,618 / p2 3,515 / p3 50,456",
      "reference": "9,855 / 5,542 / 3,618 / 3,515 / 50,456",
      "recomputed": "9855 / 5542 / 3618 / 3515 / 50456（p3 范围 41726–54572）",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/metadata_stage*.csv"
    },
    {
      "claim": "重复性（=15，pairwise Pearson，L2 归一谱）p1 0.991/0.979、p2 0.736/0.344、p3 0.984/0.899、p4 0.907/0.722、p5 0.991/0.979",
      "reference": "mean/min 如列",
      "recomputed": "p1 0.9913/0.9790，p2 0.7358/0.3435，p3 0.9840/0.8986，p4 0.9074/0.7218，p5 0.9913/0.9787",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/spectra_stage*.csv"
    },
    {
      "claim": "同制备 vs 跨制备：p1 0.995/0.990，p2 0.851/0.690，p3 0.991/0.981，p4 0.956/0.888，p5 0.993/0.990",
      "reference": "如列",
      "recomputed": "p1 0.9947/0.9900，p2 0.8507/0.6898，p3 0.9911/0.9812，p4 0.9565/0.8877，p5 0.9935/0.9904",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/spectra_stage*.csv"
    },
    {
      "claim": "p5/p1 匹配 sample_id 的 raw max 比：中位 1.464、范围 0.815–2.306、均值 1.507",
      "reference": "1.464 / 0.815–2.306 / 1.507",
      "recomputed": "median 1.464，min 0.815，max 2.306，mean 1.507（n=15）",
      "status": "matched",
      "source": "pack/stages/1/public/data/metadata_stage1.csv"
    },
    {
      "claim": "p3 削顶：15 谱 raw_max 恒为 64,210.67 @206.1 cm⁻¹，≥64,000 像素中位 84，其他方案 0 个 ≥64,000 像素",
      "reference": "64,210.67 / 206.1 / 84",
      "recomputed": "唯一值 64210.7，波数唯一值 206.1，ge64000 中位 84（81–88），p1/p2/p4/p5 全部为 0",
      "status": "matched",
      "source": "pack/stages/2/public/data/metadata_stage2.csv"
    },
    {
      "claim": "5×5 平均谱 r 矩阵（10 对）：0.898/0.695/0.660/0.434/0.270/0.161/0.577/0.684/0.575/0.572",
      "reference": "如列",
      "recomputed": "p1p5 0.8976、p1p2 0.6952、p1p3 0.6602、p1p4 0.4336、p2p3 0.2702、p2p4 0.1609、p2p5 0.5773、p3p4 0.6836、p3p5 0.5754、p4p5 0.5718",
      "status": "matched",
      "source": "pack/stages/3/public/data/spectra_stage3.csv"
    },
    {
      "claim": "未中心化 PCA（Gram=XXᵀ，单位范数得分）：60 谱 PC1 76.5%，均值 p1 0.144/p2 0.098/p3 0.126/p5 0.140；75 谱 PC1 74.7%，均值 0.126/0.082/0.121/0.114/0.126",
      "reference": "76.5% / 74.7% 与各均值",
      "recomputed": "76.48%（均值 0.144/0.098/0.126/0.140，符号相反）；74.69%（均值 0.126/0.082/0.121/0.114/0.126，符号相反）",
      "status": "matched",
      "source": "pack/stages/2,3/public/data/spectra_stage*.csv"
    },
    {
      "claim": "中心化 PCA：60 谱 PC1 50.3%，均值 p1 −0.008/p2 0.197/p3 −0.155/p5 −0.034；75 谱 PC1 51.4%，均值 0.053/0.177/−0.113/−0.135/0.018",
      "reference": "50.3% / 51.4%",
      "recomputed": "PC1 50.35% / 51.41% 精确匹配；均值仅在使用单位范数左奇异向量 U 时逐值匹配（60 谱符号相反；75 谱 −0.172/−0.574/0.367/0.438/−0.059 ×(−1) 与列一致），若用标准 PCA 得分 U·S 则数值放大 √λ1≈3.25 倍（75 谱 p1 0.172/p2 0.574/p3 −0.367/p4 −0.438/p5 0.059）",
      "status": "matched",
      "source": "pack/stages/2,3/public/data/spectra_stage*.csv; audit/verify_probes.py"
    },
    {
      "claim": "波段面积占比（点等权和之比，中位数±sd）：p1 0.300/0.014/0.045/0.246；p2 0.448/0.000/0.060/0.259；p3 0.147/0.068/0.099/0.091；p4 0.065/0.094/0.160/0.138；p5 0.182/0.009/0.081/0.301",
      "reference": "如列",
      "recomputed": "低波、苯丙、酰胺 I 三个波段逐值一致（p1 0.300/0.014/0.246；p2 0.448/0.000/0.259；p3 0.147/0.068/0.091；p4 0.065/0.094/0.138；p5 0.182/0.009/0.301）；CH₂ 1380–1500 重算为 0.047/0.060/0.101/0.164/0.083，比参考高 0.002–0.004",
      "status": "mismatch",
      "source": "pack/stages/{1,2,3}/public/data/spectra_stage*.csv; audit/verify_probes.py"
    },
    {
      "claim": "p2 950–1050 占比为 0 是预处理伪影，原始谱在 ~1003.8 cm⁻¹ 有峰（01_01_p2 约 2466 counts）",
      "reference": "约 2466 counts",
      "recomputed": "01_01_p2 在 1003.8 cm⁻¹ 的原始值 2466.3；15 条 p2 谱在该区原始最大值 1878.0–2741.7（均 >0）；预处理后 15 条谱该区和恒为 0",
      "status": "matched",
      "source": "pack/stages/1/public/data/spectra_stage1.csv"
    },
    {
      "claim": "基线轴敏感度：按波数插值使 p2 pairwise mean r 0.736→约 0.815、min 0.344→约 0.551",
      "reference": "0.815 / 0.551",
      "recomputed": "按波数插值 mean=0.8154，min=0.5508",
      "status": "matched",
      "source": "pack/stages/1/public/data/spectra_stage1.csv; audit/verify_probes2.py"
    },
    {
      "claim": "数据规模：3 个 CSV 合计 52,875 行（31,725+10,575+10,575），metadata 45/15/15 行，n_pixels 恒 2048",
      "reference": "31,725 / 10,575 / 10,575；45/15/15",
      "recomputed": "31725 / 10575 / 10575；45/15/15；n_pixels 唯一值 2048",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv; audit/verify_probes3.py"
    },
    {
      "claim": "Zenodo 许可 CC-BY-4.0、DOI 10.5281/zenodo.11143059、论文 DOI 10.1016/j.saa.2024.124390、SHA256 哈希",
      "reference": "如 provenance.md",
      "recomputed": "题包内 four 处文档一致，但未做外部网络核验",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_probes.py",
    "audit/verify_probes2.py",
    "audit/verify_probes3.py"
  ],
  "limitations": "1) 全部数值均为从题包内公开 CSV 的离线重算；环境无 numpy，PCA 用幂迭代在 Gram 矩阵上实现（75×75 内精确，但只取 PC1，未做完整谱分解）。2) 无法联网访问 Zenodo / 期刊页，哈希、DOI、CC-BY-4.0、related_identifiers 只做内部一致性与文档核对，未做外部验证。3) 作者原始 txt、ALS 基线（R 脚本 λ=4, p=0.005）与 300–400/1800–3270 区段未公开，无法复核参考中“ALS 会改绝对数值”的幅度或全范围像素分布。4) 预处理复现按参考自述流程；如参考脚本在某些细节（例如 CH₂ 波段边界或 6 位有效数字舍入前的原始值）实现有差异，本审计无法区分是参考笔误还是舍入/边界细节。5) 统计只核对这些阶段，stage1 参考 PCA 结果未与 evidence/reference_stats.json 对照（后者不含 stage1 PCA）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-d0b154738d637a37990556c555401320f121ce8bc1c44405b8ea26d099bab79c`
- 科研协作设计专家：`local-ebb38d6927b8c5494d452c1bda9e01ca14752afa3616c8cb2608577221de4772`
- 证据审计专家：`local-c3c2b0740fa36e12d58758a6ed158524b753318d70a0aa7b8830a720143ab9ef`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2027-01-01 说“开始执行计划”，批准 plan5.0 的 29 条自动化 Roll 题包
- 时间：2027-01-01T22:51:31+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
