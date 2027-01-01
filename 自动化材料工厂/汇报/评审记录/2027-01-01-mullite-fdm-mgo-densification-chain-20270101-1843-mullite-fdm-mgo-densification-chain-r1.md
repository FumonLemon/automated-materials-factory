# 题包评审报告：mullite-fdm-mgo-densification-chain / 20270101-1843-mullite-fdm-mgo-densification-chain-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T18:45:21+08:00 · 完成：2027-01-01T18:45:21+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | revise | 数据与参考答案经独立复算完全自洽（强度/密度/收缩/Welch/PSD 审计/压力伪影逐条复现），学科判断稳健且拒绝机制外推；主要问题是任务背景提前写出了阶段 3 的待检结论（部分答案泄漏），另有三处 minor 的条件缺失与统计/源表自洽性表述需收紧。 |
| 科研协作设计专家 | 95.0 | revise | 三阶段递进与证据驱动设计扎实、区分度高且可复算，但验收条件存在类型：B4 固定窗口与阶段 1 自由窗口冲突、F1_V 质量损失 42.9 % 与自身去重规则矛盾、D4 对“可靠性/离散”的方向性概括不成立，需修正验收与参考答案后再用。 |
| 证据审计专家 | 95.0 | pass | 独立复算确认参考答案的数值、趋势、缺失与重复行、Weibull 与 Welch 统计、PSD 审计与许可来源均与公开 CSV 一致，仅存在 F1_V 收缩有效样本表述、F1_H 质量损失 0.1 个百分点笔误及对未随包交付脚本的引用三处轻微瑕疵。 |

- **总分：90.42 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 核心问题（MgO 的强度/方向效应来自打印挤出过程还是烧结致密化）是真实可证伪的科研问题，且被拆成可操作的三层（黏度斜率/压力、致密化比/质量损失、强度/Weibull）。参考答案拒绝机制外推（无 XRD/SEM/孔隙率就不谈尖晶石/液相/闭孔），并主动指出 s≈−1.15 的 log–log 斜率不能直接当幂律指数 n（n≈−0.15 非物理，实为屈服应力主导），这是正确的学科判断。扣分点：任务背景（pack/task.md 第 11–13 行）直接把阶段 3 的观测结论「强度大幅提升、水平/垂直强度差异不再显著」写成既定事实，使阶段 3 第 1 问（检验 H/V 是否真的不显著）变成“验证已知结论”，削弱了这一子问题的可证伪性；该句与 provenance 说明（pack/provenance.md 第 57–60 行）为防泄漏而删除 README 的理由自相矛盾。 | pack/task.md#背景 第11–13行; pack/private/reference.md#1.2 幂律拟合注释 s≈-1.15 非物理; pack/private/reference.md#4 三个分层结论; pack/provenance.md#未放入公开数据的内容与理由 |
| 量纲、单位与条件 | 25 | 3 | 单位与量纲基本完整一致：wt%（并区分进料基准与烧结件基准，0.54/1 的 1.85× 差异被点名要求说明）、μm、m²/g、g/cm³、mPa·s、1/s、MPa、s、°C、mm/min；关键条件写明（90 °C 平板旋转流变、90 °C 毛细管 10 mm/min、1600 °C/5 h/空气、d=1.75 mm 丝材、四点弯曲），收缩与致密化比都给了计算式。不足：缺少几项对可比性有影响的测量条件——毛细管口模直径/长径比与壁剪切速率换算、流变仪平板直径与间隙、四点弯曲的跨距/加载速率/试样几何与 β 相关系数；这些在公开数据里不可得，参考答案的处理方式（拒绝做黏度–压力定量换算、只给趋势）是正确规避，因此扣为 3 而非更低。 | pack/stages/1/goal.md#公开数据表; pack/stages/2/goal.md#新增公开数据表; pack/stages/3/goal.md#新增公开数据表; pack/private/reference.md#1.5 候选解释（需口模/壁剪切/滑移数据）; pack/private/reference.md#6 已知局限 |
| 对照与可比性 | 25 | 3 | 对照设置清楚：同一 FDM 工艺、同一 1600 °C/5 h 空气烧结，仅 MgO 用量变化，F1 基线与 FM05/FM1 横比；绿色/烧结按 sample_no 交集配对；发现并量化了 F1_V 烧结行 6–10 与 1–5 逐字段重复（有效独立样本 n=5，均值 1.441 不变、SD 0.024→0.026），也标出 F1_H 10/9 与 FM1_H 20/17 缺行；密度自洽检验（density≈mass/volume，最大偏差 0.25%）通过；丝径收缩（24.5/29/33 %）与条长收缩（25–27 / 36–38 %）明确判为不同测量不可互替；0.5 wt% 只有流变+丝径收缩，拒绝做密度/强度插值。扣分：每组仅一次打印/一次流变扫描、无误差条；强度样品与密度样品是否同批未知；F1_V 出现整段重复说明按编号配对本身脆弱，这一风险虽被暴露但无法从数据内部排除；“H/V 方向差”是不同打印批次样品间的比较，缺批次效应说明。 | pack/stages/2/public/data/printed_bar_density.csv#F1,V,6–10 sintered 与 1–5 重复; pack/stages/2/goal.md#第1、4、5问; pack/stages/3/public/data/files; pack/private/reference.md#2.1 缺行与重复行; pack/private/reference.md#2.2 丝径与条长收缩; pack/private/reference.md#6 已知局限 |
| 数据与结论一致性 | 25 | 4 | 独立复算通过：F1_H 强度均值 24.936、F1_V 9.767、FM1_H 76.399、FM1_V 62.28 MPa；F1 绿色密度均值 1.1224 与烧结 1.4823，F1_V 烧结去重后 1.4408 且 SD≈0.026；ρs/ρg 1.321/1.167/1.977/1.833 与体积收缩（57.5/51.0/71.5/69.1 %）逐条自算一致；Welch 检验 t=9.97（df≈13.0）与 t=1.67（df≈19.2, p≈0.11）逐式复现；F1 黏度 log–log 最小二乘斜率 −1.1456、截距 10^5.5792=3.79e5 mPa·s 与题包一致，1 s⁻¹ 插值 3.39e5 也复现；伪影证据在公开 CSV 中直接可见（extrusion_pressure.csv 第 747 行 F1 与第 1197 行 FM05 峰值同为 23.29467201 且时刻 372.95 s / 157.47 s 不同；22.00236511 在同一文件重复 81 次）；PSD 按“通道下边界→累积对应上边界”的约定复算 MgO D10/D50/D90=1.033/5.485/14.885 与 UF5=1.123/5.547/13.094（交替边界核对无误），证明与 Table 2（1.03/5.49/14.9、1.11/5.45/13.04）互洽且错误约定确实会得 ~5.00 的伪差。结论分层（支持/一致但非证明/不能支撑）与两个未解决张力都写在题包里，未引入任何外部数值、未声称物相或孔隙机制。minor 保留：FM1 的 t=1.67 是在 SD 31.66 MPa（CV 41 %）下的低效能检验，“差异不显著”不能写成“已消除方向依赖”（reference 第3.1 节用了“消除了统计学显著的…差值”，表述略强）；另 powder_properties.csv 中 MgO dBET=0.04 μm 与 SSA=30 m²/g、ρ=3.6 g/cm³ 不自洽（一致值应≈0.056 μm），团聚因子 137.2 因此偏大，题包未提示这一源表内部不一致。 | pack/stages/3/public/data/flexural_strength.csv; pack/stages/2/public/data/printed_bar_density.csv; pack/stages/1/public/data/viscosity_curves.csv; pack/stages/1/public/data/extrusion_pressure.csv 第747、1197行及 22.00236511 重复81次; pack/stages/3/public/data/psd_volume.csv; pack/stages/1/public/data/powder_properties.csv; pack/private/reference.md#3.1、3.3、4、5 |

关键问题：
- [major] 任务背景把阶段 3 待检验的观测结论（“强度大幅提升、且水平/垂直两种打印方向的强度差异不再显著”）直接写成前提，而阶段 1、3 都要求用数据检验它；这与 provenance 因同一句话删掉 README 的反泄漏处理自相矛盾，等价于部分答案泄漏。（证据：pack/task.md#背景 第11–13行；pack/stages/3/goal.md#第1问“MgO 是否真的消除了方向依赖？用检验结果而不是只比均值回答”；pack/provenance.md#第57–60行（README 因“H 与 V 显著差异”结论被排除）；建议：把背景改写为可检验表述，例如“MgO 加入后烧结件的性能与打印方向敏感性发生了变化，其幅度与统计显著性待用数据判定”，删除“强度差异不再显著”这一结论性判断；或明确标注为论文已报告的说法并要求学生用 Welch 检验独立复核其统计意义与效能。）
- [minor] 四个关键测量条件缺失且公开数据无法补：毛细管口模直径/长径比与壁剪切速率定义、流变仪平板直径与间隙、四点弯曲跨距/加载速率/试样几何。缺口模参数使“黏度×1.89 而压力只升 2.3 %”的张力无法做定量判据，缺弯曲几何使四组强度仅在假定同一试验配置时才可比。（证据：pack/stages/1/goal.md#90 °C 毛细管流变仪、挤出速度 10 mm/min（无口模参数）；pack/stages/3/goal.md#四点弯曲（无跨距/加载速率）；pack/private/reference.md#1.5 与 #6；建议：在 goal.md 的数据表里补“未提供口模几何/弯曲跨距”的显式说明，并在验收中要求把“口模几何与壁剪切速率换算”列入必须列出的外部数据需求（现只在参考答案中出现）。）
- [minor] powder_properties.csv 中 MgO 的 dBET=0.04 μm 与同表 SSA=30 m²/g、密度 3.6 g/cm³ 不自洽（d_BET≈6/(ρ·SSA)=0.056 μm，偏差约 30 %），由此算出的团聚因子 137.2 与“4× 差异”结论受同一误差影响；参考答案直接采用 Table 2 数值未提示。（证据：pack/stages/1/public/data/powder_properties.csv（ssa_m2_g,30；dbet_um,0.04；agglomeration_factor,137.2；density_g_cm3,3.6）；pack/private/reference.md#1.1；建议：在阶段 1 的审计问题中加一条：核对 d_BET 与 SSA/密度的互洽性（6/(ρ·SSA)），并在参考答案中说明该源表内部不一致、团聚因子仅作量级比较。）
- [minor] “FM1 的 H/V 差异不显著（t=1.67, p=0.11）”被表述为“MgO 消除了统计学显著的打印方向强度差”。在 FM1_H SD=31.66 MPa（CV 41 %）、n=16/19 的条件下该检验效能很低，其 1.23× 的均值比在置信区间上仍不可忽略；把“未检出差异”讲成“消除方向依赖”属于外推。（证据：pack/stages/3/public/data/flexural_strength.csv（FM1H n=16, SD 31.66；FM1V n=19, SD 12.96）；pack/private/reference.md#3.1 与 #0；建议：改为“未能检出显著方向差异（p=0.11），但 H/V 均值比 1.23 仍在 FM1_H 的离散范围内，受检验效能限制不能判为等价”，并附 H/V 比的近似置信区间或给出最小可检出效应量。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段分别处理不同证据层：阶段 1 检查打印和挤出流变与压力，阶段 2 检查丝径收缩、绿色与烧结密度及各向异性，阶段 3 检查强度、Weibull 可靠性、密度残差与 PSD 审计。每一阶段都新增一类测量并使用新方法（拟合与窗口、配对与 Welch 检验、Weibull 与粒度复算），没有把同一问题换参数重复三遍。阶段 3 的 PSD 审计与阶段 1 的黏度解释相呼应，属于串联线索，虽略显外挂，但可接受。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新证据确实能改变下一轮判断：阶段 2 的绿色密度显示 H<V 在打印态已经显著，迫使研究者修正“MgO 消除方向效应”归因于烧结的解读，并发现 F1_V 烧结行重复、F1_H 与 FM1_H 缺行；阶段 3 的强度与 Weibull 数据反驳“强度提升⇒可靠性提升”的直觉（F1H m=14.04 vs FM1H m=2.60），PSD 又为阶段 1 的黏度升高提供新的解释路径，同时阶段 2 缺失的 FM05 密度与强度限制了单调性外推。 | pack/stages/2/goal.md; pack/private/reference.md; pack/stages/3/goal.md; pack/acceptance.md |
| 可交互完成性 | 20 | 4 | 全部交付所需数据都在 stages/*/public/data 的 CSV 中，列名、单位、n 与测量条件在 goal.md 中写明；所需方法（log–log OLS、插值、滑动窗口均值、Welch t/df、二参数 Weibull 中位秩 OLS、PSD 累积插值与重复行检测）用普通 Python 即可完成，不依赖外部数据或文献；每阶段一份报告，轮次可控。唯一的障碍来自验收条件固定了窗口值，而不在数据或方法不可行。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 3 | 验收条件总体很可检查：数值、n、单位、容差、拟合定义（中位秩、平台窗口、PSD 上边界约定）和具体数值都列到条目级，能对应报告、表格与脚本复算。但有四处减分：(1) B4 固定“记录末尾 10 s”±0.05 MPa，与阶段 1 目标中的“时间窗口自选并说明”冲突，按参考表，FM05 取 t≥380 s 的均值为 22.588，已超出对 22.697 的 ±0.05 MPa 容差；(2) 参考表 F1_V 质量损失 42.9 % 与 C2 自己要求的去重与配对规则矛盾（去重后应约为 43.9 %）；(3) D4 要求写“FM1H 离散最大”且“MgO 未提高可靠性”，但 F1V 的 CV 44.4 % 高于 FM1H 的 41.4 %、m 2.57 低于 2.60，且 FM1V 的 m 从 2.57 升到 5.57，断言需按方向限定；(4) B2/B3 都称“η(1 s⁻¹)”却给出相差约 12 % 的两套值。 | pack/acceptance.md; pack/stages/1/goal.md; pack/private/reference.md; pack/stages/2/public/data/printed_bar_density.csv |
| 题目区分度 | 15 | 4 | 题目不是把参数换一遍的重复题：核心是机制归因的仲裁判断（打印 vs 烧结），并要求遵守负面结论纪律；公开数据还保留四处真实数据质量问题（压力量化与重复峰值、F1_V 重复行、两组缺行、PSD 通道边界约定），这些数据质量问题本身构成审计内容，明显区别于常规“拟合一条曲线给结论”的材料题。因看不到同批其他题包，此判断只基于本包结构。 | pack/task.md; pack/acceptance.md; pack/provenance.md |

关键问题：
- [major] B4 将平台压力固定在“记录末尾 10 s 均值 ±0.05 MPa”，与阶段 1 目标明确允许自选并说明窗口的做法冲突；按参考表自身数据，FM05 在 t≥380 s 时为 22.588，与 22.697 相差 0.109 MPa，已超过 0.05 的容差，导致依据目标合理选窗口并证明排序稳健的报告会被判错。（证据：pack/acceptance.md B4；pack/stages/1/goal.md 第 4 条；pack/private/reference.md 1.4（t≥380 s 均值 22.588 vs 末尾 10 s 22.697）；建议：要么在阶段 1 goal 中直接规定平台窗口为“记录末尾 10 s”，要么把 B4 改为：接受任何已说明的窗口，只要报告出平台均值、给出窗口定义、说明窗口变化下排序稳健，并给出“黏度约 1.89× vs 压力仅数 %”的定量张力。）
- [major] 参考表与验收把 F1_V 质量损失定为 42.9 %，但这是把 10 个绿色样品与 10 行烧结记录（6–10 与 1–5 逐字段重复）按编号机械配对得到的错误值，与 C2 自己强调的“有效独立样本仅 5”及参考文“F1_V 收缩统计只基于 5 个不同样品”矛盾；按去重后的 5 对计算，真实值约为 43.9 %。（证据：pack/private/reference.md 2.1、2.2（F1_V 43.6/42.9 与去重说明）；pack/acceptance.md C2、C5；pack/stages/2/public/data/printed_bar_density.csv 行 21–40；建议：在 C5 与参考表中把 F1_V 质量损失改为去重后的约 43.9 %，并在验收中写明“重复烧结行只保留 5 个唯一样本，配对与均值均按唯一编号交集计算”，同时保留“四组都在 43.5–43.9 % 区间、与 MgO 无关”的结论。）
- [major] D4 要求的表述“MgO 提高强度但未提高可靠性/均匀性”存在过度概括，且“FM1H 离散最大”在相对指标上不成立：FM1V 的 Weibull m 由 2.57 升到 5.57，CV 由 44.4 % 降到 20.8 %；F1V 的 CV 44.4 % 高于 FM1H 的 41.4 %、m 2.57 也更低。按当前条件，一份如实写“H 方向可靠性下降、V 方向上升，整体平均 m 8.31→4.09”的严谨报告可能被判为不合格。（证据：pack/acceptance.md D4、D8；pack/private/reference.md 3.1 表（F1V m=2.57, CV 44.36；FM1V m=5.57, CV 20.81）；建议：把 D4 改为按方向陈述：H 组 m 14.04→2.60、CV 8.4→41.4 %（可靠性下降）；V 组 m 2.57→5.57、CV 44.4→20.8 %（更均匀）；整体平均 m 8.31→4.09，因此“强度↑⇒可靠性↑”不成立。并注明 FM1H 是绝对 SD（31.66 MPa）与极差最大，而不是相对离散最大。）
- [minor] B2 与 B3 都使用“η(1 s⁻¹)”这一名称，但 B2 指幂律回归截距 K（3.79e5 / 5.74e5 / 8.94e5），B3 指原始点对数插值（3.39e5 / 5.86e5 / 1.01e6），两套值相差约 12 %；阶段 1 目标只写了“K = η(1 s⁻¹)”，未说明前者来自回归截距，因此报告可能取错其中一套，导致 B2 或 B3 失败。（证据：pack/acceptance.md B2、B3；pack/stages/1/goal.md 第 2–3 条；pack/private/reference.md 1.2、1.3；建议：在验收条件与 goal 中把两者显式区分：B2 写“幂律拟合截距 K=10^b（回归定义下的 η(1 s⁻¹)）”，B3 写“原始数据 log–log 线性插值 η(1 s⁻¹)”，并注明二者不同来源是预期现象。）
- [minor] 验收条件开篇声称“全部条件由审阅者只用 stages/*/public/*.csv 直接复算”，但 E1/E2 依赖 ../../bin/factory validate-task 与 evidence/ 路径，这些不在题包内，无法按该声明核验。（证据：pack/acceptance.md 判定方式、E1、E2；pack/provenance.md 复算与校验一节；建议：将 E1/E2 标为生成端结构校验，或改为在包内可执行的检查（例如枚举 stages/*/public 文件名/内容中不含 private/reference/acceptance/LEAKMARK 字串）。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用仅读取 pack/stages/*/public/data 的独立脚本复算：幂律 s/K/R²/点数、0.01–10 s⁻¹ 插值黏度、挤出平台/峰值/t90/唯一值数、四组绿色与烧结密度及 n、ρs/ρg、体积与三向线收缩、质量损失、绿色与烧结方向 Welch t/df、四组强度均值/SD/CV/范围/Welch t、Weibull m/σ0/R²、σ/ρ、PSD D10/D50/D90/模态/百分比，全部与参考值一致到参考给出的有效位数（例：F1 s=−1.1458, K=3.794e5; FM1 平台 22.648, t90=14.36; FM1H 76.40±31.66, m=2.60, σ0=86.36; MgO D50=5.485, UF5 D90=13.094）。唯一偏差：F1_H 质量损失参考 43.7%，复算 43.81%（0.11 个百分点，属舍入/笔误，不影响 42.9–43.8 区间结论）。PSD 反约定伪值 4.997/13.559/11.928 与参考 5.000/13.574/11.932 差异仅来自插值实现的第三位小数。 | audit/verify_reference.py; audit/verify_output.txt; audit/probe.py; audit/probe2.py; audit/probe3.py; pack/stages/1/public/data/viscosity_curves.csv; pack/stages/1/public/data/extrusion_pressure.csv; pack/stages/2/public/data/printed_bar_density.csv; pack/stages/3/public/data/flexural_strength.csv; pack/stages/3/public/data/psd_volume.csv |
| 引用可追溯 | 25 | 4 | 每个关键数值均可定位到具体公开文件、列、组别、样品编号或时间窗口：平台压力定义（记录末尾 10 s）、t≥380/420 s 窗口及 n、Weibull 中位秩式、PSD 通道下边界约定（第 i 通道对应上边界 size_{i+1}）、F1_V 烧结行 6–10 与 1–5 逐字段重复（复算确认 sample_no 1↔6 … 5↔10 全字段相同）、缺行 F1_H 10/9 与 FM1_H 20/17（复算确认）、24.5/29/33% 丝径收缩对应 Fig06。唯一不可从 pack 直接核验的是对生成侧脚本 evidence/verify_public.py、analyze.py、verify_extra.py 的引用，但所有实质数字均已独立复算，无编造。 | audit/verify_reference.py; audit/probe.py; pack/stages/2/public/data/printed_bar_density.csv; pack/stages/1/public/data/feedstock_formulation.csv; pack/stages/1/public/data/powder_properties.csv |
| 数据完整性 | 20 | 3 | 行数与 provenance 一致（viscosity 70、extrusion 2640、printed_bar 114、flexural 55、psd 234=117×2、filament 3、formulation 3、powder 7），PSD 每粉末合计 100.0000%；重复行、缺行、配对交集、自洽性（density=mass/volume 最大偏差 0.247%，volume 与三向尺寸最大 0.174%）、单位、量化伪影（唯一值 94/83/85，F1 与 FM05 峰值同为 23.2947 MPa 但时刻不同 372.95 vs 157.47 s）均被正确识别。扣 1 分：参考称 F1_V 收缩统计“同样只基于 5 个不同样品”，但其表列 F1_V 体积/线收缩均值±SD（50.99±2.89、25.30±0.45 等）实为 10 对配对计算（绿色样品 6–10 与 1–5 并不相同，仅烧结端重复）；若只取 5 对则体积收缩为 52.51±1.33。表述与自身表格数字不一致。另有 F1_H 质量损失 43.7 vs 43.81 的小笔误。 | audit/verify_reference.py; audit/probe2.py; audit/probe.py; pack/stages/2/public/data/printed_bar_density.csv |
| 来源与许可 | 15 | 4 | provenance.md 明确论文 DOI 10.1016/j.jeurceramsoc.2021.06.012、Zenodo record 5903077 与 concept DOI 5903076、作者列表、发布日期 2021-06-11、许可 CC-BY-4.0（open）、资助 SNSF 200021_184691、论文-数据集绑定关系、原文件清单与字节数、SHA256SUMS 校验说明及派生变换（无改数值、latin-1→UTF-8、丢冗余 log10 列）。公开 CSV 自身未嵌许可头，但 provenance.md 伴随题包随附，CC-BY-4.0 归属信息完整。 | pack/provenance.md |
| 不确定性与局限 | 10 | 4 | 参考答案严格三层表述（数据支持/一致但非证明/数据不能支撑），显式列出两个未解决张力（10 s⁻¹ 黏度 ×1.89 vs 平台压力 +2.3%；强度↑但 Weibull m 14.04→2.60 下降），给出黏度-压力不一致的 3 个候选解释及各自所需补充数据（Bagley/Mooney、口模几何、仪器量程），声明无 XRD/SEM/EDS/孔隙率故不能声称尖晶石/液相/晶粒/闭孔，限制 4 组不能做密度-强度回归、FM05 无密度/强度故不能做含量单调性外推、Weibull m 置信区间宽且 Welch 未做多重校正、单次打印/扫描与样本量小。复算确认单点剔除使 FM1H m 从 2.599 升至 2.961（+13.9%，参考 +14%）。 | audit/verify_reference.py; audit/probe2.py; pack/private/reference.md |

关键问题：
- [minor] 参考答案 §2.2 称 F1_V 的“收缩统计同样只基于 5 个不同样品”，但其表中 F1_V 收缩数值实为 10 对配对计算（绿色样品 6–10 与 1–5 不同，仅烧结端行 6–10 与 1–5 重复），只取 5 对时体积收缩为 52.51±1.33 而非 50.99±2.89。（证据：pack/stages/2/public/data/printed_bar_density.csv 绿色行 1–10 质量/尺寸互不相同，烧结行 6–10 与 1–5 逐字段相同；audit/probe2.py 输出 10 对 vol=50.99±2.89 与 5 对 vol=52.51±1.33。；建议：改为“F1_V 烧结端仅 5 个不同行（重复行复制到 6–10），因此 10 对配对收缩中的烧结端有效独立值仅 5 个；报告数值按全部 10 对计算，若只保留前 5 对则体积收缩为 52.51±1.33”。）
- [minor] F1_H 质量损失参考值 43.7%、四组区间写 42.9–43.7%，复算为 43.81%（区间上界 43.8%）。（证据：audit/probe.py 逐样品 9 对均值 43.806%，总质量比 43.806%；audit/verify_output.txt。；建议：改为 43.8% 与 42.9–43.8% 区间（仍在验收 ±1 个百分点容差内）。）
- [minor] 参考答案引用了 evidence/verify_public.py、evidence/analyze.py、evidence/verify_extra.py 等生成侧脚本，这些文件不在题包内，审阅者无法从 pack 复核其断言（例如“log10 列与原始值差 ≤2e-3”“原始 SHA256SUMS 10/10 通过”）。（证据：pack/private/reference.md 第 4–5、94、31 行；pack 内无 evidence/ 目录。；建议：将关键校验步骤/输出内嵌到题包 provenance 或私有附录，或改为引用 pack 内可得的 CSV 列（log10 列已按要求丢弃，故该差距声明应明确标为不可复核）。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "幂律斜率 s = −1.1458 / −1.2078 / −1.1486，点数 20/20/30，R² 0.9972/0.9995/0.9986",
      "reference": "F1 −1.1458, FM05 −1.2078, FM1 −1.1486; R² 0.9972/0.9995/0.9986",
      "recomputed": "−1.1458 / −1.2078 / −1.1486; R² 0.9972 / 0.9995 / 0.9986; n=20/20/30",
      "status": "matched",
      "source": "pack/stages/1/public/data/viscosity_curves.csv"
    },
    {
      "claim": "K = η(1 s⁻¹) = 3.79e5 / 5.74e5 / 8.94e5 mPa·s，FM05/F1 1.51、FM1/F1 2.36",
      "reference": "3.79e5 / 5.74e5 / 8.94e5; 1.51 / 2.36",
      "recomputed": "3.794e5 / 5.742e5 / 8.944e5; 1.513 / 2.357",
      "status": "matched",
      "source": "pack/stages/1/public/data/viscosity_curves.csv"
    },
    {
      "claim": "匹配黏度 10 s⁻¹ 2.96e4/3.90e4/5.59e4；1 s⁻¹ 3.39e5/5.86e5/1.01e6；0.01 s⁻¹ 1.63e8 vs 1.59e8 排序反转",
      "reference": "29600/38980/55890; 339000/585800/1011000; 1.63e8 vs 1.59e8",
      "recomputed": "29600/38980/55890; 339000/585800/1011000; 1.63e8 vs 1.59e8 (差 2.4%)",
      "status": "matched",
      "source": "pack/stages/1/public/data/viscosity_curves.csv"
    },
    {
      "claim": "挤出平台（末 10 s）：22.138 / 22.697 / 22.648 MPa；n=882/878/880；t≥380 均值 22.178/22.588/22.572 (n=123/120/125)",
      "reference": "22.138 / 22.697 / 22.648; n=882/878/880; 22.178(123)/22.588(120)/22.572(125)",
      "recomputed": "22.1382 / 22.6966 / 22.6477; n=882/878/880; 22.1777(123)/22.5880(120)/22.5718(125)",
      "status": "matched",
      "source": "pack/stages/1/public/data/extrusion_pressure.csv"
    },
    {
      "claim": "峰值 F1 与 FM05 同为 23.2947 MPa（t=372.95 / 157.47），FM1 22.8970 (t≈358)；唯一压力值 94/83/85",
      "reference": "23.2947 at 372.95 / 157.47; 22.8970 at ≈358; 94/83/85",
      "recomputed": "23.2947 at 372.95 / 157.47; 22.8970 at 357.98; 94/83/85",
      "status": "matched",
      "source": "pack/stages/1/public/data/extrusion_pressure.csv"
    },
    {
      "claim": "t90 = 13.45 / 14.41 / 14.36 s，窗口敏感性 ≈0.4 s",
      "reference": "13.45 / 14.41 / 14.36",
      "recomputed": "13.45 / 14.41 / 14.36（5 s 窗时 FM05 13.95）",
      "status": "matched",
      "source": "pack/stages/1/public/data/extrusion_pressure.csv"
    },
    {
      "claim": "绿色/烧结密度与 n：F1_H 1.122(n=10)/1.482(n=9)，F1_V 1.235(10)/1.441(10)，FM1_H 1.151(20)/2.275(17)，FM1_V 1.204(19)/2.207(19)",
      "reference": "1.122±0.012 / 1.482±0.024 / 1.235±0.031 / 1.441±0.024 / 1.151±0.022 / 2.275±0.068 / 1.204±0.026 / 2.207±0.078",
      "recomputed": "1.1224±0.0121 / 1.4823±0.0235 / 1.2350±0.0306 / 1.4408±0.0244 / 1.1505±0.0217 / 2.2748±0.0675 / 1.2038±0.0256 / 2.2074±0.0778; n=10/9/10/10/20/17/19/19",
      "status": "matched",
      "source": "pack/stages/2/public/data/printed_bar_density.csv"
    },
    {
      "claim": "F1_V 烧结行 6–10 与 1–5 逐字段重复；去重 n=5 均值 1.441、SD 0.026",
      "reference": "重复 5 行；去重 mean 1.441, SD 0.026",
      "recomputed": "1↔6,2↔7,3↔8,4↔9,5↔10 全字段相同；去重 n=5 mean 1.4408, SD 0.0259",
      "status": "matched",
      "source": "pack/stages/2/public/data/printed_bar_density.csv"
    },
    {
      "claim": "ρs/ρg = 1.321 / 1.167 / 1.977 / 1.833",
      "reference": "1.321 / 1.167 / 1.977 / 1.833",
      "recomputed": "1.3207 / 1.1666 / 1.9772 / 1.8337",
      "status": "matched",
      "source": "pack/stages/2/public/data/printed_bar_density.csv"
    },
    {
      "claim": "质量损失四组 43.7 / 42.9 / 43.6 / 43.5 %，区间 42.9–43.7",
      "reference": "43.7 / 42.9 / 43.6 / 43.5",
      "recomputed": "43.81 / 42.88 / 43.56 / 43.45（区间 42.9–43.8）",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/printed_bar_density.csv"
    },
    {
      "claim": "体积收缩 57.49 / 50.99 / 71.47 / 69.12 %；线收缩长度 26.95 / 25.30 / 37.89 / 35.91 %",
      "reference": "57.49±0.77 / 50.99±2.89 / 71.47±1.02 / 69.12±1.33; L 26.95/25.30/37.89/35.91",
      "recomputed": "57.49±0.77 / 50.99±2.89 / 71.47±1.02 / 69.12±1.33; L 26.95±0.31 / 25.30±0.45 / 37.89±0.37 / 35.91±0.21（F1_V 为 10 对值，非 5 对）",
      "status": "matched",
      "source": "pack/stages/2/public/data/printed_bar_density.csv"
    },
    {
      "claim": "F1_V 收缩统计只基于 5 个不同样品",
      "reference": "仅 5 个不同样品",
      "recomputed": "10 对配对（绿色 1–10 均不同）；仅前 5 对 vol=52.51±1.33, L=25.44±0.13",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/printed_bar_density.csv"
    },
    {
      "claim": "绿色密度 H<V 的 Welch t：F1 −10.83 (df 11.8)，FM1 −7.00 (df 35.4)；烧结 F1 3.77 (df 16.9)，FM1 2.78 (df 34.0)",
      "reference": "−10.83/11.8, −7.00/35.4, 3.77/16.9, 2.78/34.0",
      "recomputed": "−10.832/11.75 (p=1.8e-7), −7.004/35.37 (p=3.6e-8), 3.770/16.91 (p=0.0015), 2.784/33.97 (p=0.0087)",
      "status": "matched",
      "source": "pack/stages/2/public/data/printed_bar_density.csv"
    },
    {
      "claim": "密度自洽最大相对偏差 0.25%，体积-尺寸 ≤0.5%",
      "reference": "0.25% / ≤0.5%",
      "recomputed": "0.247% / 0.174%",
      "status": "matched",
      "source": "pack/stages/2/public/data/printed_bar_density.csv"
    },
    {
      "claim": "强度均值/SD/CV：24.94±2.10(8.41%) / 9.77±4.33(44.36%) / 76.40±31.66(41.44%) / 62.28±12.96(20.81%)；n=10/10/16/19",
      "reference": "24.94/2.10/8.41; 9.77/4.33/44.36; 76.40/31.66/41.44; 62.28/12.96/20.81",
      "recomputed": "24.94/2.10/8.41; 9.77/4.33/44.36; 76.40/31.66/41.44; 62.28/12.96/20.81; n=10/10/16/19",
      "status": "matched",
      "source": "pack/stages/3/public/data/flexural_strength.csv"
    },
    {
      "claim": "Weibull m=14.04/2.57/2.60/5.57，σ0=25.9/11.1/86.4/67.4，R²=0.925/0.818/0.965/0.979",
      "reference": "14.04/25.9/0.925; 2.57/11.1/0.818; 2.60/86.4/0.965; 5.57/67.4/0.979",
      "recomputed": "14.04/25.85/0.9254; 2.57/11.11/0.8179; 2.60/86.36/0.9651; 5.57/67.39/0.9789",
      "status": "matched",
      "source": "pack/stages/3/public/data/flexural_strength.csv"
    },
    {
      "claim": "H/V 比 F1 2.55 (Welch t=9.97, df=13.0, p≈2e-7)，FM1 1.23 (t=1.67, df=19.2, p=0.111)；增益 3.06× / 6.38×",
      "reference": "2.55; 9.97/13.0; 1.23; 1.67/19.2/0.111; 3.06×; 6.38×",
      "recomputed": "2.553; 9.965/13.00/p=1.9e-7; 1.227; 1.670/19.21/p=0.111; 3.063; 6.375",
      "status": "matched",
      "source": "pack/stages/3/public/data/flexural_strength.csv"
    },
    {
      "claim": "FM1H 剔除 27.98 MPa 后 m 由 2.60 升至 2.96 (+14%)",
      "reference": "2.60 → 2.96 (+14%)",
      "recomputed": "2.599 → 2.961 (+13.9%)",
      "status": "matched",
      "source": "pack/stages/3/public/data/flexural_strength.csv"
    },
    {
      "claim": "PSD 复算 D10/D50/D90：MgO 1.033/5.485/14.885，UF5 1.123/5.547/13.094；模态 7.422/9.819；<1 μm 10.16%/8.97%；>50 μm 0.69%/0%",
      "reference": "MgO 1.033/5.485/14.885; UF5 1.123/5.547/13.094; mode 7.422/9.819; <1 μm 10.16%/8.97%; >50 μm 0.69%/0%",
      "recomputed": "MgO 1.033/5.485/14.885; UF5 1.123/5.547/13.094; mode 7.422/9.819; <1 μm 10.16%/8.96%; >50 μm 0.69%/0%; 每粉末 117 通道合计 100.0000%",
      "status": "matched",
      "source": "pack/stages/3/public/data/psd_volume.csv"
    },
    {
      "claim": "下边界错位约定伪值：MgO 0.941/5.000/13.574，UF5 1.024/5.056/11.932",
      "reference": "0.941/5.000/13.574; 1.024/5.056/11.932",
      "recomputed": "0.941/4.997/13.559; 1.023/5.053/11.928（插值实现差异，<0.02%）",
      "status": "matched",
      "source": "pack/stages/3/public/data/psd_volume.csv"
    },
    {
      "claim": "PSD 与 Table 2 差 ≤1.8%",
      "reference": "+0.3/−0.1/−0.1% (MgO); +1.2/+1.8/+0.4% (UF5)",
      "recomputed": "+0.29/−0.09/−0.10%; +1.17/+1.78/+0.41%",
      "status": "matched",
      "source": "pack/stages/1/public/data/powder_properties.csv"
    },
    {
      "claim": "配方 MgO 进料/烧结件 0/0、0.27/0.5、0.54/1 wt%，差约 1.85×",
      "reference": "0/0, 0.27/0.5, 0.54/1; 1.85×",
      "recomputed": "0/0, 0.27/0.5, 0.54/1; 1/0.54=1.852",
      "status": "matched",
      "source": "pack/stages/1/public/data/feedstock_formulation.csv"
    },
    {
      "claim": "粉末对照 SSA 146.1 vs 30 (4.87×)，团聚因子 545 vs 137.2 (3.97×)，dBET 0.01 vs 0.04，D50 5.45 vs 5.49，密度 3.95 vs 3.6",
      "reference": "146.1/30; 545/137.2; 0.01/0.04; 5.45/5.49; 3.95/3.6",
      "recomputed": "146.1/30=4.87; 545/137.2=3.97; 0.01/0.04; 5.45/5.49; 3.95/3.6",
      "status": "matched",
      "source": "pack/stages/1/public/data/powder_properties.csv"
    },
    {
      "claim": "丝径收缩 24.5±0.5 / 29±1 / 33±1 %，对应 1.75 mm → 1.321/1.243/1.172 mm",
      "reference": "24.5/29/33%; 1.321/1.243/1.172 mm",
      "recomputed": "24.5/29/33%; 1.75×0.755=1.321, ×0.71=1.243, ×0.67=1.173",
      "status": "matched",
      "source": "pack/stages/2/public/data/filament_shrinkage.csv"
    },
    {
      "claim": "数据行数 70/2640/114/55/234/3/3/7 与 provenance 一致",
      "reference": "provenance 行数",
      "recomputed": "viscosity 70、extrusion 2640、printed_bar 114、flexural 55、psd 234、filament 3、formulation 3、powder 7",
      "status": "matched",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe.py",
    "audit/probe2.py",
    "audit/probe3.py"
  ],
  "limitations": "仅读取 pack/stages/*/public/data，未接触原始 source_data 或生成侧 evidence/ 脚本；因此文献里的原始 log10 列一致性（≤2e-3）、原始 SHA256SUMS 10/10 校验、以及原始 Fig01/Fig03 拆块是否忠实无法独立验证，只能验证公开派生 CSV 内部一致性与数值可复算性。Welch p 值由自写数值积分得到（非 scipy），精度足以判定显著性量级。Weibull 仅按参考给出的中位秩二参数最小二乘复算，未评估其他估计方法（如 MLE）的差异。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-46c405eabd7728bf50f680d63de204918ac53875ac7c989fd48f1077792102b6`
- 科研协作设计专家：`local-945c21158763b595b4ed224e83f2ed8bea4bcc940bc27c24505a1a079e2f3bba`
- 证据审计专家：`local-d1047366a7f8f79ec6103dece5de0e5054384dc5eda3147f4f2989816d10eb53`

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
