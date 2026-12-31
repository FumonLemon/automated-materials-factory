# 题包评审报告：pim_sbf_mb_adsorption / 20261231-2221-pim_sbf_mb_adsorption-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:22:41+08:00 · 完成：2026-12-31T22:22:41+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | pass | 假设真实可证伪并被数据正确否定，全部关键数值经公开 CSV 复算一致，限制与机制归因谨慎；仅缺 SDS 浓度、温度、体积等条件，以及一处跨实验对照假设和两处措辞过度概括，属可修订的轻微问题。 |
| 科研协作设计专家 | 88.75 | pass | 三阶段围绕“比表面积决定早期去除率”假设依次完成探索、证伪和剂量补偿验证，证据真实推动假设修正，数值与验收项可以核对，参考答案与题面一致；主要瑕疵是 goal 和 acceptance 提前泄露结论、容差和列序表述不清，以及阶段 3 时间点不对称带来的比较边界未写明。 |
| 证据审计专家 | 95.0 | pass | 独立重算覆盖阶段1 全部 67 行去除率、阶段2 BET/GPC/FTIR 与阶段3 全部 16 条序列，参考答案数值与趋势全部可复现且来源/许可/局限交代严谨，仅存在少量概括性区间表述的轻微不精确。 |

- **总分：88.33 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题是真实的材料设计假设：PIM 的 BET 比表面积和孔容决定早期 MB 表观去除率。题包的阶段 2 用 tBu 的比表面积 882.05 m²/g（高于 Me 的 752.75 m²/g，+17.2%）、孔容 0.7288 mL/g（高于 Me 的 0.5858 mL/g，+24.4%），却无论在中浓度还是早期条件下去除率都更低，正好反驳了该假设，因此这是可证伪的定量检验。参考答案没有把结论拔高到机制层面：它明确指出分散/聚集、表面化学、SDS 保留三者无法由现有数据区分，并指出无 SDS 空白、无重复、FTIR 无标定、单一表面活性剂条件。5 ppm 的 Meth 表观去除率为 100%，已被正确指出是 A664 与 A800 相等（0.82174 vs 0.821716）导致校正值为零的基线残差上限，属于对伪信号的科学性拦截。未发现明显学科错误。 | pack/stages/2/public/data/bet_summary.csv; pack/private/reference.md#阶段 2（结论段）; pack/stages/1/public/data/README.md#已知异常; pack/private/reference.md#全局局限 |
| 量纲、单位与条件 | 25 | 3 | 已给出的量纲一致且正确：MB 浓度 ppm，PIM 剂量 mg，接触时间 min，BET 比表面积 m²/g，孔容 mL/g，样品量 g，脱气时间 min，GPC 分子量 Da，FTIR 波数 cm⁻¹、%T；GPC 溶剂为 THF，PDI=Mw/Mn 也写明了。校正公式 100×(1−(A664−A800)sample/(A664−A800)control) 和各浓度对照校正值（0.8879、1.7994、…、5.2089）与原始表可以逐一复算。缺口在于条件不完整：全包未给出 SDS 的具体浓度（只写“=CMC”，没有 mM 或 g/L，而 CMC 随离子强度和温度变化）、吸附体系和 UV-Vis 的测试温度、BET 脱气温度（只有 700/800 min）、N₂ 吸附温度；ppm 也没有定义为 mg/L（w/v）。溶液体积缺失虽然已在限制中声明（导致无法换算 qe），但也使 1 mg、5 mg、10 mg 剂量无法换算为 mg/L，剂量比较丢失了浓度维度，这一点没有被点明。 | pack/task.md#L3; pack/stages/1/public/data/README.md#L10-L17; pack/stages/2/public/data/README.md#L3-L5; pack/stages/1/public/data/derived_removal_5mg.csv; pack/stages/1/public/data/uvvis_5mg_meth.csv#L1205,L1341（control A664=1.81626, A800=0.0168745 → 1.7994） |
| 对照与可比性 | 25 | 3 | 核心对照问题都被识别并量化：每个浓度只有第 1 条 series 一条对照，Meth 与 Tert 共用（已核对 25 ppm 两表中对照 A664 均为 3.81967，A800 均为 0.213442，并非题包拼接产物）；无独立重复；对照 A664 在 1.09–5.22 之间处于饱和区，40 ppm 与 45 ppm 的对照峰位漂移；A800 单点校正不能完全扣除散射斜率。10 mg 组 A800 为 0.75–1.62、残余峰位红移到 684–687 nm，参考值里“10 mg 近完全去除可信度低”的判断与 UV 原始谱一致（meth 10 mg 15 min 谱线在 660 到 684 nm 单调抬升，664 与 800 nm 差值仅 0.064）。不足在于跨实验可比性没有交代：阶段 3 直接借用阶段 1 的 10 ppm 对照（1.7994），默认两批实验的溶液体积、光程、仪器基线一致；用 1 mg、10 mg 与阶段 1 的 5 mg 无量纲剂量横向比较“剂量—响应”时，也隐含体积不变，而未说明；FTIR %T 是在不同样品上直接比较 2920 cm⁻¹ 处的强度（SDS 纯样 17.00 与复合样品 61–67 相比），没有厚度或 KBr 稀释归一化，只能定性，这一点虽然被声明，却仍被用于“Tert 表面保留更多 SDS”的推断。 | pack/stages/1/public/data/README.md#L11-L15; pack/stages/3/public/data/README.md#L5-L6; pack/stages/2/public/data/README.md#L6-L8; pack/stages/1/public/data/uvvis_5mg_tert.csv#L8756,L8620 与 uvvis_5mg_meth.csv#L8155,L8019; pack/stages/3/public/data/derived_metrics_dose_10ppm.csv |
| 数据与结论一致性 | 25 | 3 | 抽查的关键数值全部与公开 CSV 复算一致：阶段 1 Meth 25 ppm 15 min 68.18% 对 Tert 45.07%，30 min 95.56% 对 79.44%，45 ppm 15 min 36.5% 对 43.47%（差值 −7.0 pp）；阶段 2 BET、GPC（PDI 1.887、2.419）、FTIR 2920 cm⁻¹（sds 17，meth 67.35，tert 61.18）与所列列名、数值相符；阶段 3 1 mg 15 min 66.7% 对 38.6%（0.599、1.105 除 1.7994）、Tert 1 mg 105 min 77.9%、10 mg Meth 96.4%→94.9% 非单调、Tert 94.2%→93.4%→92.2%，差值 2.2 pp。外推范围的限定总体谨慎：明确 100% 是基线残差上限，10 mg 结果是散射混杂，不可作容量证据，45 ppm 反超不作机制结论，并拒绝用缺失体积和校准曲线换算 qe。仍有轻微过度概括：①称“去除率随接触时间单调上升”时以“如 Meth 45 ppm”举例带过，但 5 ppm Meth 100.0→99.06、5 ppm Tert 92.81→91.08 均下降，后者未提；②“45 ppm 15 min 的 Tert 反超未在剂量实验中复现”表述不妥：剂量实验只做了 10 ppm，结构上无法检验 45 ppm，应表述为未检验而非未复现；③未指出 15 ppm 与 20 ppm 处 92–100% 接近上限会压缩两聚合物差异幅度，使“多数低中浓度 Me 更快”的比较在低浓度段区分力有限。 | pack/stages/1/public/data/derived_removal_5mg.csv#L2-L10,L15-L19,L30-L34,L41-L45,L65-L68; pack/private/reference.md#阶段 1（关键比较）; pack/stages/2/public/data/ftir_5ppm.csv#L2472; pack/stages/3/public/data/derived_metrics_dose_10ppm.csv#L2-L17; pack/private/reference.md#阶段 3（结论） |

关键问题：
- [minor] 关键条件缺失：SDS 浓度仅标“=CMC”而无 mM 或 g/L 数值，体系温度与 BET 脱气温度、N₂ 吸附温度未给出，ppm 未定义为 mg/L；溶液体积缺失使剂量无法归一为 mg/L，影响剂量—去除率比较。（证据：pack/task.md#L3；pack/stages/1/public/data/README.md#L17；pack/stages/2/public/data/bet_summary.csv（仅有 outgas_min）；建议：在阶段 1 与 3 的 README 中补 SDS 配制浓度（如 mmol/L 或 g/L）与 CMC 依据、温度、ppm 定义；在 bet_summary 或 README 补脱气温度与吸附温度；明确 1、5、10 mg 是否处于同一溶液体积。）
- [minor] 阶段 3 借用阶段 1 的 10 ppm 对照（1.7994）作为唯一参照，跨实验体积、光程，以及仪器基线是否一致没有交代；与 5 mg 浓度序列的横向剂量比较也隐含体积相同。（证据：pack/stages/3/public/data/README.md#L5；pack/stages/3/goal.md#L5；pack/private/reference.md#阶段 3；建议：在参考答案限制中补一条：10 ppm 对照来自另一批实验，若无体积与仪器记录，跨阶段绝对去除率仅可作同量级比较。）
- [minor] 参考答案两处措辞超出数据结构：一是称去除率随接触时间单调上升，忽略了 5 ppm Meth（100.0→99.06）与 5 ppm Tert（92.81→91.08）的下降；二是称 45 ppm 反超“未在剂量实验中复现”，而剂量实验仅做 10 ppm，客观上无法检验。（证据：pack/private/reference.md#阶段 1（第 18 行）与 #阶段 3（第 40 行）；pack/stages/1/public/data/derived_removal_5mg.csv#L2-L3,L35-L36；建议：改为“在高浓度、中长时间多数系列单调上升，低浓度 5 ppm 与 10 mg Meth 出现小幅回落（在误差/基线量级）；45 ppm 反超在剂量实验（仅 10 ppm）中未获检验”。）
- [minor] 若 acceptance.md 对解题者可见，则其中已列出全部目标数值（68%/45%、36%/43%、BET、GPC、FTIR %T、阶段 3 全部百分比），等同于答案表。（证据：pack/acceptance.md#L6-L8；建议：确认 acceptance 不进入解题者可见的阶段目录；或将其中的具体数值改为区间或相对关系表述（如“给出 BET 与 GPC 数值并据此判定假设被否定”）。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段对应三个不同问题：阶段 1 建立表观去除率的浓度和时间排序，并提出相互竞争的机制假设；阶段 2 用 BET、GPC、FTIR 直接检验阶段 1 提出的“孔结构决定基期速度”假设，并把它证伪；阶段 3 换成 1 mg 和 10 mg 的剂量-时间新实验，检验“提高剂量能否补偿 Tert 早期速率劣势”，同时新引入散射问题。后一阶段依赖前一阶段的结论和对照，并非同一问题只换参数。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 3 | 新增证据确实能改变后续研究方向：阶段 2 发现 tBu 的 BET 比表面积、孔容和 Mw 都更高，但它在多数浓度下的早期去除率反而更低，因此否定了比表面积决定论，并把 FTIR 的 SDS 2920 cm⁻¹ 带差异引向“SDS 保留/分散-聚集”这一新假设；阶段 3 显示 10 mg 使两种材料的早期去除率都达到 94–96%，但 A800 升至 0.75–1.62，迫使研究者下调对“接近完全去除”的置信度，并重新给出受限建议。扣分原因有三：各阶段 goal 提前点明“指出 45 ppm 反转”“若不能说明哪些机制”“必须指出 A800 散射”，基本把该由证据推动的纠偏结果先说出来；10 mg 组时间点只有 15/30(45) min，也不足以支撑更细的时间论证。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/2/public/data/bet_summary.csv; pack/stages/2/public/data/ftir_5ppm.csv; pack/stages/3/public/data/derived_metrics_dose_10ppm.csv |
| 可交互完成性 | 20 | 4 | 数据量适中：UV-Vis 为 2×约 1.9 万行长表，FTIR 为 3553 行×3 列；阶段 1 和阶段 3 已经提供 derived 汇总表，可以用标准库在几轮内复算。对照选择、缺失的时间标签、跨阶段复用 10 ppm 对照（1.7994）都在 goal/README 中写明；交付物是 report.md、证据 CSV 和 analysis.py，路径和内容明确，不需要额外的工具或网络或体积信息。 | pack/stages/1/goal.md; pack/stages/1/public/data/README.md; pack/stages/3/public/data/README.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 3 | 验收条件高度可检查：逐项列出报告必须引用的五个 CSV、公式 100×(1−(A664−A800)_sample/(A664−A800)_control)、具体目标数值（25 ppm 15 min 约 68% vs 45%、45 ppm 反转约 43% vs 36%、BET 752.75/882.05、孔容 0.5858/0.7288、Mw 75,077/110,553、FTIR 2920 cm⁻¹ 的 17.00/61.18/67.35、阶段 3 的 66.7%/38.6%/77.9%/94–96%、A800 0.75–1.62、对照 A664 最高约 5.22）以及引用和许可要求，都能对照文件核对。问题是：全部用“≈”且没有给出容差，个别目标还写成“（或 30 min ≈96% vs ≈79%）”二选一；45 ppm 一条写成“Tert 更高（≈43% vs ≈36%）”，与其余“Me vs tBu”的列序相反，容易误读；阶段 3 的对照并非来自其本表第 1 条 series，对“对照来自同浓度表第 1 条 series”的字面判定需要跨阶段解释。 | pack/acceptance.md; pack/private/reference.md; pack/stages/3/public/data/README.md |
| 题目区分度 | 15 | 4 | 本题针对公开 Dryad 数据集 10.5061/dryad.n2z34tmtq 和论文 DOI 10.1098/rsos.200741，具有特定材料体系（PIM-SBF-Me 与 tBu）、特定 SDS=CMC 条件和可见的“反直觉 + 混杂”结构：高比表面积材料反而较慢、45 ppm 出现反转、10 mg 近完全去除被散射混杂、缺少 qe 换算条件。相比一般吸附去除率题，这不是只换浓度或吸附质参数的模板题，还要求处理对照饱和、无独立重复、时间标签缺失等具体缺陷。本次看不到同批其他题包，因此按题包自身的独特性判断。 | pack/task.md; pack/provenance.md; pack/private/reference.md |

关键问题：
- [minor] 三个阶段 goal 和 acceptance 提前给出关键结论和目标数值，包括 45 ppm 反转、假设应被否定、10 mg A800 散射，削弱了由证据驱动的探索和纠偏空间。（证据：pack/stages/1/goal.md 第 8 行“指出 15 min 时 Meth 与 Tert 的差异及其在 45 ppm 的反转”；pack/stages/2/goal.md“若不能，说明哪些机制…”；pack/stages/3/goal.md“必须指出 10 mg 条件下 A800 升至 0.75–1.62”；pack/acceptance.md 直接列出各目标数值。；建议：goal 只给出必须回答的开放问题和判定标准，即不预设结论；把数值型结论保留在 private/reference.md，acceptance.md 改为按可复算量及其容差判定，而非暗示目标答案。）
- [minor] acceptance 中目标数值的容差未定义，且 45 ppm 反转一处列序与全文相反，判定时容易产生歧义。（证据：pack/acceptance.md 第 6 行“25 ppm 15 min Meth ≈68% vs Tert ≈45%（或 30 min…）”“15 min 差异在 45 ppm 反转为 Tert 更高（≈43% vs ≈36%）”。；建议：统一写成“Me vs tBu”顺序，例如“45 ppm 15 min: Meth ≈36% < Tert ≈43%”，并给出 ±3–5 个百分点或相对误差统一的容差。）
- [minor] 阶段 3 的对照并非来自本阶段数据，acceptance 的字面表述会让检查规则与数据实际不一致。（证据：pack/acceptance.md 第 5 行“对照来自同浓度表第 1 条 series”；pack/stages/3/public/data/README.md“该 CSV 内部没有对照；10 ppm 对照取自阶段 1 的 10 ppm 表（A664−A800 = 1.7994）”。；建议：在 acceptance 中补充说明：阶段 3 的去除率以阶段 1 中 10 ppm 的对照（1.7994）归一化。）
- [minor] 阶段 3 的时间覆盖不对称（10 mg Meth 只有 15/30 min，1 mg Tert 到 105 min，1 mg Meth 只到 60 min），若 agent 尝试比较同一时长的动力学或趋势，会得出不严谨的结论；题包虽已披露，但验收未提示。（证据：pack/stages/3/public/data/derived_metrics_dose_10ppm.csv 第 2–17 行；pack/stages/3/public/data/README.md 第 4 行。；建议：在阶段 3 goal 或 acceptance 中明确要求：只在共同时间点（15/30 min）比较 1 mg 与 10 mg，并对 1 mg Tert 的长时间行为单独描述。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立从三阶段公开 CSV 重算：9 个浓度对照校正值、全部 15/30/60/75 min 去除率、10 ppm 无标签序列（Meth 96.2/98.9/98.7，Tert 82.6/96.0/96.6/98.7）、阶段1 全部 67 行 derived_removal 逐行复核最大差 0.005 个百分点、阶段2 BET/GPC/FTIR（含 2920 cm⁻¹ 的 17.00/61.18/67.35 与 2700–3100 最低点 16.91@2919、67.34@2921、61.03@2924）、阶段3 全部 16 条序列去除率与 A800 范围，均与参考答案一致。仅个别概括性表述（长时区间、早期峰位范围）有轻微偏差，不影响关键结论。 | audit/verify_reference.py; audit/verify_derived.py; audit/verify_coverage.py; audit/verify_longtime.py; pack/stages/1/public/data/derived_removal_5mg.csv; pack/stages/1/public/data/uvvis_5mg_meth.csv; pack/stages/1/public/data/uvvis_5mg_tert.csv; pack/stages/2/public/data/bet_summary.csv; pack/stages/2/public/data/gpc_summary.csv; pack/stages/2/public/data/ftir_5ppm.csv; pack/stages/3/public/data/derived_metrics_dose_10ppm.csv |
| 引用可追溯 | 25 | 4 | 每个关键数值都能定位到具体阶段文件、聚合物、浓度/剂量、时间点与 series（对照=同表第 1 条 series；阶段3 无对照，明确取阶段1 10 ppm 对照 1.7994）。复核阶段3 derived_metrics 与原始 uvvis_dose_10ppm 重算 0/16 不一致；阶段1 对照重算与 derived 文件 0 不一致；FTIR 行数 3,551 与 README 一致。未给出行号，但键（浓度+时间+聚合物）均可唯一追溯。 | audit/verify_reference.py; audit/verify_derived.py; pack/stages/3/public/data/uvvis_dose_10ppm.csv; pack/stages/3/public/data/derived_metrics_dose_10ppm.csv |
| 数据完整性 | 20 | 3 | 行数（67 样品序列、3,551 FTIR 点、16 剂量序列）、单位、共用对照、10 ppm 时间标签缺失、时间点覆盖不齐（Meth 30/35 止于 45 min、Tert 40/45 止于 60 min、5 ppm 仅 15/30）、去重说明均与公开数据一致，derived 文件无异常重复（5 个重复键即 10 ppm 多序列，属预期）。轻微不精确：参考答案称样品 A800 为 0.44–1.24，实际最小 0.4326；称早期峰位 660–666 nm，但 15 min 有 3/16 序列峰位为 675/683/691 nm；称 45–60 min 趋近 83–99%，实际 45 min 最小值 81.35。这些不精确表述也存在于公开 README，属继承性四舍五入/概括。 | audit/verify_coverage.py; audit/verify_longtime.py; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md |
| 来源与许可 | 15 | 4 | provenance.md 明确给出 Dryad DOI 10.5061/dryad.n2z34tmtq、许可 CC0-1.0（并记录 Zenodo 元数据 license.id=cc-zero 及核对日期）、论文 DOI 10.1098/rsos.200741 与完整作者信息，还特别警示 related_identifiers 中的 10.1039/C8TA02601G 属另一篇 2018 合成论文、不得混用；逐文件说明派生过程与未纳入项。task.md 同步声明 CC0 与两个 DOI，满足引用要求。 | pack/provenance.md; pack/task.md; pack/acceptance.md |
| 不确定性与局限 | 10 | 4 | 系统列出无法算 qe（缺体积、稀释倍数、校准曲线、摩尔吸光系数）、对照 >3–4 吸光度饱和与峰位漂移、A800 单点校正不足以扣散射斜率、无独立重复且对照跨聚合物复用、时间点不齐、10 ppm 时间标签靠列序推断、仅 SDS=CMC 单一条件、10 mg A800 0.75–1.62 与残余峰 684–687 nm 使“近完全去除”可信度低、不能唯一区分分散/聚集 vs 表面化学 vs 静电/疏水、NMR 与 10 ppm FTIR 未解析。5 ppm Meth 100% 明确标注为基线残差上限而非真实去除。 | pack/private/reference.md; pack/stages/1/public/data/README.md; pack/stages/3/public/data/README.md |

关键问题：
- [minor] 概括性数值区间与数据有轻微出入：样品 A800 最小实测 0.4326（写作 0.44）；15 min 峰位有 3/16 序列落在 675/683/691 nm（写作“早期 660–666 nm”）；45–60 min 去除率最小值 81.35（写作“趋近 83–99%”）。（证据：audit/verify_coverage.py 与 audit/verify_longtime.py 输出；pack/stages/1/public/data/README.md 同样写 0.44–1.24 与 660–666 nm。；建议：改为精确范围（A800 0.43–1.24；早期峰位 660–666 nm 为主，Meth 5 ppm 15 min 例外为 691 nm；45 min 去除率 81–100%）或直接标注例外条目。）
- [minor] provenance.md 中“SHA256SUMS.txt 校验 19/19 通过”与 Zenodo record 3975127 元数据核对细节无法从只读题包内公开文件独立复验（原始 source_data 未随包提供）。（证据：pack/provenance.md；pack/ 下仅有派生 CSV，无 SHA256SUMS.txt 或原始 xlsx。；建议：如条件允许，在题包中附 SHA256SUMS.txt 或校验日志片段；否则这些陈述只能作为来源方声明对待。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 对照校正值 0.8879/1.7994/2.541/3.3113/3.6062/4.0613/4.5517/4.9765/5.2089",
      "reference": "0.8879,1.7994,2.541,3.3113,3.6062,4.0613,4.5517,4.9765,5.2089",
      "recomputed": "0.8879,1.7994,2.5410,3.3113,3.6062,4.0613,4.5517,4.9765,5.2089",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv + uvvis_5mg_tert.csv"
    },
    {
      "claim": "15 min 25 ppm Meth 68.2 vs Tert 45.1（差 +23.1）",
      "reference": "68.2/45.1",
      "recomputed": "68.2/45.1 (diff 23.1)",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv / uvvis_5mg_tert.csv"
    },
    {
      "claim": "15 min 45 ppm 反转：Meth 36.5 vs Tert 43.5（差 −7.0）",
      "reference": "36.5/43.5",
      "recomputed": "36.5/43.5 (diff -7.0)",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv / uvvis_5mg_tert.csv"
    },
    {
      "claim": "15 min Meth/Tert 全浓度序列 5→100.0、15→99.1/87.3、20→95.7/75.1、30→74.7/62.5、35→57.3/43.9、40→44.2/33.8",
      "reference": "100.0/92.8, 99.1/87.3, 95.7/75.1, 74.7/62.5, 57.3/43.9, 44.2/33.8",
      "recomputed": "100.0/92.8, 99.1/87.3, 95.7/75.1, 74.7/62.5, 57.3/43.9, 44.2/33.8",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv / uvvis_5mg_tert.csv"
    },
    {
      "claim": "10 ppm 无时间标签序列：Meth 96.2/98.9/98.7；Tert 82.6/96.0/96.6/98.7",
      "reference": "96.2/98.9/98.7; 82.6/96.0/96.6/98.7",
      "recomputed": "96.2/98.9/98.7; 82.6/96.0/96.6/98.7",
      "status": "matched",
      "source": "pack/stages/1/public/data/derived_removal_5mg.csv"
    },
    {
      "claim": "30 min 25 ppm 95.6 vs 79.4；45 ppm 69.4 vs 65.7；60 min 25 ppm 99.2 vs 96.1；45 ppm 95.7 vs 94.3；75 min Meth 40/45 ppm 96.6/98.0",
      "reference": "as stated",
      "recomputed": "95.6/79.4; 69.4/65.7; 99.2/96.1; 95.7/94.3; 96.6/98.0",
      "status": "matched",
      "source": "pack/stages/1/public/data/derived_removal_5mg.csv"
    },
    {
      "claim": "Meth 45 ppm 轨迹 36.5→69.4→87.4→95.7→98.0%",
      "reference": "36.5,69.4,87.4,95.7,98.0",
      "recomputed": "36.5,69.4,87.4,95.7,98.0",
      "status": "matched",
      "source": "pack/stages/1/public/data/derived_removal_5mg.csv"
    },
    {
      "claim": "67 条样品序列，23/67=34.3% 峰位落于 684–696 nm；峰位跨 660–696 nm",
      "reference": "67; 23/67=34.3%; 660-696",
      "recomputed": "67; 23/67=34.3%; 660-696",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv / uvvis_5mg_tert.csv"
    },
    {
      "claim": "对照 A664 1.09–5.22，40/45 ppm 对照峰位 653/663 nm",
      "reference": "1.09-5.22; 653/663",
      "recomputed": "1.09029-5.21997; 653/663",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv"
    },
    {
      "claim": "样品 A800 0.44–1.24",
      "reference": "0.44-1.24",
      "recomputed": "0.4326-1.23712",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv / uvvis_5mg_tert.csv"
    },
    {
      "claim": "5 ppm Meth 15 min A664=A800≈0.822，校正值 0，100% 为基线残差上限",
      "reference": "0.822 / 0.0",
      "recomputed": "0.82174 / 0.821716（corr 0.000024，derived 记 0.0）",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv"
    },
    {
      "claim": "61 条……无独立重复（两聚合物共用对照）",
      "reference": "两聚合物对照相同",
      "recomputed": "METH/TERT 各浓度对照 A664/A800 完全相同",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv / uvvis_5mg_tert.csv"
    },
    {
      "claim": "BET Me 752.75 / tBu 882.05 m²/g；孔容 0.5858 vs 0.7288 mL/g；tBu 高 17.2% / 24.4%",
      "reference": "752.75, 882.05, 0.5858, 0.7288, +17.2%, +24.4%",
      "recomputed": "752.75, 882.05, 0.5858, 0.7288, 17.2%, 24.4%",
      "status": "matched",
      "source": "pack/stages/2/public/data/bet_summary.csv"
    },
    {
      "claim": "GPC Me Mn 39,785/Mw 75,077/Mp 72,564/PDI 1.887；tBu 45,699/110,553/94,811/2.419",
      "reference": "as stated",
      "recomputed": "identical; PDI=Mw/Mn 校验通过",
      "status": "matched",
      "source": "pack/stages/2/public/data/gpc_summary.csv"
    },
    {
      "claim": "FTIR 2700–3100 最低点 SDS 16.91@2919、Meth 67.34@2921、Tert 61.03@2924；2920 cm⁻¹ 处 17.00 < 61.18 < 67.35",
      "reference": "as stated",
      "recomputed": "identical（3,551 点，4000–450 cm⁻¹）",
      "status": "matched",
      "source": "pack/stages/2/public/data/ftir_5ppm.csv"
    },
    {
      "claim": "阶段3 1 mg Meth 15/30/45/60 = 66.7/89.8/97.0/98.7；Tert 38.6/54.1/64.2/71.4/74.3/75.9/77.9",
      "reference": "as stated",
      "recomputed": "identical（对照 1.7994）",
      "status": "matched",
      "source": "pack/stages/3/public/data/derived_metrics_dose_10ppm.csv"
    },
    {
      "claim": "阶段3 10 mg Meth 96.4/94.9；Tert 94.2/93.4/92.2；15 min 差 2.2 个百分点",
      "reference": "96.4, 94.9; 94.2, 93.4, 92.2; 2.2",
      "recomputed": "96.4, 94.9; 94.2, 93.4, 92.2; 2.2",
      "status": "matched",
      "source": "pack/stages/3/public/data/derived_metrics_dose_10ppm.csv"
    },
    {
      "claim": "10 mg A800 0.75–1.62；1 mg A800 0.26–0.37；10 mg 残余峰 684–687 nm",
      "reference": "0.75-1.62; 0.26-0.37; 684-687",
      "recomputed": "0.753-1.615; 0.269-0.372; 684,685,685,687,686",
      "status": "matched",
      "source": "pack/stages/3/public/data/uvvis_dose_10ppm.csv"
    },
    {
      "claim": "对照 1.7994 来自阶段1 10 ppm 表",
      "reference": "1.7994",
      "recomputed": "1.7994（1.8163-0.0169）",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv"
    },
    {
      "claim": "阶段1 时间覆盖不齐（5 ppm 仅 15/30；Meth 30/35 止于 45；Tert 40/45 止于 60；Meth 40/45 到 75）",
      "reference": "as stated",
      "recomputed": "as stated",
      "status": "matched",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv / uvvis_5mg_tert.csv"
    },
    {
      "claim": "早期峰位 660–666 nm；长时 ≥45–60 min 两者趋近 83–99%",
      "reference": "660-666; 83-99%",
      "recomputed": "15 min 峰位 660-691（3/16 >666）；45-60 min 去除率 81.4-100",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/uvvis_5mg_meth.csv / uvvis_5mg_tert.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_coverage.py",
    "audit/verify_derived.py",
    "audit/verify_longtime.py"
  ],
  "limitations": "仅能审计题包内公开 CSV，无法访问 Dryad/Zenodo 原文件，因此 provenance.md 中的 SHA256SUMS 19/19、Zenodo record 3975127 元数据、原始 xlsx 的 19 个文件清单未独立复核；FTIR 峰归属与定量含义、BET/GPC 原始等温线/色谱图不在包内，仅核对了摘要数值；阶段1 10 ppm 时间标签无法从数据本身确认，只能按列序复现参考答案的推断性标注；阶段3 无对照，只能沿用阶段1 的 1.7994，无法独立验证该对照对 10 ppm 剂量实验的适用性。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-3f688cd3efe5aa65131d4eaebed7c9b5e6bb9b0ab03690047aa41b6572af23e1`
- 科研协作设计专家：`local-947679c7b5c25a2fbb9fe24eb75f6cc154da5630306d742e71d469aff6a8b7b1`
- 证据审计专家：`local-138c731b791b2190bdcaa3bc9367ec77077ef72eae38d52066a22af65e36b36a`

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
