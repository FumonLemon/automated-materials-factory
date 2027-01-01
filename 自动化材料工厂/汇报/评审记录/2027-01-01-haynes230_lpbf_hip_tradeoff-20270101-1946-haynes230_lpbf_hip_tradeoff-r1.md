# 题包评审报告：haynes230_lpbf_hip_tradeoff / 20270101-1946-haynes230_lpbf_hip_tradeoff-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:48:58+08:00 · 完成：2027-01-01T19:48:58+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 题目科学合理、量纲单位无误、数值经原始曲线逐条复核全部成立、结论严格区分事实与推断；余下两处小瑕为热处理工艺参数（HIP 压力/保温时间、SA 温度时间）缺失未在数据契约中声明，以及参考对再结晶机制给出了力学数据无法支撑的优先排序。 |
| 科研协作设计专家 | 78.75 | revise | 数据结构与验收设计扎实、可复算可机检，但三阶段 goal 提前给出全部结论与关键数值（含机制裁决），把“假设-验证”的多轮协作压缩成抄写加复算，需把 goal 改为只提问题与交付要求后再提交。 |
| 证据审计专家 | 93.75 | pass | 参考答案的全部关键数字（UTS、UTS 处应变、最大应变、流变应力、加工硬化/软化百分比、表观模量、行数、强度与延伸排序反转、850/RT 比）均由独立脚本从公开数据精确复现或落在其自述容差内，数据完整性、来源许可与局限陈述齐备，无编造；仅 YS 拟合区间与两处引用标注存在小瑕疵。 |

- **总分：86.67 / 100**（三角色等权平均，最低角色 78.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究对象是 LPBF Haynes 230 经 HIP+SA/SA 后的温度依赖强度-塑性问题，来自真实 Zenodo 数据集（Bartošák et al., JMRT 2025），问题可证伪：三个竞争机制（孔隙/裂纹愈合；再结晶粗化+位错回复；碳化物/晶界状态）都给出了可在 5/10/20 % 流变应力、屈强比、UTS 处应变、850/RT 比值等曲线上否决的具体预测，且阶段 1 明确禁止提前宣布机制已确认。未发现学科性错误：HV1 仅室温、n=1、HIP 与 SA 混杂、无 as-built/HIP-only 对照等被如实当作约束而非被掩盖；'硬度可同时排序两温度' 被正确否定。仅有的保留是：仅靠力学曲线无法在'再结晶粗化'与'碳化物/晶界状态'间定序，参考答案虽声明'数据不能证明'，仍给出了'最一致'的排序，属于判断而非可验证结论，但已充分标注证据等级，不构成科学错误。 | pack/task.md#研究背景 与 '要回答的问题'; pack/stages/1/goal.md#任务4（三个可证伪假设及其对阶段 2/3 曲线特征的预测）; pack/stages/3/goal.md#任务4（机制综合须区分'数据支持'与'未被检验'）; pack/private/reference.md#机制判定 与 '数据不能证明任何显微组织机制' |
| 量纲、单位与条件 | 25 | 3 | 单位与量纲基本无误且溯源清楚：YS/UTS 与流变应力为 MPa、总延伸为 %、试验温度为 RT（源表 22 °C）与 850 °C、HIP 温度为 1160/1200 °C、HV1 明确标注最大载荷 9.81 N（HV1=1 kgf，定义正确）、曲线列为 time [s]/force [N]/travel [mm]/stress [MPa]/strain [%]，并正确指出应力按初始截面积重算（工程应力）、小数逗号与 latin-1、末列 Strain 与 Deflection shifted 等价。缺口在热处理条件不完整且未被列为'未公开'：题包与 data_contract 均未给出 HIP 压力、保温时间、固溶退火（SA）温度/时间/冷却方式，也未说明三种处理是否施加同一 SA；这些参数对'1200 °C 是否高于固溶/再结晶温度、HIP 效应是否被 SA 抹平'的机制推断有实质影响。data_contract 只列了应变速率、试样几何、引伸计标定、炉温均匀性等缺失项，漏了这一项。 | pack/stages/1/public/data/data_contract.md#table5_summary.csv 列（HV1 最大载荷 9.81 N；RT 源表写 22 °C）; pack/stages/2/public/data/data_contract.md#格式（列与单位；末列名 Strain/Deflection shifted）; pack/stages/3/public/data/data_contract.md#曲线特征（无应变速率、炉温均匀性、氧化/夹持柔度）; pack/task.md#数据释放方式（'不得编造…未记录的热处理参数'，但未声明 HIP 压力/保温时间/SA 参数缺失） |
| 对照与可比性 | 25 | 3 | 对照与可比性处理是本题最强项之一：同一批加载曲线按同一口径复算 6 个条件的 YS（0.2 % 偏移）、UTS、UTS 处应变、5/10/20 % 流变应力，交叉核对 Table 5 偏差仅 0–6 MPa 与 ≤0.1 个百分点，证明曲线与汇总表源自同一批试验；明确标注 n=1、仅 HV1 有 SD、无 as-built/HIP-only（HIP 与 SA 混杂）、HV1 仅室温无法排序 850 °C 强度、表观模量 130–190 GPa 因预载/柔度不可用于材料结论、总延伸对引伸计/颈缩敏感、850 °C 仅单一温度点。扣分点在于热历史可比性未闭合：SA 的温度/时间与 HIP 压力/保温时间未知，且未声明三种条件的 SA 是否相同，这直接关系到 HIP1160 与 HIP1200 差异能否归因于 HIP 温度（若 SA 温度介于两者之间，热历史差异即被重置）；另有预载 25–48 MPa 的零点偏置虽被指出，但对 RT/850 °C 曲线一致性比较的影响只在阶段 2/3 契约中概括说明。 | pack/stages/2/goal.md#任务2（说明弹性段区间与预载/偏置处理）; pack/stages/2/public/data/data_contract.md#曲线特征（首行应力 24–48 MPa 预载、表观模量 130–190 GPa）; pack/stages/1/public/data/data_contract.md#已知限制（n=1、仅 HV1 有 SD、无 as-built/HIP-only）; pack/private/reference.md#必须声明的局限（HIP 与 SA 成对出现，无法分离贡献） |
| 数据与结论一致性 | 25 | 4 | 逐条核对原始曲线后，参考答案的关键数值全部成立：UTS 峰值与 SA≈943、HIP1160≈928、HIP1200≈898 MPa 一致（实测曲线中存在 943.0/928.0/898.0 以上读数）；最大应变 44.14/35.94/50.66 % 与 Table 5 的 44.1/35.9/50.7 %、850 °C 的 63.70/66.43/61.82 % 与 63.7/66.4/61.8 % 一致；σ@5/20 % 实测 SA 716.4/911.5、HIP1200 RT 603.2/823.2 MPa（+27.2 %、+36.5 %）、HIP1200 850 °C 310.9/276.1 MPa（−11.2 %）与参考完全吻合；850 °C 终态应力约 60.7–63.7 MPa、首行预载 42.0/24.8/48.2 MPa、行数 22714/22177/25356 与 41581/44369/38660 均经核对无误。结论外推范围也受控：'早峰+长期软化'是曲线的直接事实（σ 随应变单调下降），'动态回复/晶界滑移'、'再结晶粗化'与'碳化物状态'均被明确标注为力学推断、未被检验，未编造 EBSD/孔隙率/裂纹密度或统计显著性，并给出了 4 项带支持/否定判据的后续实验。 | pack/stages/2/public/data/curves/SA_RT.csv（σ@5 %=716.4、σ@20 %=911.5 MPa、最大应变 44.14 %）; pack/stages/2/public/data/curves/HIP1200+SA_RT.csv（σ@5 %=603.2、σ@20 %=823.2 MPa、最大应变 50.66 %）; pack/stages/3/public/data/curves/HIP1200+SA_850C.csv（σ@5 %=310.9、σ@20 %=276.1 MPa、末行应力 63.7 MPa、最大应变 61.82 %）; pack/private/reference.md#阶段 2/阶段 3 表格与偏差（UTS/YS/延伸对照 Table 5）; pack/provenance.md#未纳入公开数据的部分及原因（无显微组织数据，未编造） |

关键问题：
- [minor] 热处理条件不完整且未在 data_contract 的'已知限制'中声明：缺 HIP 压力、保温时间，缺固溶退火（SA）温度/时间/冷却方式，也未说明三种处理的 SA 是否相同。这会影响'HIP 效应未被 SA 重置'与'1200 °C 相对再结晶/溶解温度位置'的机制推断。（证据：pack/stages/1/public/data/data_contract.md#table5_summary.csv 列与'已知限制'；pack/stages/1/public/data/originals/Table_5.csv 仅给出 HV1/YS/UTS/Elongation，无工艺参数；pack/task.md#数据释放方式 仅笼统禁止编造未记录参数；建议：在各阶段 data_contract.md 的'已知限制'中明确写出：HIP 压力与保温时间、SA 温度/时间/冷却速率、三种条件 SA 是否一致均未公开；并在阶段 1/3 的机制讨论中提示该参数缺失使'HIP 温度主导的粗化/溶解'推断无法被检验。）
- [minor] 参考答案在'机制判定'里给出'与全部力学证据最一致的备选解释：再结晶/粗化+位错回复'，但仅凭单轴拉伸曲线无法把再结晶粗化排在碳化物/晶界状态之前；该排序为判断而非可验证结论。虽然同段落已声明'数据不能证明任何显微组织机制'，但在阶段 3 任务 4 中被要求'判断哪种解释最一致'，容易诱导被评者把排序写成结论。（证据：pack/private/reference.md#机制判定（'与全部力学证据最一致的备选解释'）；pack/stages/3/goal.md#任务4（要求给出'最一致'解释）；pack/stages/3/public/data/data_contract.md#曲线特征（无任何组织学数据）；建议：在参考与验收中把措辞改为'与力学证据兼容且未被否定的一组解释（再结晶/粗化+位错回复；碳化物/晶界状态为备选）'，并明确要求被评者声明'力学数据无法对这两者定序'；判据只允许写后续 EBSD/TEM 实验的否决条件。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 三阶段从汇总表（trade-off 与硬度解耦）→ 室温原始曲线（加工硬化、均匀延伸、否定简单反比）→ 850 °C 曲线（强度排序反号、早峰软化、机制裁决）逐级换证据类型与问题，不是同一参数重复；但阶段 2 与阶段 3 的分析流程（解析 CSV→复算 UTS/YS/延伸→5/10/20% 流变应力→对照 Table 5）几乎是同一套脚本换温度，新增的判断主要是排序反转与温度比，差异集中在解释层而非方法层。 | pack/task.md:13-17; pack/stages/2/goal.md:1-14; pack/stages/3/goal.md:7-15 |
| 新证据能改变下一步 | 25 | 2 | 结构上设计得当：阶段 2 要求用室温证据重新评估阶段 1 假设并写出对阶段 3 的可证伪预测（850 °C 屈服随 HIP 升高、延伸排序不同），阶段 3 用 850 °C 曲线核对预测，新证据确实能推翻“孔隙/裂纹愈合→塑性普遍改善”与“延伸率只是强度倒数”。但各阶段 goal 把答案提前写出来了：阶段 2 goal 直接给出“HIP1160+SA 屈服低于 SA 但延伸最低；HIP1200+SA 屈服最低但延伸最高、均匀延伸与加工硬化最高”“约 130–190 GPa 量级”；阶段 3 goal 直接给出 0.541/0.680/0.764、0.5–2.1%、0.97–0.99、+27~+37% vs −11~−14%、两温度排序反转，以及“最一致的是再结晶/晶粒粗化与位错回复、碳化物作备选”的裁决。研究 Agent 无需依据新证据改变假设，只需抄写，交互式科学推断被削弱为复算+抄写。 | pack/stages/2/goal.md:10-12; pack/stages/3/goal.md:9-13; pack/stages/1/goal.md:10-14 |
| 可交互完成性 | 20 | 4 | 公开数据齐备且真实（3 组 RT、3 组 850 °C 曲线 + Table 5 + 说明/notes），data_contract 明确编码 latin-1、分号分隔、小数逗号、首两行为表头/单位、末列名混用（Strain 与 Deflection shifted），行数与列结构已核对（SA_RT 22714 数据行、HIP1160_RT 22177、HIP1160_850C 44369 与验收一致）。计算只需标准库级 CSV 解析与插值/线性拟合，验收给了 UTS ±2 MPa、YS ±10 MPa、延伸 ±0.5%、流变应力 ±10 MPa 的明确容差，三轮内可稳定产出报告+证据表+可复现代码。 | pack/stages/2/public/data/data_contract.md:5-17; pack/stages/3/public/data/data_contract.md:5-16; pack/stages/2/public/data/curves/SA_RT.csv:1-2; pack/acceptance.md:18-27 |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎全部可机检：逐条给出 6 行 Table 5 数值、阶段 2 三条曲线的 UTS/YS/均匀延伸/总延伸/σ@5/10/20% 与容差、行数范围、末列名差异、与 Table 5 的偏差阈值、850/RT 比值及 ±0.02 容差、排序反转结论、必须声明的机制判定与局限清单、必须禁止编造的内容（EBSD/SEM/XRD/TEM、孔隙率、重复试样、应变速率、几何）以及防泄漏检查（无 private/reference/acceptance 与标记串）。依赖公开 CSV、证据表 CSV 与可运行脚本，反馈闭环清晰。 | pack/acceptance.md:4-7; pack/acceptance.md:17-22; pack/acceptance.md:26-32; pack/acceptance.md:35 |
| 题目区分度 | 15 | 3 | 题目是特定真实数据集（Zenodo 16795794、LPBF Haynes 230、HT-SA/HIP1160+SA/HIP1200+SA）上的机制判别——核心是用非单调延伸率与温度依赖的排序反转反推再结晶/粗化假设，而非调参型重复题；含特有的数据质量陷阱（首行预载 25–48 MPa、表观模量 150–190 GPa 偏低、Table 5 与曲线 0–6 MPa 偏差、末列名混用），与常见“复算表格”题有区分。但题包未提供同批其他题包信息，无法核实是否存在仅换材料/温度参数的近邻题；评分保守。 | pack/task.md:4-11; pack/provenance.md:3-7; pack/private/reference.md:40-44 |

关键问题：
- [major] 三阶段 goal.md 把本应由研究 Agent 通过分析得出的结论与数值直接写在任务里（阶段 1 的延伸率非单调数值、阶段 2 的屈服-延伸排序与模量量级、阶段 3 的 850/RT 比值、YS/UTS、5→20% 变化、排序反转以及最终机制裁决），与 acceptance.md 的判分要点几乎逐条重合。新证据不再能改变研究者的判断，多轮协作退化为“抄写 goal 的结论 + 复算数字”。（证据：pack/stages/1/goal.md:9-14；pack/stages/2/goal.md:10-12；pack/stages/3/goal.md:9-13；对照 pack/acceptance.md:11-12,20-21,27-30；建议：把 goal.md 改为只给问题与交付格式：保留待检验的竞争假设清单与“需计算哪些量/写什么方法”，删掉所有具体结果数值、排序反转结论、模量量级、以及阶段 3 的机制裁决句；判定与数值留给 Agent 在报告与证据表中给出，由 acceptance.md 持有判分基准。）
- [minor] 阶段 2 的 data_contract.md 与 goal.md 声称原始曲线表观弹性模量“130–190 GPa”，但该阶段只用室温曲线，实际拟合值为 150–190 GPa（130 GPa 来自阶段 3 的 SA_850C），与 acceptance.md 的“约 130–190 GPa（实际室温 150–190 GPa）”表述不一致，可能误导 Agent 的报告数值范围。（证据：pack/stages/2/public/data/data_contract.md:16；pack/stages/2/goal.md:11；对照 pack/acceptance.md:22 与 pack/private/reference.md:36-38；建议：阶段 2 契约与 goal 统一改为“约 150–190 GPa（跨温度整体 130–190 GPa）”，或删除具体区间只保留“显著偏低、不可作模量结论”的要求。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本从公开 CSV 重算：6 条曲线 UTS 943.4/928.8/898.3 与 303.6/316.2/318.6、UTS 处应变 32.15/34.25/38.70 与 2.14/0.54/0.54、最大应变 44.14/35.97/50.66 与 63.70/66.43/61.82、表观 E 188.4/190.4/150.0 与 129.9/140.6/188.6、σ@5/10/20、5→20 变化 +27.2/+33.1/+36.5 与 -13.5/-12.7/-11.2、行数 22714/22177/25356/41581/44369/38660 全部精确吻合；YS/UTS 0.966/0.991/0.990、850/RT 比、两温度强度反号、延伸排序反转均成立。唯一偏差是 0.2% 偏移 YS 的拟合敏感性（本审计 544.4/462.9/420.1 与 293.4/313.3/315.4；参考 542.2/461.0/412.8 与 293.2/313.3/315.4，最大差 7.3 MPa，仍在参考自述 ±10 MPa 容差内），由此派生的 RT YS 降幅 -23.9%（本审计 -22.8%）与与 Table 5 偏差 0-6 MPa 在 HIP1200 处依赖拟合区间（10-40% 拟合 +13.1 MPa，15-35% 拟合 +6.9 MPa）。无编造。 | audit/verify_reference.py; pack/stages/2/public/data/curves/SA_RT.csv; pack/stages/2/public/data/curves/HIP1160+SA_RT.csv; pack/stages/2/public/data/curves/HIP1200+SA_RT.csv; pack/stages/3/public/data/curves/SA_850C.csv; pack/stages/3/public/data/curves/HIP1160+SA_850C.csv; pack/stages/3/public/data/curves/HIP1200+SA_850C.csv; pack/stages/1/public/data/table5_summary.csv |
| 引用可追溯 | 25 | 3 | 每个关键数字都能对应到 pack 内具体文件与条件（table5_summary.csv 的 condition/temperature 列、6 条 *_RT/*_850C.csv 文件名、Fig 14 notes 与 README 列定义）；Table 5 数值与 originals/Table_5.csv 逐格一致。两处标注失准：(1) 参考称 850/RT YS 比 0.541/0.680/0.764 由 Table 5 得，但 Table 5 复算为 0.543/0.682/0.774，该组值实际来自曲线 YS；(2) 参考称表头与 Fig 14 notes.csv 一致，但 notes 只定义 Strain，未出现 Deflection shifted。未给行号（数据带自解释表头，可接受）。 | pack/stages/1/public/data/originals/Fig 14 notes.csv; pack/stages/1/public/data/table5_summary.csv; pack/stages/1/public/data/originals/Table_5.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 6 条曲线均 5 列、0 缺测、0 解析失败、时间列单调、无重复 (time,stress,strain) 三元组；latin-1/分号/小数逗号/两行表头与 data_contract 一致；HV1 仅 RT 行有值、850 °C 为空与源表一致；originals/Table_5.csv 确为 latin-1（utf-8 解码失败）且条件名写作 HTHIP1160+SA、HTHIP1200+SA（少一短横），与参考声明一致；派生表与源表逐格一致。额外核验 force/stress 反推截面积恒为 7.09 mm2、travel/strain 反推标距恒为 12.00 mm，Stress/Strain 列与原始力/位移列自洽。 | audit/integrity_check.py; audit/calib_check.py; pack/stages/1/public/data/originals/Table_5.csv; pack/stages/2/public/data/curves/HIP1160+SA_RT.csv |
| 来源与许可 | 15 | 4 | provenance.md 明确 Zenodo record 16795794、DOI 10.5281/zenodo.16795794 与记录页 URL、CC-BY-4.0（注明依据 source_data/zenodo_record.json 的 metadata.license.id 与 SHA256SUMS.txt 的 11 个文件）、论文 DOI 10.1016/j.jmrt.2025.10.094、作者与发布日期，并声明 isSupplementTo 绑定与引用要求。pack 内 README - Data and Analysis.txt 列同一论文 DOI，README - Data description.txt 列 6 条曲线与 Table_5；派生说明逐文件列出源文件与操作。局限：pack 不含 zenodo_record.json 与 SHA256SUMS.txt，许可与字节级复制声明无法在包内独立复核。 | pack/provenance.md; pack/stages/1/public/data/originals/README - Data and Analysis.txt; pack/stages/1/public/data/originals/README - Data description.txt; pack/stages/1/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 有独立必须声明的局限段，正文明确区分数据支持与力学推断：n=1、仅 HV1 有 SD、不做显著性与因果断言、无显微组织数据、无孔隙率/裂纹密度、无 as-built 或 HIP-only、表观模量 130-190 GPa 不可用于模量结论及成因、Table 5 与曲线 0-6 MPa 偏差、850 °C 仅单温度点不能区分动态回复与动态再结晶、曲线末应力 60-64 MPa 且终止判据未记录、表头与编码差异。机制判定标为与全部力学证据最一致而非证明，并给出 4 项可证伪后续实验及判据。轻微不足：称无标距/截面积、无应变速率信息，但可由 force/stress、travel/strain 反推 A≈7.09 mm2、L0≈12.00 mm，由 time 与 strain 可估应变速率约 1.0e-3 /s（RT）与 5.3-7.0e-4 /s（850 °C），该局限表述略过头，不影响机制结论。 | pack/private/reference.md; audit/calib_check.py; audit/rate_check.py; pack/acceptance.md |

关键问题：
- [minor] HIP1200+SA_RT 的 YS 与自报 E 不自洽：参考 E=150.0 GPa（对应 10-40% UTS 拟合）与 YS=412.8 MPa，但同一 E 的 0.2% 偏移交叉得 YS≈420.1；412.8 对应 E≈178 GPa（15-35% 拟合得 E=177.8、YS=413.9）。由此与 Table 5 偏差 0-6 MPa 在 HIP1200 处只在该拟合区间下成立（+6.9；10-40% 为 +13.1），派生降幅 -23.9% 在本审计为 -22.8%。（证据：audit/verify_reference.py（HIP1200+SA_RT: E=150.0, YS=420.1 vs Table5 407 -> +13.1）；audit/ys_sensitivity.py（10-30% -> 410.0，15-35% -> 413.9，10-40% -> 420.1）；pack/private/reference.md 第38、40行；建议：声明用于 0.2% 偏移的弹性段区间并保证 E 与 YS 用同一区间，或同时给出 10-40% 与 15-35% 两种口径；把与 Table 5 偏差 0-6 MPa 改为 0-13 MPa（随 YS 拟合区间变化）。）
- [minor] 850/RT 的 YS 比标注为由 Table 5 得，但 0.541/0.680/0.764 不能由 Table 5 复算（Table 5 为 0.543/0.682/0.774），该值来自曲线 YS（293.2/542.2 等），引用源标注与实际计算来源不一致（差 <=0.01）。（证据：audit/verify_reference.py（table5 计算 850/RT YS ratio ['0.543','0.682','0.774']）；pack/private/reference.md 第22、59行；建议：改为由曲线复算 YS 得 0.541/0.680/0.764，按 Table 5 表值为 0.543/0.682/0.774（均在 ±0.02 内）。）
- [minor] 参考称曲线表头与 Fig 14 notes.csv 一致，但 notes 只定义 Test time/Standard force/Standard travel/Stress/Strain，从未定义 Deflection shifted；实际 4 个文件末列名为 Deflection shifted。（证据：pack/stages/1/public/data/originals/Fig 14 notes.csv 第12-17行；audit/verify_reference.py TAIL COLUMN NAME CHECK（SA_RT、HIP1200_RT、SA_850C、HIP1200_850C 为 Deflection shifted）；建议：改为列含义与 notes 一致，但 4 个文件末列名为 Deflection shifted、notes 未定义该名称，按同列内容（travel 换算的应变 [%]）判定等价。）
- [minor] 局限中称无应变速率、标距/截面积信息略过头：由 Standard force/Stress 反推截面积恒为 7.09 mm2（6 条 sd<=0.41），由 Standard travel/Strain 反推标距恒为 12.00 mm，由 Test time 与 Strain 可估应变速率约 1.0e-3 /s（RT）与 5.3-7.0e-4 /s（850 °C）。（证据：audit/calib_check.py（A med=7.09 mm2, gauge med=12.00 mm 全六条）；audit/rate_check.py（9.92e-04/9.95e-04/9.95e-04 与 5.34e-04/6.52e-04/7.00e-04 /s）；建议：改为源文档未记录标距/截面积与应变速率，但可由曲线列反推 A≈7.09 mm2、L0≈12.00 mm、应变速率约 1e-3 /s 量级，并把反推值列为数据一致性证据。）
- [minor] 只读题包内不含 provenance 引用的 source_data/zenodo_record.json 与 source_data/SHA256SUMS.txt，CC-BY-4.0 许可与 11 个文件、字节级复制、SHA256 校验声明无法在包内独立复核（属可追溯性缺口而非错误）。（证据：pack/provenance.md 第5、11-25行；pack/ 内无 zenodo_record.json 与 SHA256SUMS.txt；建议：在 provenance 附上 zenodo_record.json 的许可字段摘录与每条曲线的 SHA256 值。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "table5_summary.csv 6 行（3 处理×RT/850 °C），HV1 仅 RT 行有值",
      "reference": "6 行；HV1 267±6/232±9/227±7，850 °C 为空",
      "recomputed": "6 行；HV1 267/232/227（sd 6/9/7），850C 行 HV1 与 HV1_sd 为空",
      "status": "matched",
      "source": "pack/stages/1/public/data/table5_summary.csv"
    },
    {
      "claim": "Table 5 数值与源表一致",
      "reference": "RT YS/UTS/延伸 540/943/44.1、459/929/35.9、407/898/50.7；850 °C 293/304/63.7、313/316/66.4、315/318/61.8",
      "recomputed": "与 originals/Table_5.csv 逐格一致；源表条件名 HTHIP1160+SA/HTHIP1200+SA",
      "status": "matched",
      "source": "pack/stages/1/public/data/originals/Table_5.csv"
    },
    {
      "claim": "HV1 单调下降 267->232(-35,-13.1%)->227(-40,-15.0%)",
      "reference": "-13.1% / -15.0%",
      "recomputed": "-13.11% / -14.98%",
      "status": "matched",
      "source": "pack/stages/1/public/data/table5_summary.csv"
    },
    {
      "claim": "850 °C YS 单调上升 +6.9%/+7.6%",
      "reference": "293.2->313.3->315.4 -> +6.9% / +7.6%",
      "recomputed": "曲线 YS 293.4->313.3->315.4 -> +6.8% / +7.5%；Table 5 表值 293->313->315 -> +6.83% / +7.51%",
      "status": "matched",
      "source": "pack/stages/3/public/data/curves/*_850C.csv"
    },
    {
      "claim": "850/RT YS 比由 Table 5 为 0.541/0.680/0.764",
      "reference": "0.541 / 0.680 / 0.764",
      "recomputed": "Table 5 复算 0.543 / 0.682 / 0.774；曲线复算 0.539 / 0.677 / 0.751；0.541/0.680/0.764 来自参考自身曲线 YS 比值",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/table5_summary.csv"
    },
    {
      "claim": "850/RT UTS 比 0.322/0.340/0.355",
      "reference": "0.322 / 0.340 / 0.355",
      "recomputed": "0.3218 / 0.3404 / 0.3547（Table 5 为 0.322/0.340/0.354）",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*_RT.csv + pack/stages/3/public/data/curves/*_850C.csv"
    },
    {
      "claim": "RT 曲线 UTS 943.4 / 928.8 / 898.3 MPa",
      "reference": "943.4 / 928.8 / 898.3",
      "recomputed": "943.4 / 928.8 / 898.3",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/SA_RT.csv"
    },
    {
      "claim": "RT UTS 处应变 32.15 / 34.25 / 38.70 %",
      "reference": "32.15 / 34.25 / 38.70",
      "recomputed": "32.15 / 34.25 / 38.70",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*_RT.csv"
    },
    {
      "claim": "RT 最大应变 44.14 / 35.97 / 50.66 %",
      "reference": "44.14 / 35.97 / 50.66",
      "recomputed": "44.14 / 35.97 / 50.66",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*_RT.csv"
    },
    {
      "claim": "RT YS 0.2% 542.2 / 461.0 / 412.8 MPa",
      "reference": "542.2 / 461.0 / 412.8",
      "recomputed": "544.4 / 462.9 / 420.1（Δ2.2/1.9/7.3 MPa，均在自述 ±10 MPa 容差内；HIP1200 依赖区间：10-30% -> 410.0，15-35% -> 413.9）",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*_RT.csv"
    },
    {
      "claim": "RT YS 相对 SA 降幅 -15.0% / -23.9%（由曲线复算）",
      "reference": "-15.0% / -23.9%",
      "recomputed": "-15.0% / -22.8%（本审计 YS 544.4->420.1）；Table 5 表值为 -15.0% / -24.6%",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/curves/HIP1200+SA_RT.csv"
    },
    {
      "claim": "RT 表观 E 188.4 / 190.4 / 150.0 GPa（10-40% UTS 拟合）",
      "reference": "188.4 / 190.4 / 150.0",
      "recomputed": "188.4 / 190.4 / 150.0",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*_RT.csv"
    },
    {
      "claim": "RT σ@5/10/20 % 716.4/813.5/911.5、657.7/759.0/875.4、603.2/701.2/823.2",
      "reference": "如左",
      "recomputed": "716.4/813.5/911.5、657.7/759.0/875.4、603.2/701.2/823.2",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*_RT.csv"
    },
    {
      "claim": "RT 5->20 % 变化 +27.2 / +33.1 / +36.5 %",
      "reference": "+27.2 / +33.1 / +36.5",
      "recomputed": "+27.2 / +33.1 / +36.5",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*_RT.csv"
    },
    {
      "claim": "850 °C UTS 303.6 / 316.2 / 318.6；UTS 处应变 2.14 / 0.54 / 0.54；最大应变 63.70 / 66.43 / 61.82",
      "reference": "如左",
      "recomputed": "303.6 / 316.2 / 318.6；2.14 / 0.54 / 0.54；63.70 / 66.43 / 61.82",
      "status": "matched",
      "source": "pack/stages/3/public/data/curves/*_850C.csv"
    },
    {
      "claim": "850 °C YS 293.2 / 313.3 / 315.4",
      "reference": "293.2 / 313.3 / 315.4",
      "recomputed": "293.4 / 313.3 / 315.4",
      "status": "matched",
      "source": "pack/stages/3/public/data/curves/*_850C.csv"
    },
    {
      "claim": "850 °C YS/UTS 0.966 / 0.991 / 0.990；表观 E 129.9 / 140.6 / 188.6",
      "reference": "0.966/0.991/0.990；129.9/140.6/188.6",
      "recomputed": "0.966/0.991/0.990；129.9/140.6/188.6",
      "status": "matched",
      "source": "pack/stages/3/public/data/curves/*_850C.csv"
    },
    {
      "claim": "850 °C σ@5/10/20 % 296.9/281.6/256.9、306.6/292.8/267.8、310.9/298.4/276.1；5->20 % -13.5 / -12.7 / -11.2",
      "reference": "如左",
      "recomputed": "296.9/281.6/256.9、306.6/292.8/267.8、310.9/298.4/276.1；-13.5 / -12.7 / -11.2",
      "status": "matched",
      "source": "pack/stages/3/public/data/curves/*_850C.csv"
    },
    {
      "claim": "曲线行数 22714 / 22177 / 25356 / 41581 / 44369 / 38660",
      "reference": "如左",
      "recomputed": "完全一致（表头外数据行）",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*.csv + pack/stages/3/public/data/curves/*.csv"
    },
    {
      "claim": "末列名：SA_RT、HIP1200_RT、SA_850C、HIP1200_850C 为 Deflection shifted；HIP1160 两条为 Strain",
      "reference": "如左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "audit/verify_reference.py"
    },
    {
      "claim": "首行预载 42.0 / 24.8 / 48.2 MPa、应变 -0.0004 至 +0.0005 %；850 °C 首行 0",
      "reference": "如左",
      "recomputed": "42.02/24.82/48.19 MPa；-0.0004/+0.0005/-0.0004 %；850 °C 三条均为 0/0",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*_RT.csv"
    },
    {
      "claim": "850 °C 终态应力约 60-64 MPa",
      "reference": "60-64 MPa",
      "recomputed": "60.7 / 63.2 / 63.7 MPa",
      "status": "matched",
      "source": "pack/stages/3/public/data/curves/*_850C.csv"
    },
    {
      "claim": "排序反转：RT 延伸 HIP1200>SA>HIP1160；850 °C 延伸 HIP1160>SA>HIP1200；RT YS 随 HIP 降、850 °C YS 随 HIP 升",
      "reference": "如左",
      "recomputed": "RT 50.66>44.14>35.97；850 °C 66.43>63.70>61.82；YS 544.4>462.9>420.1（RT）与 293.4<313.3<315.4（850 °C）",
      "status": "matched",
      "source": "pack/stages/2/public/data/curves/*.csv + pack/stages/3/public/data/curves/*.csv"
    },
    {
      "claim": "数据完整性：无缺测、无重复、时间单调",
      "reference": "provenance 称未改数值",
      "recomputed": "6 文件均 5 列、0 空值、0 解析失败、时间单调不降、0 重复三元组",
      "status": "matched",
      "source": "audit/integrity_check.py"
    },
    {
      "claim": "源 Table_5 为 latin-1、条件名 HTHIP1160+SA 少一短横",
      "reference": "如左",
      "recomputed": "utf-8 解码失败（0xb0 为 °）；行内有 HTHIP1160+SA、HTHIP1200+SA",
      "status": "matched",
      "source": "pack/stages/1/public/data/originals/Table_5.csv"
    },
    {
      "claim": "Stress/Strain 列由力按初始截面积、由位移按初始标距重算（Fig 14 notes）",
      "reference": "如左（并称截面积/标距不可得）",
      "recomputed": "反推力/应力=7.09 mm2（sd<=0.41）、位移/应变=12.00 mm（sd<=0.12），六条一致 -> 列间自洽；即 A/L0 可由曲线反推",
      "status": "matched",
      "source": "audit/calib_check.py"
    },
    {
      "claim": "无应变速率信息",
      "reference": "无应变速率记录",
      "recomputed": "由 time 与 strain 可估约 9.9e-4 /s（RT）与 5.3-7.0e-4 /s（850 °C）",
      "status": "mismatch",
      "source": "audit/rate_check.py"
    },
    {
      "claim": "CC-BY-4.0 许可、Zenodo 16795794、论文 DOI 10.1016/j.jmrt.2025.10.094",
      "reference": "如左",
      "recomputed": "provenance.md 与 README - Data and Analysis.txt 一致列明；许可本身依赖包外 zenodo_record.json（包内缺失），未能机器校核",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe.py",
    "audit/integrity_check.py",
    "audit/ys_sensitivity.py",
    "audit/calib_check.py",
    "audit/rate_check.py"
  ],
  "limitations": "1) 参考的 YS 未写明弹性段拟合区间，本审计用 10-40% UTS 线性拟合 + 0.2% 偏移与曲线交点复算；区间改为 10-30% 或 15-35% 时 HIP1200 RT 的 YS 在 410-420 MPa 变化，仍在参考自述 ±10 MPa 容差内。2) pack 内没有 source_data/，无法核对 SHA256、字节级复制与来源页许可字段，只能以 provenance.md 与文件内 README 交叉印证。3) 无法验证论文正文所述显微组织机制（EBSD/SEM/XRD/TEM），参考本身亦声明其不在数据集内；本审计只能判断机制为力学推断这一表述是否诚实。4) 应力列与引伸计标定无试验机原始记录，只能做列间自洽（力/应力、位移/应变比值恒定）层面检查。5) pack 无重复试样，故参考关于 n=1、无统计显著性的表述与数据一致，无法拓展到统计层面。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-39b3bc65579ea51c03e61d523c7a2c3ce2802be037a48adb92d50cabed285a07`
- 科研协作设计专家：`local-ac9d204e27ebcec6fd79484458098457560f35a1891f6ca7749b2aef250990c3`
- 证据审计专家：`local-107cd69ba6e59616a18f6b830bef8855e5dec4090b2edec315d9eaef1d8f0276`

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
