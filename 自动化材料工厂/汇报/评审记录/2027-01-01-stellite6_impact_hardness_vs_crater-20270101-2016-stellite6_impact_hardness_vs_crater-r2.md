# 题包评审报告：stellite6_impact_hardness_vs_crater / 20270101-2016-stellite6_impact_hardness_vs_crater-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:17:54+08:00 · 完成：2027-01-01T20:17:54+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 75.0 | pass | 题包的科学问题真实可证伪、单位与条件标注规范、对照与数据审计扎实，全部关键数值经独立复算与 CSV 一致，仅存在若干表述性问题（核心结论一句方向写反、1/H 指数缺敏感性说明、RC 列无定义、试样批次与钢对照限定不足），无 blocker。 |
| 科研协作设计专家 | 96.25 | pass | 三阶段递进与数据一致性扎实、验收可逐项复算，仅有 task.md 提前泄露阶段3厚度数字、CI 计算口径未写死及若干舍入表述不一致等次要问题，建议通过并做小修。 |
| 证据审计专家 | 100.0 | pass | 我用独立脚本从公开 CSV 重算了参考答案的全部关键数值、比值、拟合与引用行，结果均一致（唯一偏差属于舍入级），数据完整性与来源许可已明确，不确定性陈述诚实。 |

- **总分：90.42 / 100**（三角色等权平均，最低角色 75.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 研究问题真实且可证伪：题包在阶段 1 预注册了定量预测（若 V∝1/H，同载荷下 V(overlap)/V(bead)=1.0315），阶段 2、3 用 30 个载荷×次数点、8 个重复样和批间差检验它，并明确给出三条假设（唯一控制量为初始 HV、忽略加工硬化、摩擦层和韧性）。结论限定为“3% 硬度差在当前精度下不可分辨”，既没有把它当作否证，也没有当作证明，符合学科规范；机制解释（加工硬化、摩擦层）被标为推测。扣分点：1/H 指数没有从接触力学依据说明，也未讨论 exponent 的敏感性（球压入塑性接触通常 V∝H^-3/2，预测比值约 1.048），虽然两种取值都低于噪声、不改变结论，但应说明；同时，该设计从一开始就无法分辨 3% 级别的效应，使“假设检验”实际只能得到“检验力不足”的结果，题包虽已说明，但应更早明确“当前数据集不能判别该假设”。 | pack/stages/1/goal.md#3（预注册预测与假设要求）; pack/private/reference.md##核心结论; pack/task.md#要求（区分“数据支持”与“数据不能支持”） |
| 量纲、单位与条件 | 25 | 3 | 量纲与单位一致且可复核：HV1、载荷 N、体积 mm³、坑深、半径和 EDS 距离用 µm、EDS 成分用 wt%（合计约 99 wt%）、层厚 mm；抛物面自检 V/((π/2)R²h) 全点落在 0.9995–1.0131，确认 radius_um 为半径而非直径（若为直径会差 4×），我逐点复核：overlap 200k、steel 250k、bead 250k 分别为 1.002、1.013、1.000，与声称一致。冲击速度、落高、冲头几何与材料、表面制备、温度均未记录，题包全部在 task.md、goal.md、reference 的局限中显式声明，并限定“仅同装置下表观差异”，处理得当。扣分点：阶段 2 公开表里的 RC、RC_err 列在 data_contract 中有列无定义、无单位（虽未被使用）；HV1 压入深度（约 4 µm）与坑深 10–28 µm 不在同一深度尺度，但未讨论；阶段 3 contract 称 distance_um 与 depth_from_surface_mm“沿斜线测量”，而实际数据斜率恰为 1.000、只是分别偏移 41 µm 与 73 µm，该说法与数据不符。 | pack/stages/2/public/data/data_contract.md#文件表（RC/RC_err 无定义）; pack/stages/3/public/data/data_contract.md#说明（depth/distance 关系）; pack/stages/3/public/data/eds_profile.csv（distance 945→depth 0.986, 1647→1.720）; pack/task.md#背景（缺冲击条件） |
| 对照与可比性 | 25 | 3 | 对照设计清楚：bead 与 overlap 在 A、B 两个位置成对测量，按位置配对计算，含 SE 与 t，并指出 11/13 方向一致；坑体积比较时，我复核了 overlap/bead 比值，600 N/5000 次为 0.917、250k 次为 1.364，400 N 最低为 0.814，200 N 为 9/10 >1，整体 23/30 >1，与声称一致；重复性与批间差处理到位：n=8 的 Fig.6(a) 均值 2.0687e-3、CV 5.55%（我复核 SD=1.15e-4，相符），且该均值与 Fig.12 同点（2.658e-3、2.523e-3）相差约 20%，并已明确说明；Fig.9 与 Fig.12 的 600 N bead 块审计（5000 次 19.44%、500 次 6.88% 等）逐点核对无误，其余 5 块一致；层厚与坑深可比的论证成立（28.35/986 = 2.9%，压痕半径 340 µm、坑深 28 µm，不足以穿透 0.99 mm 层）。扣分点：未说明 Fig.8 的硬度试样与 Fig.12 的冲击试样是否为同一样品或同一批，而这直接决定 3% 的硬度排序能否用于预测另一试样的坑体积；steel 对照的牌号自相矛盾（X12Cr13、S355），且无硬度、热处理、表面状态记录，因此“硬面层相对钢降低坑体积”应明确限定为该 steel 试样，不能表述为材料本征差异；同时硬面层与钢的冲头、速度条件相同，这一点只能假设而非证据。 | pack/stages/2/public/data/crater_volume_replicates.csv（n=8，CV 5.55%）; pack/stages/2/public/data/crater_volume_fig9.csv vs crater_volume_vs_impacts.csv（600 N bead 块不一致）; pack/stages/3/public/data/crater_geometry_600N.csv（250k 次 overlap 28.35 µm / 339.5 µm）; pack/stages/3/public/data/eds_profile.csv（overlap 0.986 mm、bead 1.720 mm） |
| 数据与结论一致性 | 25 | 3 | 数值与结论高度可复算：我独立复算核对——剖面 n=35、均值 369.17、SD 15.34、斜率 −1.112 HV/mm、r²=0.138（全区间变化 −18.9 HV）；A 配对差 10.15（t=3.91）、B 为 12.23（t=4.09）、池化 366.77/355.58、差 3.05%、比 1.0315；30 点比值 mean 1.0831、mean/dev/ 11.5%、23/30>1；600 bead 幂律 b=0.1131、R²=0.961，1–5000 子集 0.1289；600 N 指数分解 2b_R+b_h=0.0986、0.1132、0.1609 与 b_V 差 ≤0.001，两处占比 65%、59% 成立；h/R（overlap 0.0533→0.0835、bead 0.0492→0.0739、steel 0.0622→0.1060）以及非单调回落点（overlap 1000→5000 0.0727→0.0706）与数据一致；IVR 斜率 0.259（R²=0.956）、0.229（0.939）、0.177（R²=0.442）的端、弦一致性检查合理；外推克制（明确标幂律为经验拟合、无寿命列、无相或裂纹数据、IVR 定义未给）。扣分点：核心结论段出现方向写反的句子“钢基体相对硬面层明确降低坑体积（steel/硬面层 1.23–5.47）”，与其自身数据及后文“硬面层相对钢基体显著降低坑体积”矛盾，属于结论文本错误；此外“23/30 方向与预测一致（预期 20–21/30）”中，均值漂移与重复性的口径还可再写清（单个坑体积 CV 与曲线均值噪声不同）。 | pack/private/reference.md##核心结论（“钢基体相对硬面层明确降低坑体积”与 1.23–5.47 自相矛盾）; pack/stages/1/public/data/hardness_layer_profile.csv（复算 slope −1.112、r²=0.138）; pack/stages/1/public/data/hardness_bead_overlap.csv（复算 366.77/355.58）; pack/stages/3/public/data/steel_shape_ivr.csv、crater_geometry_600N.csv（h/R 与 IVR 复算） |

关键问题：
- [minor] 参考答案核心结论句子方向写反：写“钢基体相对硬面层明确降低坑体积”，同句却给出 steel/硬面层 = 1.23–5.47（钢体积更大），后文综合段又写“硬面层相对钢基体显著降低坑体积”，自相矛盾。（证据：pack/private/reference.md##核心结论 vs 同文件##阶段 3 第 6 条；建议：改为“硬面层相对该钢试样明确降低坑体积（steel/硬面层体积比 1.23–5.47）”，并明确限定为被测 steel 试样而非任意钢基体。）
- [minor] 预注册假设 V∝1/H 的指数未给出物理依据或敏感性分析；球压入弹性-塑性接触通常给 V∝H^-3/2，对应预测比值为 1.048 而非 1.0315。两者都低于噪声，但“唯一数值”显得过强。（证据：pack/stages/1/goal.md#3；pack/acceptance.md#阶段 1（V(overlap)/V(bead)=1.0315）；建议：补充一句：在 1/H 到 H^-3/2 的指数区间内预测比值落在 1.032–1.048，均小于重复性 CV 5.55%，因此“不可分辨”的结论不依赖指数取值。）
- [minor] 未说明 Fig.8 硬度试样与 Fig.12 冲击试样是否为同一样品或同一批，也未说明 hardness→crater 跨表使用时的批间一致性；数据契约只写“每条件 1 个样品”。（证据：pack/stages/1/public/data/hardness_bead_overlap.csv；pack/stages/2/public/data/data_contract.md#说明；建议：在阶段 1 或阶段 2 的局限中加一句：硬度与坑体积分别来自独立的试样测点批次（若数据集未说明则如实标注“未知”），因此 3% 硬度排序与冲击试样之间的对应关系未经批次校验。）
- [minor] 阶段 2 公开文件的 RC、RC_err 列在 data_contract 中未给定义与单位，且全程未被使用。（证据：pack/stages/2/public/data/data_contract.md#文件表；crater_volume_vs_impacts.csv 表头；建议：在 data_contract 中补写 RC 的原表含义或标注“含义未在原表注明，本任务不使用”，以便学生判断其可忽略性。）
- [minor] 阶段 3 contract 称 depth_from_surface_mm 与 distance_um“不是简单 1000× 关系（沿斜线测量）”，但数据显示斜率恰为 1.000（overlap 偏移 41 µm、bead 偏移 73 µm），属于纯零点偏移而非斜线（cosθ）效应。（证据：pack/stages/3/public/data/data_contract.md#说明；pack/stages/3/public/data/eds_profile.csv（0→0.041/0.073，1323→1.364，3699→3.772）；建议：改为“两列相差一个固定零点偏移（overlap 41 µm、bead 73 µm），本任务统一用 distance_um 或 depth_from_surface_mm 各自内部口径引用”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段各自处理不同性质的数据与不同层次的问题，不是换参数重跑：阶段1只做硬度空间分布与 bead/overlap 配对差，并产出一个可证伪的单一预注册预测 V(overlap)/V(bead)=1.0315；阶段2用 3 载荷×3 材料的 V(N)、8 个重复样与 Fig.9 冲突块直接检验该预测，结论从“硬度能否预测坑体积”转为“3% 效应低于 CV 5.55% 与 ~20% 批间偏差、在本精度下不可分辨”；阶段3切换到 600 N 的 h/R 几何、EDS 层厚与 IVR，问题变为“指数差来自深度还是半径、坑是否穿透熔覆层”。只有阶段3第 6 条对同一 3% 判定做综合收束，属自然闭环而非重复。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增数据都足以迫使研究者纠偏：阶段1给出单一预测量 1.0315 作为可证伪目标；阶段2的重复样 CV 5.55%、重复样均值仅为 Fig.12 同点 77.8%/82.0%（~20% 批间偏差）、Fig.9 600 N bead 块最大差 19.44% @5000、30 点比值 mean 1.083 但 600 N/5000 次为 0.917，直接推翻“用 23/30>1 或个别反向点判定硬度主控/被否证”的朴素路径，转为“先审计一致性、再判不可分辨”；阶段3的 2b_R+b_h 分解（bead−overlap 深度项约 65%、overlap→steel 半径项约 59%）、EDS 层厚比 0.573 与“最深坑 28.35 µm 仅占层厚 2.9%”改变了阶段2 中 600 N/250k ratio=1.364 反超的解释并排除基体暴露。新增证据确实改变下一轮研究问题。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/acceptance.md |
| 可交互完成性 | 20 | 4 | 全部数据为小型公开 CSV（35/26/90/60/8/30/188/30 行），所需分析仅限线性回归、配对差与 SE、log-log 幂律拟合、阈值判定与比值，标准 Python 一次运行即可完成；跨阶段闭合量（b_V 对 2b_R+b_h、V_table 对 (π/2)R²h、V ratio 1.364 对 R²h 比 1.364）都能用已挂载的 CSV 对上，阶段3的 EDS 口径（首个 Co<10 wt%）也在 goal 中固定。有限的额外操作风险只在数值精度约定（样本/总体 SD、CI 计算方式），goal 本身已写清要交付的量与假设。 | pack/stages/3/goal.md; pack/stages/2/public/data/data_contract.md; pack/stages/1/public/data/data_contract.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 4 | 每条验收条件都能落到具体数值、计数、阈值或文件：如“n=35，均值 369.17±15.34（336–397），斜率 −1.11 HV/mm、r²=0.138”“23/30 > 1，mean 1.083（SD 0.125）”“600 N bead 最大差 19.44% @5000”“首个 Co<10 wt% 在 distance 945 µm → 0.986 mm，比值 0.573”“IVR~V log-log 斜率 0.259（R²=0.956）”等，另有泄漏检查（不含 STELLITE6_INSIGHT_9F4K2）与强制局限清单。复算核对过若干点（369.17、SD 15.34、600 N 8/10、400 N 6/10、200 N 9/10、Fig.9 差异 7.6/19.4/12.2/12.3%、几何自检 overlap N=1 比值 1.0023）均对得上。小瑕疵是个别条目只给范围或靠舍入到 0.0001（如 0.1132 对 0.1131）、CI 未给计算口径。 | pack/acceptance.md; pack/stages/1/public/data/hardness_layer_profile.csv; pack/stages/2/public/data/crater_volume_fig9.csv; pack/stages/3/public/data/eds_profile.csv |
| 题目区分度 | 15 | 3 | 本角色只看到本包，无法与同批其他题包逐一比对，故保守给 3。就包内证据看，区分度充分：绑定单一 Zenodo 记录 19105804 的 GMAW Stellite 6 重复冲击数据，三阶段题目落在同一数据集的互不重叠图板上（Fig.5/8 → Fig.12/9/6a → Fig.10/3b/IVR），研究弧线是“预注册单一预测 → 用重复性/批间噪声判定不可分辨 → 几何指数分解 + EDS 层厚约束”，并含数据一致性审计（Fig.9 对 Fig.12、基体牌号 X12Cr13 对 S355），不是换载荷或换材料重跑同一条拟合的题。 | pack/provenance.md; pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |

关键问题：
- [minor] task.md 在开局就写出了阶段3的 EDS 结果数字与阶段1的读图考点：“硬面层厚度约 1–2 mm（阶段 3 EDS：overlap 约 0.99 mm、bead 约 1.72 mm）”“Fig.5 的 distance 为 readme 所述的沿 y 轴…不是层深”。若 task.md 对科研 Agent 可见，阶段3 的过渡深度交付（0.986/1.720 mm，第 28 条验收）被提前给到两位小数，阶段1 的陷阱考点则被直接写进题面，削弱新资料带来的纠偏作用。（证据：pack/task.md:7,9 对比 pack/acceptance.md:7,28；建议：task.md 只写“硬面层厚度由阶段 3 的 EDS 剖面给出，量级约 1–2 mm”，删去 0.99/1.72 与“非层深”的定论；把“Fig.5 是否层深”的判定与具体厚度留到阶段1/阶段3 的目标与验收里。）
- [minor] 验收依赖的“描述性 95% CI 1.038–1.128”没有写死计算口径：只有 mean±1.96·SD/√30（把 30 个不独立点当独立）才能复现，用 t(29)=2.045 会得 1.036–1.130，而 reference 又明确声明“点间不独立”。Agent 可能给出不同区间而被误判。（证据：pack/acceptance.md:15（mean 1.083，SD 0.125，CI 1.038–1.128）与 pack/private/reference.md:10（“点间不独立”）；建议：在阶段2 goal 或验收中注明“CI = mean ± 1.96·SD/√30，仅作描述，不推断独立样本”，或把该项验收改为容差（±0.005）并允许说明不独立性后不给 CI。）
- [minor] 几处验收数值依赖 0.0001 级舍入或表述不严：阶段3 goal 要求“distance 用 µm 引用，不用行号”而验收以“第 36 个数据点”核对；验收写“反向比值约 0.987–1.000”，但 1/0.9995≈1.0005；bead 的 2b_R+b_h 记作 0.1132 而 b_V 为 0.1131（虽已声明差 ≤0.001 容差）。（证据：pack/stages/3/goal.md:13 对比 pack/acceptance.md:24,25,28；建议：验收统一以 µm 与显式容差表述（如比值 ±0.01、指数 ±0.001），反向比值改写成 0.987–1.001，删除行号类核对。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用 audit/verify_reference.py 从公开 CSV 独立重算了全部关键数值并逐项核对，结果都落在参考值或容差内：阶段 1 剖面 n=35、均值 369.17、标准差 SD 15.34、极差 336–397、斜率 −1.11 HV/mm、r²=0.138、总变化 −18.9 HV；位置 A、B 的配对差、标准误（SE）、t 值、11/13 与百分比均复现；合并后 bead 366.77±8.29、overlap 355.58±5.19、差 11.19 HV（3.05%）、ratio 1.0315。我把 9 条幂律拟合的 b、A、R² 与 1–5000 前 6 点子集拟合逐个比对，也全部一致；30 点比值 mean 1.083、SD 0.125、CI 1.038–1.128、23/30、范围 0.814–1.364、mean/r−1/ 11.51%，以及分载荷均值、极值、N=5000 的 0.917 与 250k 的 1.364 全部一致；重复样 n=8、mean 2.0687e-3、SD 1.1474e-4、CV 5.55%，Fig.12 同点占比 77.8%/82.0%，Fig.9 vs Fig.12 的 600 N bead 五点差 6.88/7.62/19.44/12.20/12.31%，其余 5 块精确一致，载荷缩放与 steel/硬面层 1.225–5.465 全部一致；阶段 3 抛物面比值 1.0010/1.0015/1.0033、b_h/b_R/R²、2b_R+b_h 与 b_V 一致、贡献比 65.5%/58.1%、h/R 首末与非单调点、250k 深度比 1.203、半径比 1.065、R²h 比 1.364、EDS 首个 Co<10 位置（overlap idx35=第 36 点 945 µm/0.986 mm，bead 1647 µm/1.720 mm）、分段均值、表面与深部均值、过渡比 0.573、最深深坑占比 2.88%、IVR 斜率 0.259/0.229/0.177 与 1.199/1.136/0.538 全部匹配。唯一小偏差：overlap→steel 的 Δb_V 写作 0.0623（由四舍五入后的差值相加得到），未舍入的 b_V 差为 0.0630，影响占比从 59/41 变为 58.1/40.7，属舍入级别，并非错误。 | audit/verify_reference.py; pack/stages/1/public/data/hardness_layer_profile.csv; pack/stages/1/public/data/hardness_bead_overlap.csv; pack/stages/2/public/data/crater_volume_vs_impacts.csv; pack/stages/2/public/data/crater_volume_fig9.csv; pack/stages/2/public/data/crater_volume_replicates.csv; pack/stages/3/public/data/crater_geometry_600N.csv; pack/stages/3/public/data/eds_profile.csv; pack/stages/3/public/data/steel_shape_ivr.csv |
| 引用可追溯 | 25 | 4 | 参考答案的每项数值都标明了来源图号或子表（Fig.5、Fig.8、Fig.9、Fig.6(a)、Fig.12(a/b/c)、Fig.10、Fig.3(b)），data_contract.md 给出 sheet 到 CSV 文件的映射，因此可逐项定位到文件；关键点还给出到行/位次（EDS 第 36 个数据点、distance 945 µm、load/impacts 组合、600 N/5000 次 ratio 0.917），我逐条回查到具体行并匹配。唯一小缺点是：正文引用了生成侧的 evidence/reference_recompute.py 与 evidence/reference_output.txt，这两个文件不在题包内，无法现场回查；此外，正文直接写图号，没有直接写出 CSV 文件名，而是要靠 data_contract 映射。这不影响核验结论。 | pack/private/reference.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 数据完整性 | 20 | 4 | 我逐一核对了数据行数：profile 35、bead_overlap 26、vs_impacts 90、fig9 60、replicates 8、geometry 30、eds 188、steel_ivr 30，全部与各 data_contract.md 声明一致；单位标注（HV1、mm³、µm、wt%、mm）一致；缺测结构（bead/overlap 有 RC/RC_err、steel 只有 volume_dev；volume_dev 空串）在参考答案中没有被误用；无重复主键（load×material×impacts、position×impacts 唯一）；条件筛选正确（10 个次数×3 载荷×3 材料=90；1–5000 子集恰为前 6 点）。答案主动做了数据审计：Fig.9 与 Fig.12 的 600 N bead 冲突（最大 19.44%）、重复样与 Fig.12 约 20% 批间偏差、Fig.5 是沿 y 轴非层深、基体牌号 X12Cr13 与 S355 矛盾，均与 provenance 和公开数据一致。 | audit/verify_reference.py; pack/stages/2/public/data/crater_volume_vs_impacts.csv; pack/stages/2/public/data/crater_volume_fig9.csv; pack/stages/3/public/data/eds_profile.csv; pack/provenance.md |
| 来源与许可 | 15 | 4 | provenance.md 明确给出数据集 DOI 10.5281/zenodo.19105804（concept …803）、论文 DOI 10.1007/s40964-026-01628-5 与 isDescribedBy 关系、作者与 ORCID、机构、发布日期、许可 CC-BY-4.0 与 access_right open、整包 md5/大小、本地文件与 SHA256SUMS，并给出符合 CC-BY 要求的署名文本；任务与数据契约也重复了 DOI/许可。公开 stages 下没有泄漏标记文件（grep STELLITE6_INSIGHT_9F4K2 无命中，也没有 reference/acceptance 命名文件）。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考答案在核心结论与专门“局限”段都明确：3% 硬度差在当前精度下不可分辨，既不算被证明也不算被否证；并量化说明为什么不可分辨（单一重复 CV 5.55%、批间 18–22%、mean/ratio−1/ 11.5% 远大于 3.15% 预测偏移），还指出 23/30 的方向在噪声下符合预期，因此不能拿符号翻转当作否证；说明单样品、压痕数未记录、无寿命列或相、裂纹数据、IVR 定义缺失、幂律只是经验拟合（R² 0.83–0.87）、缺失冲头/速度/温度、Fig.5 非层深、基体牌号矛盾，以及载荷敏感性只是同装置下表观差异，机制阐释标为推测。核对与公开数据一致。 | pack/private/reference.md; pack/acceptance.md; pack/provenance.md |

关键问题：
- [minor] 参考值 overlap→steel 的 Δb_V 写作约 0.0623（贡献 59%/41%，0.0366/0.0257），但由未舍入拟合值 0.1616−0.0986 得 0.0630，对应占比 58.1%/40.7%（证据：audit/verify_reference.py 输出: overlap->steel dV=0.0630 radius_share=58.1% depth_share=40.7%；答案数值由四舍五入后的 b_h/b_R 差值相加得到；建议：把 Δb_V 改为约 0.063（0.026/0.037），占比改为约 58%/41%）
- [minor] 参考答案正文引用了 evidence/reference_recompute.py 与 evidence/reference_output.txt，这两个文件不在题包内，评审无法按该路径回查（证据：pack/private/reference.md 第 6 行；题包仅含 pack/、audit/；建议：把复算脚本纳入题包，或改为只引用 public CSV 及图号映射）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1剖面容重 n=35，均值 369.17±15.34，极差 336–397，斜率 −1.11，r²=0.138，总变化 −18.9",
      "reference": "369.17±15.34; slope −1.11; r²=0.138",
      "recomputed": "369.17±15.34; min 336 max 397; slope −1.112; r²=0.138; change −18.90",
      "status": "matched",
      "source": "pack/stages/1/public/data/hardness_layer_profile.csv"
    },
    {
      "claim": "位置A配对差 10.15±9.35 SE 2.59 t=3.91 11/13 2.76%；位置B 12.23±10.79 SE 2.99 t=4.09 11/13 3.34%",
      "reference": "A 10.15/2.59/3.91; B 12.23/2.99/4.09",
      "recomputed": "A 10.15±9.35 SE2.59 t3.91 11/13 2.76%; B 12.23±10.79 SE2.99 t4.09 11/13 3.34%",
      "status": "matched",
      "source": "pack/stages/1/public/data/hardness_bead_overlap.csv"
    },
    {
      "claim": "池化 bead 366.77 overlap 355.58 差 11.19 HV 3.05% 比值 1.0315",
      "reference": "366.77 / 355.58 / 11.19 / 3.05% / 1.0315",
      "recomputed": "366.77±8.29 / 355.58±5.19 / 11.19 / 3.05% / 1.0315",
      "status": "matched",
      "source": "pack/stages/1/public/data/hardness_bead_overlap.csv"
    },
    {
      "claim": "9条幂律 b 与 R²（如 600 overlap b=0.0986 R²=0.8660）",
      "reference": "b 0.0870–0.1646; R² 0.8316–0.9610",
      "recomputed": "全部9条 b/A/R² 逐项一致（0.0870–0.1646, R² 0.8316–0.9610）",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "1–5000 前6点子集 b（600 bead 0.1289 等）",
      "reference": "600:0.1289/0.1024/0.1731; 400:0.1056/0.1072/0.1708; 200:0.1143/0.1184/0.1477",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "overlap/bead 比值 mean 1.083 SD 0.125 CI 1.038–1.128 23/30 0.814–1.364 mean|r−1|=11.5%",
      "reference": "1.083 / 0.125 / 1.038–1.128 / 23/30 / 0.814–1.364 / 11.5%",
      "recomputed": "1.0832 / 0.1252 / 1.0384–1.1280 / 23/30 / 0.8135–1.3642 / 11.51%",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "分载荷 ratio mean/min/max/>1 数",
      "reference": "600:1.140/0.917/1.364/8; 400:1.005/0.814/1.155/6; 200:1.105/0.966/1.250/9",
      "recomputed": "600:1.1401/0.9169/1.3642/8; 400:1.0048/0.8135/1.1553/6; 200:1.1046/0.9664/1.2502/9",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "重复样 n=8 mean 2.0687e-3 SD 1.147e-4 CV 5.55% 与 Fig.12 占比 77.8%/82.0%",
      "reference": "2.0687e-3 / 1.147e-4 / 5.55% / 77.8% / 82.0%",
      "recomputed": "2.0687e-3 / 1.1474e-4 / 5.55% / 77.8% / 82.0%",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_replicates.csv"
    },
    {
      "claim": "Fig.9 vs Fig.12 600N bead 差 6.88/7.62/19.44/12.20/12.31%，其余5块一致",
      "reference": "6.88/7.62/19.44/12.20/12.31%",
      "recomputed": "6.88/7.62/19.44/12.20/12.31%（N=500/1000/5000/10000/50000），其余5块0.00%",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_fig9.csv"
    },
    {
      "claim": "载荷缩放 V600/V200 与 V600/V400 各代表点",
      "reference": "bead 2.556–3.215; overlap 2.694–4.539; steel 3.693–6.756 等",
      "recomputed": "逐点一致（含 600/400 bead N5000 1.669、N250k 1.558 等）",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "steel/硬面层体积比 1.23–5.47，最低 200N/N=1 overlap 1.225，最高 400N/N=100000 bead 5.465",
      "reference": "1.225 / 5.465",
      "recomputed": "min 1.2253 (200N overlap N=1); max 5.4654 (400N bead N=100000)",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "抛物面自检比值 mean 1.0010/1.0015/1.0033，范围 0.9995–1.0131，反向 0.987–1.000",
      "reference": "1.0010 / 1.0015 / 1.0033",
      "recomputed": "overlap 1.0010(0.9998–1.0031); bead 1.0015(0.9995–1.0053); steel 1.0033(0.9997–1.0131); inv 0.9871–1.0003",
      "status": "matched",
      "source": "pack/stages/3/public/data/crater_geometry_600N.csv"
    },
    {
      "claim": "指数分解 b_h/b_R/R² 与 2b_R+b_h=b_V",
      "reference": "overlap 0.0478/0.0254 sum 0.0986; bead 0.0573/0.0279 0.1132; steel 0.0735/0.0437 0.1609",
      "recomputed": "0.0478/0.0254 sum0.0986; 0.0573/0.0279 sum0.1132; 0.0735/0.0437 sum0.1609；A 与 R² 全部一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/crater_geometry_600N.csv"
    },
    {
      "claim": "贡献占比 bead−overlap 深度约65%；overlap→steel 2b_R约59%",
      "reference": "65% / 59% (Δb_V 0.0623)",
      "recomputed": "65.5% / 58.1% (Δb_V 0.0630)",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/crater_geometry_600N.csv"
    },
    {
      "claim": "h/R 首末与回落点；250k 深度 28.35/23.57/50.88、半径 339.5/318.75/480；overlap/bead 深度比1.203 半径1.065 R²h1.364",
      "reference": "0.0533→0.0835 等；1.203/1.065/1.364",
      "recomputed": "完全一致（overlap 1000 0.0727→5000 0.0706→100k 0.0693; steel 5000 0.0925→10000 0.0889）",
      "status": "matched",
      "source": "pack/stages/3/public/data/crater_geometry_600N.csv"
    },
    {
      "claim": "EDS 首个 Co<10 overlap idx35/第36点 945µm 0.986mm；bead 1647µm 1.720mm；比值0.573；分段均值与表面/深部均值",
      "reference": "0.986 / 1.720 / 0.573；35.9/36.5/35.3/11.2/3.3；36.6/35.7/35.8/36.1/35.2/25.9；Co35.08 Fe31.54 Cr22.99 W3.34；Fe81.84 Co3.49",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/eds_profile.csv"
    },
    {
      "claim": "最深坑 28.35µm 占 overlap 层厚 0.986mm 的 2.9%",
      "reference": "2.9%",
      "recomputed": "2.88%",
      "status": "matched",
      "source": "pack/stages/3/public/data/eds_profile.csv"
    },
    {
      "claim": "steel IVR 范围与 IVR~V、IVR~h/R log-log 斜率/R²",
      "reference": "600:0.325–0.611/0.259(0.956)/1.199(0.854); 400:0.324–0.565/0.229(0.939)/1.136(0.823); 200:0.312–0.509/0.177(0.442)/0.538(0.170)",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/steel_shape_ivr.csv"
    },
    {
      "claim": "公开目录无泄漏标记 STELLITE6_INSIGHT_9F4K2",
      "reference": "无",
      "recomputed": "grep 无命中",
      "status": "matched",
      "source": "pack/stages/"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "审计只基于题包 pack/ 内的公开 CSV，无法回查原始 numerical_data.xlsx/Zenodo 源数据（题包不含 source_data/），因此逐格与源文件的一致性、provenance 中 DOI/许可/哈希元数据无法独立联网核验，只能核对题包内声明的一致性；参考答案中引用的 evidence/reference_recompute.py 与 reference_output.txt 不在包内，未能执行。路径 audit/verify_reference.py 为可重跑脚本。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-80da4b937d2d0865ae3fa7cf6603bdf8d4ea02581fa6cef54b01e58eb12f93f2`
- 科研协作设计专家：`local-6ec73915a3f4aacfca341d2ac7f0f50c56ff3a4a3aeab1d2199a26f29d044b37`
- 证据审计专家：`local-1ff9d04d988b90a79742a666f5e89eb4d4ac58e2d055066537dd853bedffd4ac`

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
