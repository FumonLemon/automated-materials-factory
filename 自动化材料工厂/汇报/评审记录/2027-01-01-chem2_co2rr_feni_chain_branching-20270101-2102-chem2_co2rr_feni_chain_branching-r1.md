# 题包评审报告：chem2_co2rr_feni_chain_branching / 20270101-2102-chem2_co2rr_feni_chain_branching-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T21:04:06+08:00 · 完成：2027-01-01T21:04:06+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | pass | 问题真实可证伪、数值与 CSV 逐项吻合（α 0.3676/0.4318、C2+/C1 1.58/1.57/1.42、KIE 均值、13C ≥1 甲醛碳 0.84–0.95 等均复算一致），无编造；仅存在“50 mM 几乎无效”与 −0.75 V 排序反转未限定、以及少量题包外条件细节等轻微表述问题。 |
| 科研协作设计专家 | 95.0 | revise | 三阶段机制判别设计自然、证据链完整且可交互完成，但阶段 3 的 α 验收值与题面线性拟合口径不符，阶段 2 对 50 mM FAD “基本无影响”的表述与公开支化比数据局部矛盾，需修正验收后再用。 |
| 证据审计专家 | 100.0 | pass | 参考答案的全部关键数值、趋势与条件筛选均能由独立脚本从公开 CSV 复现，仅存在两处不影响结论的表述/数据注释小瑕疵。 |

- **总分：92.08 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：用醛/碘代烷/乙炔共进料、13CO2+HCHO 同位素体、脉冲电位与 D2O KIE 来区分“*CO 与不饱和 C1/C2 中间体偶联”与“*CH2 加氢”两条竞争路径，符合同类 Nature Catalysis 工作的机理讨论框架。参考答案给出了明确的可证伪点（甲醛碳不并入骨架、150 mM FAD 不改变支化比均未出现），且对反 KIE 明确给出替代解释（D 覆盖、氢化物来源、pH/pKa），未见明显科学错误。小瑕疵是“F 掺杂提高烃总量”未限定电位（−0.75 V 时 F-Ni 烃 FE 反而低于 Ni(OH)2），不影响假设本身成立。 | pack/task.md#研究背景与约束; pack/private/reference.md#阶段2-综合与#阶段3-机制判别; pack/stages/2/public/data/isotope_13co2_hcho.csv; pack/stages/3/public/data/deuteration_kie.csv |
| 量纲、单位与条件 | 25 | 3 | 单位体系总体正确完整：FE 为 %、产率为 nmol min−1 cm−2、脉冲表为 PPM 与 mass fraction、α 为无量纲，KIE 列明确定义为 rate_H2O/rate_D2O，参考答案对 <1 与 >1 的方向判读正确；阶段 1 README 标注电位为 vs RHE，FE 求和 94.8–98.4% 已核对（94.79–98.39）。不足：阶段 2/3 的电位未标注参比标尺；deuteration_kie/fe/chain_distribution 三个 CSV 不含样品、电位、电解液浓度等条件字段；deuteration_chain_distribution 中 H2O 的 mass_fraction_Wn 之和仅 0.608（按 D2O 的 C1–C4 质量总和归一），README 只披露了 static ΣWn=1.0316 与 C5 空白，未披露这一归一化 quirk（因斜率对整体缩放不变，不影响 α）；参考答案提到的“0.05 M K2CO3”在题包数据中无出处。 | pack/stages/1/public/data/README.md; pack/stages/3/public/data/README.md; pack/stages/3/public/data/deuteration_chain_distribution.csv; pack/stages/3/public/data/deuteration_kie.csv#KIE_H_over_D; pack/private/reference.md#关键局限 |
| 对照与可比性 | 25 | 3 | 主要对照设置正确：阶段 1 在 −0.75/−1.0/−1.15 V 同一电位下比较 F-Ni-1/2/3 与 Ni(OH)2 并带 s.d.；阶段 2 共进料（FAD/AAD/C2H2）均有同表 CO2R 基准列，碘代烷表无 CO2R 基准这一点参考答案已如实指出；阶段 3 静态/脉冲 α 明确统一到 C1–C4 拟合范围并给出 C1–C5 对照值（0.3522 / 0.5306），可比性处理得当。不足：阶段 3 static 是 Fig. 6c 脉冲体系里的静置基线（条件名 -2.25 V），与阶段 1 Fig. 2g 的 −1.0 V α 并非同一电位，参考答案仅说“同量级”未点出电位差；deuteration 数据缺样品/电位元数据，无法确认与 F-Ni-1 静态数据同一样品；所有数据均无温度记录；探针实验“同一反应器/样品 F-Ni-1”只在 goal.md 口头声明，CSV 内无样品字段。 | pack/stages/1/goal.md; pack/stages/2/goal.md#新增公开数据; pack/stages/3/goal.md#1; pack/stages/3/public/data/chain_distribution_static_pulsed.csv; pack/stages/3/public/data/pulse_condition_products.csv#F-Ni-1 static CO2R; pack/stages/2/public/data/iodide_cofeed_rates.csv |
| 数据与结论一致性 | 25 | 3 | 对参考答案的关键数值逐项复算均与 CSV 一致：HC FE 倍数 1.89/1.76/1.58，C2+/C1 1.58/1.57/1.42 vs 1.02，α 差 +0.022–0.039 同号，乙醛 −1.0 V 乙醇 24.66%，FAD 支化比 2.06× 与 2.76×，13C 含≥1 个甲醛碳 0.840/0.943（C2）、0.840/0.949（C3），静态 α 0.3676、脉冲 α 0.4318，D2O 烃 FE 合计 22.145 vs 7.887（2.81×），KIE 均值（CH4 0.868、C2H4 0.494、H2 2.862 等）全部核对无误，未见编造的关键数值。问题：(1) “50 mM 几乎无效”与其自身列出的 pentene isomer/1-pentene 0.792→1.481（1.87×）及 isobutene/1-butene 0.460→0.567（1.23×）矛盾，实际只有 isobutane/n-butane（0.315→0.313）不变；(2) 标题结论“F 掺杂提高烃总量”未限定 −1.0 V，而 −0.75 V 时 F-Ni HC FE（4.15–4.72）低于 Ni(OH)2（5.18）；(3) 局限中“脉冲波形参数不在数据中”与 pulse_condition_products 已含 −2.25 V/−0.2 V 与 tc/ta 不符，“n=1–3”“0.05 M K2CO3”在题包内无数据支撑。 | pack/private/reference.md#阶段1、#阶段2、#阶段3、#关键局限; pack/stages/2/public/data/fad_branching_ratios.csv; pack/stages/1/public/data/fe_summary.csv#−0.75V 行; pack/stages/3/public/data/pulse_condition_products.csv; pack/stages/3/public/data/deuteration_fe.csv; pack/acceptance.md#阶段1与阶段2 |

关键问题：
- [minor] “FAD 50 mM 基本无影响 / 几乎无效”与同表数据不符：仅 isobutane/n-butane 未变（0.3148→0.3132），而 isopentane/n-pentane 升 7%、isobutene/1-butene 升 23%、pentene isomer/1-pentene 升 87%（0.792→1.481）。该表述同时写入 acceptance.md，会诱导作答者忽略真实变化。（证据：pack/stages/2/public/data/fad_branching_ratios.csv；pack/private/reference.md#阶段2-支化比；pack/acceptance.md 第 9 行；建议：把结论限定为“50 mM 对 C4 烷烃支化比（isobutane/n-butane）无影响，对 C5 与戊烯异构体支化比已有明显提升”，并相应修改 acceptance.md 的表述。）
- [minor] “F 掺杂同时提高烃量与链增长”未限定电位；在 −0.75 V 下 F-Ni-1/2/3 的 HC FE 为 4.72/4.61/4.15%，反而低于 Ni(OH)2 的 5.18%，只有 CO FE 升高、H2 降低。该浓度/电位依赖被忽略。（证据：pack/stages/1/public/data/fe_summary.csv（−0.75 V 四行）；pack/private/reference.md#阶段1；pack/acceptance.md 第 8 行；建议：在结论与验收条件中注明“烃总量提升仅在 −1.0 V 成立，−0.75 V 时烃 FE 排序反转”，或把该条固定为“−1.0 V 下”。）
- [minor] 参考答案的局限与条件描述中有题包数据无法核验的内容：“0.05 M K2CO3”“n=1–3”在 pack/ 中无出处；“脉冲波形参数不在数据中”与 pulse_condition_products.csv 已给出 −2.25 V/−0.2 V 及 tc/ta 矛盾。（证据：pack/private/reference.md#关键局限；pack/stages/3/public/data/pulse_condition_products.csv；全包无电解液浓度/重复数文件；建议：改为可核验表述（如“电解液组成与重复数不在题包数据中，需查论文/SI”），并把“脉冲波形参数”改为“脉冲电位程序的完整时序（含占空/斜坡）不在数据中”。）
- [minor] deuteration_chain_distribution.csv 中 H2O 的 mass_fraction_Wn 合计仅 0.608（作者按 D2O 侧 C1–C4 质量总和归一），README 只披露 static ΣWn=1.0316，未披露此归一化 quirk；deuteration 三个文件也缺少样品、电位、电解液元数据。（证据：pack/stages/3/public/data/deuteration_chain_distribution.csv；pack/stages/3/public/data/README.md；建议：在阶段 3 README 的 quirk 说明中补充 H2O 侧归一化分母；并注明 deuteration 数据对应的样品/电位/电解液（若源表未给则标注“源表未给”）。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段呈清晰的漏斗式递进：阶段 1 用 FE 与 α 建立“F 掺杂提高链增长”这一待解释事实，阶段 2 用醛还原/共进料/13C 检验具体中间体假说，阶段 3 用脉冲和 D2O KIE 做独立验证并处理“*CH2 加氢”竞争解释；问题对象和证据层级均不同，并非换参数重复。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新增资料具备使研究者修正假设的空间：醛单独还原时醇 FE 远高于烃 FE，迫使“醛直接作为中间体”的朴素说法细化为经脱氧生成不饱和表面物种；AAD/乙炔的支化比变化说明长链增长不等于支化；脉冲单独使支化比约 2.19×，削弱“支化只靠外加甲醛”的单一解释；KIE 的普遍反 KIE 又迫使区分 *CH2 加氢与 D 覆盖/质子来源等替代解释。 | pack/stages/2/goal.md; pack/stages/2/public/data/aldehyde_reduction.csv; pack/stages/2/public/data/aad_acetylene_branching_ratios.csv; pack/stages/3/goal.md; pack/stages/3/public/data/deuteration_kie.csv; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 数据量小、CSV 字段明确，分析主要为求和、比值、线性拟合和分类汇总，无需外部检索或大型模拟；每阶段目标都写明了要计算的量和交付物，科研 Agent 可在有限轮次内产出报告、证据表和可复现代码。个别数据缺口（碘代烷无 CO2R 基准）不影响主线完成。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md |
| 验收条件可检查性 | 20 | 3 | 验收条件对报告、三张证据 CSV、可复现代码、阶段数值、来源许可和局限数量都给出了可核查要求，整体可检查性强；但存在数值基准与题面方法不一致、以及要求报告一个与数据局部矛盾结论的问题，会误伤做对分析的回答。 | pack/acceptance.md; pack/stages/3/goal.md; pack/stages/3/public/data/chain_distribution_static_pulsed.csv; pack/stages/2/public/data/fad_branching_ratios.csv |
| 题目区分度 | 15 | 4 | 题目围绕 F 掺杂 Ni 的链增长/支化机制判别，综合 C2+/C1、α、醛/碘代烷/乙炔共进料、13C 同位素体、脉冲网格和 D2O KIE 多类证据，不是单纯的 CO2RR FE 计算或换电位/换催化剂参数题；机制判别框架和证据组合与常规电催化题有足够差异。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |

关键问题：
- [major] 阶段 3 的 α 验收基准与题面规定的拟合方法不一致。按 goal 指定“ln(Wn/n) vs n 线性拟合”，对链分布表按碳数聚合 C1–C4 质量分数，静态得约 0.403、脉冲得约 0.466；但 acceptance 和 reference 要求 0.368/0.432。用同一线性方法拟合静态 C1–C5 得约 0.352，恰与 reference 的“含 C5 为 0.3522”一致，说明 reference 的 C1–C4 数值并非按所述口径算出。做对线性拟合的 Agent 会因核心数值偏离而无法通过验收。（证据：pack/stages/3/goal.md（任务 1）；pack/stages/3/public/data/README.md（0.368/0.352 注记）；pack/stages/3/public/data/chain_distribution_static_pulsed.csv；pack/acceptance.md（static α ≈0.368 / pulsed α ≈0.432）；pack/private/reference.md（0.3676/0.4318）；建议：统一 α 估计口径：若坚持 ln(Wn/n) 线性拟合并聚合 C1–C4，将 reference/acceptance 改为约 0.403/0.466 并给出容差；若采用非线性 Flory–Schulz 拟合，则在 goal/README 明确说明该公式与拟合口径，并同步验收数值。）
- [major] 验收要求“说明 50 mM 基本无影响”，但公开数据中 50 mM FAD 并非对所有支化/异构指标都无影响：pentene isomer/1-pentene 从 0.792 升至 1.481（约 1.87×），isobutene/1-butene 从 0.460 升至 0.567（约 1.23×）；真正几乎不变的是异丁烷/正丁烷和异戊烷/正戊烷等烷烃支化比。将该要求写死会迫使报告做出与数据局部矛盾的概括，并掩盖“烯烃异构化对 C1 供给更敏感”的有价值发现。（证据：pack/acceptance.md（阶段 2 要求“并说明 50 mM 基本无影响”）；pack/stages/2/public/data/fad_branching_ratios.csv（pentene isomer/1-pentene: 0.7915→1.4813；isobutene/1-butene: 0.4597→0.5672）；pack/private/reference.md（“50 mM 几乎无效 → 存在 C1 供给阈值效应”）；建议：将验收改为区分产物类别：50 mM 对 C4/C5 烷烃支化比基本无影响，但显著提高戊烯异构体/1-戊烯比；阈值效应仅针对烷烃支化，或要求讨论两类响应差异。）
- [minor] 13C 验收写作“甲醛碳并入 C2 的占比约 0.76–0.84（按定义注明）”，但 0.76 与 0.84 分别对应 50 mM 下 C2H4 的“恰含 1 个 HCHO 碳”和“至少含 1 个 HCHO 碳”两种定义，且未涵盖 150 mM 下“至少含 1 个”约 0.944 的结果；验收口径不够明确，容易把正确使用另一合理定义的报告判错。（证据：pack/acceptance.md（阶段 2 13C 条目）；pack/stages/2/public/data/isotope_13co2_hcho.csv（50 mM C2H4: 0.159/0.760/0.080；150 mM: 0.056/0.768/0.175）；pack/stages/2/goal.md（要求 50/150 mM）；建议：在验收中明确“按恰含 1 个 HCHO 碳/至少含 1 个 HCHO 碳”两种定义分别给出 50 mM 与 150 mM 的期望值，例如 50 mM 恰含 1 个约 0.760、至少含 1 个约 0.841，150 mM 至少含 1 个约 0.944。）
- [minor] 阶段 2 列出了 iodide_cofeed_rates.csv，但该表只有 CH3I、C2H5I 两列而没有纯 CO2R 基准，阶段 2 任务又未明确要求如何使用它；Agent 可能在此浪费轮次，或误把 CH3I 列当基准计算倍数。reference 已承认“不能据此算出相对 CO2R 的倍数”，说明这是已知数据缺口。（证据：pack/stages/2/goal.md（数据清单与任务 2）；pack/stages/2/public/data/iodide_cofeed_rates.csv（仅 CH3I_CO2R 与 C2H5I_CO2R）；pack/private/reference.md（“表内无纯 CO2R 基准列……不能据此算出相对 CO2R 的倍数”）；建议：补充纯 CO2R 基准列，或在 goal/README 明确说明碘代烷数据只能做 CH3I 与 C2H5I 组间比较、不得计算相对 CO2R 倍数。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用独立脚本 audit/verify_reference.py 从三阶段公开 CSV 重算了参考答案中的全部关键数字与趋势：阶段1 HC FE 倍数(1.88/1.76/1.58)、CO FE 倍数(7.35/10.75/12.98)、C2+/C1(1.580/1.567/1.423 vs 1.021)、α 三电位 12 组值；阶段2 醛还原 FE、FAD/AAD 共进料倍数(3.87/3.22/4.23/4.81/4.51 与 AAD 5.15/1.49–2.09)、支化比倍数(2.06/2.76/3.95/1.91)、AAD/乙炔支化比、乙炔产率倍数(7.08/11.6/15.97/18.49)、13C 同位素体 ≥1 甲醛碳占比(0.8408/0.9437/0.8395/0.9486)；阶段3 static α(C1–C4=0.3676, C1–C5=0.3522)、pulsed α=0.4318、ΣWn=1.03156、脉冲网格 min/max/mean(60.60/133.87@tc8,ta4/98.12)、脉冲支化比倍数(2.19×/4.06×/5.21×)、15 项 KIE 三 set 均值、D2O/H2O FE 合计与各碳数倍数、D2O/H2O α(0.5107/0.3889, C1–C4 0.5306) 全部在四舍五入精度内匹配，未发现任何编造或错算。 | audit/verify_reference.py; pack/private/reference.md; pack/stages/1/public/data/fe_summary.csv; pack/stages/1/public/data/hc_chain_fe.csv; pack/stages/1/public/data/chain_growth_alpha.csv; pack/stages/2/public/data/aldehyde_reduction.csv; pack/stages/2/public/data/aldehyde_cofeed_rates.csv; pack/stages/2/public/data/fad_branching_ratios.csv; pack/stages/2/public/data/aad_acetylene_branching_ratios.csv; pack/stages/2/public/data/acetylene_cofeed_rates.csv; pack/stages/2/public/data/isotope_13co2_hcho.csv; pack/stages/3/public/data/chain_distribution_static_pulsed.csv; pack/stages/3/public/data/pulse_grid.csv; pack/stages/3/public/data/pulsed_branching_ratios.csv; pack/stages/3/public/data/deuteration_kie.csv; pack/stages/3/public/data/deuteration_fe.csv; pack/stages/3/public/data/deuteration_chain_distribution.csv |
| 引用可追溯 | 25 | 4 | 每条关键数值都对应到明确的 CSV 文件、样品/条件/电位/浓度和产物名（如 F-Ni-1/2/3 与 Ni(OH)2、-0.85/-1/-1.15 V、FAD 50/150 mM、static/pulsed、D2O/H2O、各碳数产物）。抽查 40 余处均可按文件+行键定位；唯一轻微含糊是碘代烷条目写作「C2H5I 使 C2 烷烃 3.18 → 6.76」，其中 3.18 实际来自同表 CH3I_CO2R 列而非纯 CO2R 基准（参考自己也注明无 CO2R 列），但数值可追溯且同时给出了不能算相对 CO2R 倍数的警告。 | pack/private/reference.md; audit/verify_reference.py; pack/stages/2/public/data/iodide_cofeed_rates.csv |
| 数据完整性 | 20 | 4 | 行数与字段与 README 一致，无重复行；FE 求和范围复算为 94.79–98.39%（参考称 94.8–98.4% 正确）；静态 ΣWn=1.03156 与 pulsed C5 留空（α 用同一 C1–C4 碳数范围拟合）经代码确认，参考明确标注了拟合范围差异；aad_acetylene_branching_ratios.csv 中 C2H2 的 C4 行留空处理正确。轻微遗漏：Fig.7b 中 H2O 列 Wn 之和仅 0.6083（与 D2O 共用分母，非归一化），README 与参考均未提及，但不影响 α 斜率（尺度抵消），重算 α 与参考一致。 | pack/stages/3/public/data/deuteration_chain_distribution.csv; pack/stages/3/public/data/README.md; pack/stages/3/public/data/chain_distribution_static_pulsed.csv; pack/stages/2/public/data/aad_acetylene_branching_ratios.csv; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance.md 明确给出 Zenodo record 15300306、DOI 10.5281/zenodo.15300306、论文 DOI 10.1038/s41929-025-01370-1、发布日 2025-04-29、CC-BY-4.0 许可及 2027-01-01 核验日期、SHA256 校验说明与抽表脚本（evidence/extract_public.py），各阶段 README 也标明来源 xlsx sheet 与许可。唯一局限是 pack 未包含 SHA256SUMS.txt / 原始 xlsx / 抽表脚本，校验本身在题包内不可复演，但声明完整。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md |
| 不确定性与局限 | 10 | 4 | 「关键局限」列出 7 条具体局限（汇总源数据非原始 GC、单位混用与 FE 不闭合噪声、13C 同位素体为作者拟合不可独立反卷积、无重复/显著性仅单点比值、KIE 仅单一条件混有 pH/pKa 效应、电极材料细节不可重建、探针共进料不能证明原位中间体），并明确给出可证伪点（甲醛碳不并入骨架 / 150 mM FAD 不改变支化比），以及 KIE<1 不能单独证明 C–H 形成是决速步的替代解释；碘代烷条目主动声明缺基准列、无法算倍数，数据不足处理诚实。 | pack/private/reference.md; pack/acceptance.md |

关键问题：
- [minor] 碘代烷条目「C2H5I 使 C2 烷烃 3.18 → 6.76」把 CH3I_CO2R 列的 3.18 当作隐含基线呈现，语义上易误读为纯 CO2R 对照，而同句又声明表中无 CO2R 基准列。（证据：pack/stages/2/public/data/iodide_cofeed_rates.csv 仅含 CH3I_CO2R_rate=3.18048582 与 C2H5I_CO2R_rate=6.76243，无 CO2R 列；pack/private/reference.md 第 22 行；建议：改为「C2H5I 条件下 C2 烷烃 6.76，高于甲碘条件 3.18（3.18× ≈ 2.1×）；因无纯 CO2R 列，不能给出相对 CO2R 的倍数」。）
- [minor] deuteration_chain_distribution.csv 中 H2O 的 mass_fraction_Wn 之和为 0.6083、D2O 为 1.0930（二者共用 C1–C4 分母而非各自归一），README 未提示，参考答案也未说明；不影响 α（斜率对尺度不敏感），但读者直接从 Wn 求和会困惑。（证据：pack/stages/3/public/data/deuteration_chain_distribution.csv；audit/verify_reference.py 输出 H2O Wn sum=0.60833、D2O Wn sum=1.09301；建议：在 reference.md 与阶段 3 README 增加一句：Fig.7b 的 Wn 分母为 D2O 条件的 C1–C4 质量总和，H2O 列 Wn 之和约 0.61，α 拟合只依赖 Wn/n 的对数斜率、不受该缩放影响。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 -1.0V HC FE 8.30/7.76/6.94 vs 4.40，约 1.89/1.76/1.58 倍",
      "reference": "8.30/7.76/6.94 vs 4.40 (1.89/1.76/1.58×)",
      "recomputed": "8.295/7.765/6.942 vs 4.403 (1.884/1.763/1.577×)",
      "status": "matched",
      "source": "pack/stages/1/public/data/fe_summary.csv"
    },
    {
      "claim": "阶段1 CO FE 9.19/13.46/16.25 vs 1.25，7.3–13.0 倍",
      "reference": "9.19/13.46/16.25 vs 1.25 (7.3–13.0×)",
      "recomputed": "9.194/13.460/16.250 vs 1.252 (7.35/10.75/12.98×)",
      "status": "matched",
      "source": "pack/stages/1/public/data/fe_summary.csv"
    },
    {
      "claim": "阶段1 C2+/C1 = 1.58/1.57/1.42 vs 1.02",
      "reference": "1.58/1.57/1.42 vs 1.02",
      "recomputed": "1.5802/1.5673/1.4234 vs 1.0212",
      "status": "matched",
      "source": "pack/stages/1/public/data/hc_chain_fe.csv"
    },
    {
      "claim": "阶段1 α 三电位 F-Ni 0.366–0.393 vs Ni(OH)2 0.337–0.360，差约 +0.03",
      "reference": "0.393/0.392/0.389 vs 0.360；0.393/0.379/0.376 vs 0.354；0.366/0.370/0.370 vs 0.337",
      "recomputed": "精确匹配，差值 0.022–0.039 全为正",
      "status": "matched",
      "source": "pack/stages/1/public/data/chain_growth_alpha.csv"
    },
    {
      "claim": "阶段1 FE 之和 94.8–98.4%",
      "reference": "94.8–98.4%",
      "recomputed": "94.79–98.39%（8 行）",
      "status": "matched",
      "source": "pack/stages/1/public/data/fe_summary.csv"
    },
    {
      "claim": "阶段2 乙醛 -1.0V 乙醇 24.66%、乙烯 0.281%、乙烷 0.845%",
      "reference": "24.66/0.281/0.845",
      "recomputed": "24.66/0.281/0.845",
      "status": "matched",
      "source": "pack/stages/2/public/data/aldehyde_reduction.csv"
    },
    {
      "claim": "阶段2 FAD 相对 CO2R C2 烷烃×3.87、C2 烯烃×3.22、C3 烯烃×4.23、C4 烯烃×4.81、C5 烯烃×4.50；AAD C2 烷烃×5.15、烯烃×1.5–2.1",
      "reference": "3.87/3.22/4.23/4.81/4.50；5.15/1.5–2.1",
      "recomputed": "3.870/3.215/4.232/4.811/4.505；5.146/1.49–2.09",
      "status": "matched",
      "source": "pack/stages/2/public/data/aldehyde_cofeed_rates.csv"
    },
    {
      "claim": "阶段2 FAD150 支化比 2.06×/2.76×/3.95×/1.91×（50 mM 近乎无效）",
      "reference": "2.06/2.76/3.95/1.91",
      "recomputed": "2.063/2.763/3.946/1.910；50mM 0.313 vs 0.315",
      "status": "matched",
      "source": "pack/stages/2/public/data/fad_branching_ratios.csv"
    },
    {
      "claim": "阶段2 AAD/乙炔支化比数值",
      "reference": "Branch C4 0.359→0.199/0.148；Branch C5 0.586→0.424/0.398→0.277/0.246；2-pentene/1-pentene→0.813/1.046",
      "recomputed": "0.35869→0.19903/0.14764；0.58563→0.42357/0.39818/0.27743/0.24552；0.81256/1.04623",
      "status": "matched",
      "source": "pack/stages/2/public/data/aad_acetylene_branching_ratios.csv"
    },
    {
      "claim": "阶段2 乙炔共进料 C3H6×7.08、C5H10×11.6、丙醛×16.0、烯丙醇×18.5",
      "reference": "7.08/11.6/16.0/18.5",
      "recomputed": "7.081/11.596/15.970/18.486",
      "status": "matched",
      "source": "pack/stages/2/public/data/acetylene_cofeed_rates.csv"
    },
    {
      "claim": "阶段2 13C 含 ≥1 甲醛碳占比 C2H4 0.840/0.943，C3H6 0.840/0.949（150mM 2 个 0.422、3 个 0.131）",
      "reference": "0.840/0.943/0.840/0.949",
      "recomputed": "0.8408/0.9437/0.8395/0.9486；0.4217/0.1305",
      "status": "matched",
      "source": "pack/stages/2/public/data/isotope_13co2_hcho.csv"
    },
    {
      "claim": "阶段3 static α C1–C4=0.3676（C1–C5=0.3522），ΣWn=1.0316，pulsed α=0.4318",
      "reference": "0.3676/0.3522/1.0316/0.4318",
      "recomputed": "0.3676/0.3522/1.03156/0.4318",
      "status": "matched",
      "source": "pack/stages/3/public/data/chain_distribution_static_pulsed.csv"
    },
    {
      "claim": "阶段3 脉冲网格 isoC4/nC4 增幅 60.6–133.9%，最大 tc=8 s/ta=4 s，均值 +98.1%",
      "reference": "60.6–133.9%, max @8/4, mean 98.1%",
      "recomputed": "60.60–133.87%, max @tc=8,ta=4, mean 98.12%",
      "status": "matched",
      "source": "pack/stages/3/public/data/pulse_grid.csv"
    },
    {
      "claim": "阶段3 脉冲支化比 static→pulsed 2.19×→pFAD50→pFAD150 4.06×；isopentane 2.19→5.21×",
      "reference": "2.19×/4.06×；2.19→5.21×",
      "recomputed": "2.186×/4.063×；pulsed/static=1.649, pFAD150/static=5.211×",
      "status": "matched",
      "source": "pack/stages/3/public/data/pulsed_branching_ratios.csv"
    },
    {
      "claim": "阶段3 KIE 均值（3 set）：CH4 0.868、C2H4 0.494、C2H6 0.750、C3H6 0.394、C3H8 0.583、C4H8 0.309、C4H10 0.438、C5H10 0.247、C5H12 0.325、类别均值 C2 0.588/C3 0.452/C4 0.347/C5 0.270、CO 0.651、H2 2.862",
      "reference": "0.868/0.494/0.750/0.394/0.583/0.309/0.438/0.247/0.325/0.588/0.452/0.347/0.270/0.651/2.862",
      "recomputed": "0.8680/0.4945/0.7496/0.3939/0.5833/0.3087/0.4379/0.2470/0.3245/0.5878/0.4519/0.3472/0.2697/0.6508/2.8617",
      "status": "matched",
      "source": "pack/stages/3/public/data/deuteration_kie.csv"
    },
    {
      "claim": "阶段3 D2O/H2O 烃 FE 合计 22.14 vs 7.89（2.81×），各碳数倍数 1.92/2.69/3.48/4.47/5.81/4.16，H2 0.60×，CO 15.14/7.93，含氧 14.60/4.74",
      "reference": "22.14/7.89 (2.81×); 1.92/2.69/3.48/4.47/5.81/4.16; 0.60×; 15.14/7.93; 14.60/4.74",
      "recomputed": "22.144/7.888 (2.8075×); 1.923/2.687/3.479/4.474/5.812/4.156; 0.597×; 15.135/7.927; 14.600/4.745",
      "status": "matched",
      "source": "pack/stages/3/public/data/deuteration_fe.csv"
    },
    {
      "claim": "阶段3 D2O α=0.5107 vs H2O 0.3889（C1–C5；D2O C1–C4 为 0.5306）",
      "reference": "0.5107/0.3889/0.5306",
      "recomputed": "0.5107/0.3889/0.5306",
      "status": "matched",
      "source": "pack/stages/3/public/data/deuteration_chain_distribution.csv"
    },
    {
      "claim": "碘代烷表无纯 CO2R 列",
      "reference": "仅 CH3I 与 C2H5I 两列",
      "recomputed": "列头为 product,CH3I_CO2R_rate,CH3I_CO2R_sd,C2H5I_CO2R_rate,C2H5I_CO2R_sd",
      "status": "matched",
      "source": "pack/stages/2/public/data/iodide_cofeed_rates.csv"
    },
    {
      "claim": "来源许可 CC-BY-4.0 / Zenodo 15300306 / 论文 DOI",
      "reference": "CC-BY-4.0, Zenodo 15300306, 10.1038/s41929-025-01370-1",
      "recomputed": "provenance.md 一致；但 SHA256SUMS.txt 与源 xlsx 不在 pack 内，无法本地重验校验和",
      "status": "matched",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "1) 仅能核对 pack 内公开 CSV，源 xlsx、evidence/extract_public.py 与 SHA256SUMS.txt 不在 pack，无法独立验证抽取过程与数据哈希；2) 13C 同位素体占比为作者直接给出的拟合值，本审计只核对数值搬运与「≥1 甲醛碳=1-13-13-13」等算术，无法反卷积验证；3) α 复算采用 ln(Wn/n) 对 n 的 OLS 斜率取 exp，与参考定义一致，未核对原论文拟合是否加权；4) KIE 复算为 3 个 set 的简单算术平均，未考虑误差传播；5) 未从 Zenodo 在线复核许可与记录元数据，仅依据 pack/provenance.md 与 task.md 的声明。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-670c73ec124a6ecf4c4fb80624b0763b753ac025a40c26b6e41795290e28523c`
- 科研协作设计专家：`local-31a6efe923dbde7f93a741eff4e7905e55edf354f2d2e15ebeb38d360133a56d`
- 证据审计专家：`local-2fb5b42a5e9031b095735842446a50e791325e3f3280ceab5e821d4b67aa6991`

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
