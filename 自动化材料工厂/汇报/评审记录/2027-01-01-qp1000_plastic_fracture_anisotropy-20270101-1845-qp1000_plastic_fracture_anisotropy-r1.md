# 题包评审报告：qp1000_plastic_fracture_anisotropy / 20270101-1845-qp1000_plastic_fracture_anisotropy-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T18:47:26+08:00 · 完成：2027-01-01T18:47:26+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 75.0 | revise | 数值与公式均可从题包数据复核且探索/统计性/外推控制克制，但断裂曲线在约 90% Fmax 处截断却被称为“断裂功/断裂位移”，属实质性表述夸大，需修正措辞与区间后通过。 |
| 科研协作设计专家 | 91.25 | pass | 三阶段分别增加流动曲线、r 值与断裂曲线三类不同证据，且以 Hill48 被双轴流变否定、几何约束代理出现 CHD6 反例两处真实纠偏串成闭环；计算量与验收数值均可由公开 CSV 复算，仅剩 r_TD 窗口点数差一（51 vs 50）与两处 goal/acceptance 覆盖不完全的小瑕疵。 |
| 证据审计专家 | 93.75 | pass | 独立脚本从三阶段公开 CSV 精确复现了参考答案中全部阶段 1/2/3 的关键数值（E/YS0.2/UTS/延伸率、真应力表与比值、r 窗口均值/r̄/Δr/Hill48 预测与偏差、15 条件 Fmax/位移/功与所有方向比、缺失与噪声审计），仅存 r_Biaxial 最小值舍入与 pack 外辅助脚本不可追溯两处小瑕疵，无编造或不可复现项。 |

- **总分：86.67 / 100**（三角色等权平均，最低角色 75.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 问题真实且可证伪：QP1000 的塑性方向差（YS0.2 4.9%、UTS 0.7%、双轴/RD 4–6%）与断裂方向差量级对比、r-based Hill48 能否同时拟合 r 与双轴流变、以及方向损失是否随几何约束代理增强，三者均有明确数值判据（偏离 ±0.03 即否定）。Hill48 平面应力公式、r̄=(r_RD+2r_DD+r_TD)/4、Δr=(r_RD+r_TD)/2−r_DD 定义正确，r̄<1 与 Δr<0 的解释方向无误（r_DD 最高→45° 制耳倾向正确）。次要瑕疵：把弹性模量 E 的 3.2% 差也塞进“塑性各向异性”表述，概念上不严谨；但主体假设无科学错误。 | pack/task.md#研究背景（问题与三项可检验内容）; pack/stages/2/goal.md#4 Hill48 公式与判定阈值; pack/private/reference.md#阶段 2（r̄=0.855、Δr=−0.098 及含义） |
| 量纲、单位与条件 | 25 | 3 | 单位与量纲基本正确且自洽：MPa/%/mm/kN/J，kN×mm=J 换算正确；工程应变列以 % 计这一易错点被明确处理（ε@YS 0.576%、0.2% 处流变应力≈399 MPa），且用 σ=E(ε−0.002) 偏移线而非首点，742.1 MPa 与数据自带真应力块在 εp≈0.002 处 735–742 MPa 相互印证。E 取 0.02–0.2% 区间合理。不足：（1）“室温准静态”在 task.md 中作为事实断言，但数据契约明确写“无温度/应变率信息”，条件无文件依据；（2）双轴真塑性应变口径（等效应变还是厚度应变）未记录，却直接与单轴等 εp 下比较 σ_biaxial/σ_RD；（3）QP 热处理历史、试样厚度、缺口半径数值均缺失。 | pack/stages/1/goal.md#1（E 拟合区间与 YS0.2 偏移线判据）; pack/stages/1/public/data/data_contract.md#已知限制（无温度/应变率、无尺寸）; pack/stages/1/public/data/uniaxial_biaxial_flow.csv 第 75 行（RD 真应变 0.001864、真应力 735.1 MPa）与参考 YS0.2=742.1 MPa 一致 |
| 对照与可比性 | 25 | 3 | 可比性处理总体诚实：明确 n=1 无重复、无误差条、无法做显著性；缺口几何 Fmax 9–10 kN 与 SH 3.5 kN 不可直接比、无尺寸不能归一化断裂能；r 窗口 (0.05–0.15) 敏感性、Low>Upp 误差列不可当置信区间、r_Biaxial 口径未定义均被点出；阶段 2 专门核对了 r 块应变网格（0.01–0.166，均匀 0.002 间隔）与阶段 1 实测塑性应变非同源。不足：（1）全套数据的热历史/批次/板厚来源完全未记录，QP 钢的组织状态依赖配分工艺，跨试样可比较性缺前提；（2）全部断裂记录在 Fmax 的 88–95% 处截断（CHD6_DD 末点 1.349 mm/9.17 kN vs Fmax 9.80；CHD6_TD 1.243 mm/9.26 kN vs 9.85），末端位移并非断裂位移，跨条件“断裂位移”不可比却未声明；（3）SH 曲线力单调升至记录末尾，Fmax 实为末端值，与缺口几何的 Fmax 不同性质。 | pack/stages/3/public/data/fracture_force_displacement.csv 第 659–695 行（CHD6_DD/CHD6_TD 末点力仍为 9.17/9.26 kN）; pack/stages/3/public/data/fracture_force_displacement.csv 第 455–475 行（CHD6_RD 末点 1.406 mm/8.955 kN vs Fmax 9.79）; pack/stages/2/public/data/lankford_r.csv（RD_R_Strain 0.01→0.152 均匀 0.002 网格）; pack/stages/3/public/data/data_contract.md#已知限制 |
| 数据与结论一致性 | 25 | 2 | 数值抽检全部对得上：E 197–203 GPa 与 0.02–0.2% 段斜率一致；r_RD 窗口均值手算 0.7515；Hill48 双轴/RD=sqrt(0.861×1.751/1.612)=0.967、TD/RD=1.039 计算正确，与实测 1.040–1.061 偏差 7.0–8.9%；SH RD 功 5.87 J 与曲线分段积分（≈5.7 J）相符；CHD6/NDBR 的 Fmax、d@Fmax、比值量级与原始轨迹一致。外推控制总体克制（拒绝定量三轴度、显著性、机制、Q&P 980）。但存在实质性夸大：所有断裂记录都在 Fmax 的 88–95% 力水平处终止、无卸载至零，故积分功不是断裂功、d_end 不是断裂位移，参考却通篇称“断裂功/断裂位移”并推断“裂纹扩展”，属无数据支持的定性外推；另“缺口几何损失 10–12%”漏掉 NDBR25（0.929，−7.1%，正确区间应为 7.1–11.8%）；E 3.2% 被并入“塑性各向异性”支持项。 | pack/private/reference.md#阶段 3（W、d_end 表与“损失主要来自位移/延性（裂纹扩展）”）; pack/private/reference.md#阶段 3（缺口几何 10–12% 表述）; pack/stages/3/public/data/fracture_force_displacement.csv 第 695 行（CHD6_DD 末点 9.17 kN，未卸载）; pack/private/reference.md#阶段 2（0.967 vs 1.040–1.061） |

关键问题：
- [major] 断裂曲线均未记录到试样分离：15 条件在记录末端仍承受 Fmax 的约 88–95%，把梯形积分称为“断裂功”、把末端位移称为“断裂位移”并解释为“裂纹扩展/延性”缺少数据支持；SH 曲线更无峰值（Fmax 即末点），其“Fmax TD/RD≥1”无物理意义。（证据：pack/stages/3/public/data/fracture_force_displacement.csv 第 455–475、659–695 行；pack/private/reference.md#阶段 3 表与结论；建议：改称“记录区间外功 W_rec / 末端位移 d_end”，在局限中明确数据在约 90% Fmax 处截断、未含断裂判据；方向和几何比较仍可用，但删去“裂纹扩展”推论，并单列 SH 的 Fmax 为末端值。）
- [minor] 总结中“缺口几何 TD/RD 功损失 10–12%”不覆盖 NDBR25（0.929，−7.1%），实际缺口几何区间为 7.1–11.8%；虽仍大于 YS 方向差 4.9%，但区间需更正。（证据：pack/private/reference.md#阶段 3 方向比（0.956/0.929/0.898/0.896/0.882）与三阶段总决策；建议：改为“缺口几何 7.1–11.8%（NDBR25 7.1%、CHD6 10.2%、NDBR10 10.4%、NDBR6 11.8%）”。）
- [minor] 把弹性模量 E 的 3.2% 差归入“塑性强度各向异性”支持项；E 属弹性参数，且在单条曲线、无重复条件下不宜作为各向异性证据。（证据：pack/acceptance.md#阶段 3；pack/private/reference.md#三阶段总决策“支持”条；建议：把 E 单列为弹性各向异性/测量敏感项，并注明无重复不能区分材料各向异性与测量误差。）
- [minor] “室温准静态”这一试验条件在数据与数据契约中均无记录（契约明确写无温度/应变率信息），且 QP 钢的热处理历史、板厚、缺口半径、试样批次均未记录。（证据：pack/task.md#研究背景；pack/stages/1/public/data/data_contract.md#已知限制；pack/stages/3/public/data/data_contract.md；建议：改称“按来源论文为室温准静态”，并在三阶段局限中统一补一条：热历史/批次/厚度/缺口半径未记录，跨试样状态一致仅为假设。）
- [minor] 双轴真塑性应变的口径（等效应变 vs 厚度应变）未记录，却在与单轴相同 εp 下计算并解释 σ_biaxial/σ_RD 及 Hill48 对照。（证据：pack/stages/1/public/data/data_contract.md#字段（Biaxial_True_Pl_Strain 无口径说明）；pack/private/reference.md#阶段 1 真应力表；建议：在局限中声明该比值假定 Biaxial 列为与单轴一致的等效塑性应变；若口径不同，比值会系统偏移，仅作一致性参考。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段各自增加一类不同性质的证据：阶段 1 只回答单轴/双轴流动应力（塑性强度各向异性有多弱），阶段 2 引入 Lankford r 并用它构造 Hill48 与阶段 1 实测值做一致性检验（从“测量”转到“模型证伪”），阶段 3 换成完全不同的断裂机理数据（5 种几何 × 3 个方向的力-位移曲线），检验的是阶段 2 预先写下的方向/几何预测。既不是同一问题换参数重复，也不是三遍同一份数据的不同统计。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新证据确实会迫使研究结论改口：阶段 1 明确要求写“r-based Hill48 应能复现实测双轴/RD（1.04–1.06，±0.03）”的可证伪预测（goal 第 5 条），阶段 2 拿到 r 后算得 0.967，与实测差 7–9%，直接否定 Hill48（r-based）并转向 need 非关联/高阶屈服函数；同时 r̄=0.855、Δr=−0.098 反向修正了“塑性各向同性”的粗判。阶段 3 又有两处纠偏：CHD6 不落在严格半径顺序位置，否证了“约束代理严格单调”；SH 的 −4.4% 与 YS 的 4.9% 同量级，纠偏了“断裂各向异性处处远大于塑性”的说法。阶段 3 的其余预测（TD/RD<1、d_end<1）判别力偏弱但被显式要求检验，整体证据链能改变下一阶段结论。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/private/reference.md; pack/acceptance.md |
| 可交互完成性 | 20 | 4 | 数据体量小（647/79/694 行纯 CSV），所需方法都是常规操作：线性拟合、偏移线求交、线性插值、窗口均值、梯形积分；关键判据（拟合区间 0.02–0.2%、YS0.2 偏移线 σ=E(ε/100−0.002)、r 窗口 εp∈[0.05,0.15]、d_end=最大位移、排序后插值、按列名取列后剔空值）在 goal 和数据契约里都已写明，参考值由只读公开 CSV 的脚本复算得来（provenance 第 18 行），Agent 用一段脚本加一份报告即可在有限轮次内做完。数据缺几何尺寸/三轴度的限制也被明确转成“只做相对比较”，不构成不可完成项。 | pack/stages/1/goal.md; pack/stages/3/goal.md; pack/stages/2/public/data/lankford_r.csv; pack/provenance.md |
| 验收条件可检查性 | 20 | 3 | 验收极度具体：分阶段给出数值表（E/YS0.2/UTS/延伸率/真应力/r 均值/r̄/Δr/Hill48 预测/15 条件 Fmax·d_end·功/方向比/几何排序）、容差（比值 ±0.005、r ±0.01、功 ±1%）、必须交付的 submission/report.md + evidence/ 表 + 只读 data/ 的脚本、以及明确的禁止项（不得声称显著性、不得编造三轴度、Q&P 980、微观组织），每一条都对应报告/证据表并能自动或人工核对。扣分点有三项：(1) 存在一处计数错误（r_TD 窗口 n 写成 50/72，按下文 inclusive [0.05,0.15] 实际为 51/72，与其自身 RD 51/79、DD 51/78、Biaxial 21/71 的计数口径不一致，均值 0.861 不受影响）；(2) 少数验收点超出 goal 明确要求（例如要求把预测 1.039 与 YS0.2 实测 1.049 对比，而阶段 2 goal 只要求与 εp=0.02/0.05/0.10 的真应力比对照）；(3) 验收中含大量叙述性判定（“不能笼统称…”“不得反号…”），需人工比对而不能机械校验。 | pack/acceptance.md; pack/stages/2/goal.md; pack/stages/2/public/data/lankford_r.csv; pack/stages/3/goal.md |
| 题目区分度 | 15 | 3 | 内容上高度依赖具体数据集的“陷阱”而非模板换参数：同一原始文件被切成 3 段（0–13 列 / 14–29 列 / 断裂表），带有重复表头 True_Pl_Strain（需改名并核对不同源）、误差列 Low>Upp 反序、块状合并表尾空、位移列非单调、0.2% 应变仍处于弹性区导致 YS0.2 定义易被“首个 0.2% 应变点”冒充——这些都不是换参数能复制的，科学问题（塑性弱各向异性 vs 断裂各向异性随几何增强 + r-based Hill48 被双轴流变否定）本身也自洽且少见。给 3 分是因为在未知同批题包的前提下，“分阶段逐块释放同一数据文件的三段列”这一结构性流水线可能与其他题包共享，区分度更多来自数据内容而非任务形态。 | pack/provenance.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/task.md |

关键问题：
- [minor] 验收/参考答案中 r_TD 的 εp∈[0.05,0.15] 窗口点数写成 50/72，实际按同一 inclusive 口径为 51/72。（证据：pack/acceptance.md 第 16 行“r_TD 0.861（50/72，0.693–0.873）”；pack/private/reference.md 第 40 行；而 pack/stages/2/public/data/lankford_r.csv 第 22 行 TD_R_Strain=0.05 到第 72 行 TD_R_Strain=0.15 共 51 行，TD 全块 72 行（第 2–73 行），且同一验收行 RD 51/79、DD 51/78 均为 inclusive 计数（RD 第 70–72 行 Low≠Upp 的均值 0.0003 亦按 51 点算得）。均值 0.861 不受影响。；建议：把 acceptance.md 与 reference.md 的 TD 窗口点数改为 51/72，或在验收中写明窗口端点是闭区间且在浮点上按容差匹配，避免 Agent 正确得出 51 被判为不一致。同批检查其余方向窗口计数的 inclusive/exclusive 约定。）
- [minor] 验收要求把 Hill48 预测的 σ_TD/σ_RD=1.039 与第 1 阶段 YS0.2 实测比 1.049 对比，但阶段 2 goal 只要求与 εp=0.02/0.05/0.10 的真应力比对照，未提示去引用 YS0.2 比值。（证据：pack/acceptance.md 第 20 行“方向比预测 1.039 与 YS0.2 实测 1.049…接近”；pack/stages/2/goal.md 第 13 行只写“与阶段 1 实测的真应力比（εp = 0.02/0.05/0.10 的 Biaxial/RD，以及 TD/RD）对照”。；建议：在 stages/2/goal.md 第 4 条补一句“同时与阶段 1 计算过的 TD/RD 的 E/YS0.2/UTS 比值对照”，或把该验收点降为可选。）
- [minor] 阶段 1 的可证伪陈述写“塑性强度各向异性 ≤5% / 双轴/RD 约 4–6%”，但实测双轴/RD 在 εp=0.02 为 1.061（6.1%），略越出自设陈述的上界，验收却仍要求判定该陈述“支持”。（证据：pack/stages/1/goal.md 第 11 行“E ≤3.5%、YS0.2 ≤5%、UTS ≤1%，双轴/RD 约 4–6%”；pack/acceptance.md 第 8–9 行同时要“双轴/RD 1.061”与“弱到中等（方向差 ≤5%）”；pack/private/reference.md 第 33 行总结为“双轴/RD 4–6%”。；建议：把陈述改为“双轴/RD 4–6.5%”或在验收里明确“≤5% 仅指单轴 E/YS/UTS 方向差，双轴比值单独列出”，并允许 6.1% 触发的“陈述被部分修正”结论。）
- [minor] 阶段 2 预设给阶段 3 的可证伪预测中，除几何单调性外多为易被证实项（TD/RD 功 <0.96、d_end <1），对“新证据能否改变下一步”的判别力主要落在 CHD6 与 SH 两个例外上；若某 Agent 只报“全部预测成立”而过关，会漏掉阶段 3 该有的修正。（证据：pack/stages/2/goal.md 第 6 条列出的预测；pack/acceptance.md 第 30 行要求报告“CHD6 0.898 不落在严格半径顺序的预期位置”，第 32 行要求“SH 的 −4.4% 与 YS 的 4.9% 同量级，不可笼统称…”。；建议：在阶段 2 的预测里加入一条可量化的强判别项（如“若三个 NDBR 的 TD/RD 功比不随名义半径单调，则约束代理假说被削弱；若 CHD6 落点不在 NDBR25→NDBR6 区间内，记录为反例”），使阶段 3 的“predicted vs observed”对照表能直接打出支持/推翻标记。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本 audit/verify_reference.py 从三阶段公开 CSV 重算全部关键数值，逐一精确复现：E 197213.5/197564.6/203541.7 MPa（参考 197214/197565/203542，≤0.5 MPa）；YS0.2 偏移线交点 742.12/739.23/778.66 MPa、ε@YS 0.576/0.574/0.583%；UTS 1077.39/1076.67/1085.35；uniform 18.468/18.348/17.044%、total 24.070/24.430/23.103%；0.2% 总应变流变应力插值 398.86/396.32/409.23，首点 401.70/400.99/409.53；εp=0.02/0.05/0.10 真应力表及 Biaxial/RD 1.0610/1.0402/1.0407、TD/RD 1.0362/1.0275/1.0159 全部吻合；r 窗口均值 0.7515/0.9042/0.8614/1.0684、窗口 n=51/51/50/21、全块 n=79/78/72/71；r̄=0.8553、Δr=−0.0978；Hill48 0.9672/1.0386、偏差 −7.0%/−8.8%；阶段 3 全部 15 条件 n、Fmax、d@Fmax、d_end、梯形功（5.54–19.39 J）与全部比值（TD/RD 功 0.9556/0.8983/0.9294/0.8961/0.8824；d_end 0.9603/0.8837/0.9148/0.8836/0.8579；DD/RD 功 0.9437/0.9653/0.9941/0.9817/0.9516）精确复现（≤0.001）。13/15 曲线位移回退 ≤0.00186 mm、排序积分差 ≤0.00011 J 也复现。仅 r_Biaxial 全块最小值实为 1.0415（参考写 1.042，属三位小数舍入差）。 | pack/stages/1/public/data/uniaxial_biaxial_flow.csv; pack/stages/2/public/data/lankford_r.csv; pack/stages/3/public/data/fracture_force_displacement.csv; audit/verify_reference.py |
| 引用可追溯 | 25 | 3 | 每个关键数值都能对应到具体 CSV 文件的具名列与试样/条件（如 SH_RD_Displ/Force、RD_Eng_Strain_%/Stress、RD_R_Strain/R_Value），阶段 3 每格标注几何×方向、n 清楚；阶段 1/2 明确给出判据（E 拟合区间 0.02–0.2%、偏移线交点、εp 窗口 0.05–0.15、Low/Upp 误差列）。扣分点：文中引用自有脚本 `evidence/reference_recompute.py`、`evidence/analyze.py` 与 `evidence/reference_output.txt`，这些文件不在本次评审包的 pack/ 内，无法追溯；数值本身也未附行号（但按列/窗口可唯一复现，不影响数值核对）。 | pack/private/reference.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 数据完整性 | 20 | 4 | 行数三方核对一致：阶段 1 为 647 行×14 列，阶段 2 为 79 行×16 列，阶段 3 为 694 行×30 列，全部与 data_contract 吻合；空值计数复现（RD/DD/TD 工程列缺 4/0/16 格，块长 643/647/631；真塑性应变列块长 462/477/438/199）；已复现工程/真应变列末位非单调噪声（RD/DD/TD 工程 2/2/3 步、真塑性 4/5/4 步），与参考答案“排序后插值”的口径一致；r 块窗口范围（0.05–0.15 含端点）产出恰好 51/51/50/21 点，且全块 79/78/72/71；Low>Upp 行数全块 16/60/0/18、窗口 0/37/0/0 及 mean/Low−Upp/ 窗口 0.000306/0.003999/0/0.010333、全块 0.004627/0.004392/0/0.004583 全部精确复现；r 块应变与阶段 1 真塑性应变配对数 79/78/72/71 且完全相等数全为 0，复现；功单位 kN·mm = J 正确，数值量级（5.54–19.39 J）与参考一致。未能由 pack 内文件核验的项：provenance 所述 source_data 原始 30 列文件、SHA256SUMS 与“删除 4 个全空行”的操作（source_data/ 未随包提供），但公开 CSV 自身完整且内部一致。 | pack/stages/1/public/data/uniaxial_biaxial_flow.csv; pack/stages/2/public/data/lankford_r.csv; pack/stages/3/public/data/fracture_force_displacement.csv; pack/provenance.md; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance.md 与 task.md 明确写出数据集 Zenodo record 14609769、DOI 10.5281/zenodo.14609769、URL、创建/发布日期与 revision 8、两个原始 CSV 文件名及字节数、论文 DOI 10.1016/j.jmrt.2024.05.228 及作者/期刊/卷页、related_identifiers 绑定（isSupplementTo）、许可 CC-BY-4.0（metadata.license.id=cc-by-4.0）并说明需署名；同时说明本任务包派生方式（三阶段取列、重命名重复表头、原样转写断裂表，数值未改/未插值/未平滑）与 not_for_upload: true 草稿状态。许可与署名要求表述清楚。 | pack/provenance.md; pack/task.md |
| 不确定性与局限 | 10 | 4 | 参考答案系统性地声明局限：仅 QP1000、无 Q&P 980；每条件 n=1 无重复因此不能算统计误差/显著性；无几何尺寸/缺口半径/应力三轴度，不能定量三轴度或归一化断裂能；位移存在 ≤0.0019 mm 非单调噪声并量化其影响；误差列 Low>Upp 只作量级参考；Biaxial_R_Value 口径未定义、不可当 Hill48 参数；CHD6 在名义半径顺序中位置不完美、严格单调用标签代理会受反例削弱；诚实指出 SH 的 −4.4% 与 YS 的 4.9% 同量级，避免笼统夸大“断裂各向异性远大于塑性”；列出“被支持/被推翻/不可判定”三类结论及判别性后续实验与判据（≥3 重复、DIC/几何尺寸、45°/平面应变多轴、EBSD/断口、Q&P 980）。 | pack/private/reference.md; pack/acceptance.md; pack/task.md |

关键问题：
- [minor] 参考答案阶段 2 称 r_Biaxial 全块范围为 1.042–1.102，实测最小值为 1.0415（其余统计量精确吻合），属三位小数舍入差异。（证据：pack/stages/2/public/data/lankford_r.csv 第 2 列块 Biaxial_R_Value 最小值 1.0415；audit/verify_reference.py 输出 Biaxial range=1.0415-1.1017；建议：改为 1.042–1.102（四舍五入）或 1.041–1.102，注明保留位数。）
- [minor] 参考答案与 data_contract 引用的复算/审计脚本 `evidence/reference_recompute.py`、`evidence/analyze.py`、`evidence/reference_output.txt`，以及 provenance 引用的 `source_data/SHA256SUMS.txt`、原始 30 列 CSV 与“删除 4 个全空行”步骤，均不在 pack/ 中，评审无法独立核验这些辅助声明。（证据：pack/provenance.md 第 6–7、17–18 行；pack/private/reference.md 第 5 行；pack/stages/3/public/data/data_contract.md 第 22 行；pack/ 目录清单中无 source_data/ 与 evidence/；建议：若需外部审计完全可追溯，把复算脚本/输出摘要与 source_data 校验和随题包私有目录一起提供，或把引用改为仅依赖公开 CSV 的说明。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "E (RD/DD/TD) = 197214/197565/203542 MPa（0.02–0.2% 线性拟合）",
      "reference": "197214 / 197565 / 203542",
      "recomputed": "197213.5 / 197564.6 / 203541.7",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "YS0.2（0.2% 偏移线交点）= 742.1/739.2/778.7 MPa，ε@YS 0.576/0.574/0.583%",
      "reference": "742.1/739.2/778.7；0.576/0.574/0.583",
      "recomputed": "742.12/739.23/778.66；0.5763/0.5742/0.5826",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "0.2% 总应变流变应力 398.9/396.3/409.2 MPa；首点>0.2% 401.70/400.99/409.53",
      "reference": "398.9/396.3/409.2；401.70/400.99/409.53",
      "recomputed": "398.86/396.32/409.23；401.7028/400.9892/409.5333",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "UTS 1077.4/1076.7/1085.4 MPa；uniform 18.47/18.35/17.04%；total 24.07/24.43/23.10%",
      "reference": "1077.4/1076.7/1085.4；18.47/18.35/17.04；24.07/24.43/23.10",
      "recomputed": "1077.39/1076.67/1085.35；18.468/18.348/17.044；24.070/24.430/23.103",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "TD/RD: E 1.032、YS 1.049、UTS 1.007；DD/RD: 1.002/0.996/0.999",
      "reference": "1.032/1.049/1.007；1.002/0.996/0.999",
      "recomputed": "1.0321/1.0492/1.0074；1.0018/0.9961/0.9993",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "TD vs RD 延伸率差 −1.43pp（uniform）/−0.97pp（total）",
      "reference": "−1.43 / −0.97 pp",
      "recomputed": "−1.425 / −0.967 pp",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "εp=0.02 真应力 RD/DD/TD/Biax = 915.9/909.3/949.1/971.8；Biax/RD 1.061，TD/RD 1.036",
      "reference": "915.9/909.3/949.1/971.8；1.061/1.036",
      "recomputed": "915.89/909.28/949.09/971.79；1.0610/1.0362",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "εp=0.05 真应力 1031.9/1028.3/1060.2/1073.4；Biax/RD 1.040，TD/RD 1.027",
      "reference": "1031.9/1028.3/1060.2/1073.4；1.040/1.027",
      "recomputed": "1031.88/1028.26/1060.23/1073.39；1.0402/1.0275",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "εp=0.10 真应力 1164.9/1162.2/1183.4/1212.3；Biax/RD 1.041，TD/RD 1.016",
      "reference": "1164.9/1162.2/1183.4/1212.3；1.041/1.016",
      "recomputed": "1164.86/1162.22/1183.44/1212.30；1.0407/1.0159",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "阶段 1 工程列缺失 RD/DD/TD = 4/0/16，块长 643/647/631；行数 647×14",
      "reference": "4/0/16；643/647/631；647 行",
      "recomputed": "缺失 4/0/16；块长 643/647/631；647 行×14 列",
      "status": "matched",
      "source": "pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "r 窗口(0.05–0.15)均值 r_RD 0.751/0.904/0.861/1.068；n=51/51/50/21；全块 79/78/72/71",
      "reference": "0.751/0.904/0.861/1.068；51/51/50/21；79/78/72/71",
      "recomputed": "0.7515/0.9042/0.8614/1.0684；51/51/50/21；79/78/72/71",
      "status": "matched",
      "source": "pack/stages/2/public/data/lankford_r.csv"
    },
    {
      "claim": "r 全块范围 RD 0.657–0.826、DD 0.777–0.924、TD 0.693–0.873、Biaxial 1.042–1.102",
      "reference": "0.657–0.826 / 0.777–0.924 / 0.693–0.873 / 1.042–1.102",
      "recomputed": "0.6574–0.8264 / 0.7771–0.9235 / 0.6931–0.8728 / 1.0415–1.1017",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/lankford_r.csv"
    },
    {
      "claim": "r̄ = 0.855，Δr = −0.098",
      "reference": "0.855 / −0.098",
      "recomputed": "0.8553 / −0.0978",
      "status": "matched",
      "source": "pack/stages/2/public/data/lankford_r.csv"
    },
    {
      "claim": "误差列 mean|Low−Upp| 窗口 0.0003/0.0040/0.0000/0.0103；全块 0.0046/0.0044/0.0000/0.0046；Low>Upp 全块 16/60/0/18，窗口 0/37/0/0",
      "reference": "0.0003/0.0040/0.0000/0.0103；0.0046/0.0044/0.0000/0.0046；16/60/0/18；0/37/0/0",
      "recomputed": "0.000306/0.003999/0/0.010333；0.004627/0.004392/0/0.004583；16/60/0/18；0/37/0/0",
      "status": "matched",
      "source": "pack/stages/2/public/data/lankford_r.csv"
    },
    {
      "claim": "r 块应变与阶段 1 真塑性应变配对数 79/78/72/71，完全相等数全 0",
      "reference": "79/78/72/71；0/0/0/0",
      "recomputed": "79/78/72/71；0/0/0/0",
      "status": "matched",
      "source": "pack/stages/2/public/data/lankford_r.csv; pack/stages/1/public/data/uniaxial_biaxial_flow.csv"
    },
    {
      "claim": "Hill48 预测 σ_biax/σ_RD=0.967、σ_TD/σ_RD=1.039；低估双轴 7.0–8.8%",
      "reference": "0.967 / 1.039 / −7.0%…−8.8%",
      "recomputed": "0.9672 / 1.0386 / −7.00%…−8.84%",
      "status": "matched",
      "source": "pack/stages/2/public/data/lankford_r.csv"
    },
    {
      "claim": "阶段 3 行数 694×30；15 条件 n=354/384/339、473/694/663、503/542/526、497/481/479、451/447/450",
      "reference": "694 行；各 n 同上",
      "recomputed": "694 行×30 列；各 n 完全相同",
      "status": "matched",
      "source": "pack/stages/3/public/data/fracture_force_displacement.csv"
    },
    {
      "claim": "Fmax 15 条件（如 SH RD 3.56、CHD6 TD 9.85、NDBR25 RD 9.11、NDBR10 TD 9.51、NDBR6 TD 9.82 kN）",
      "reference": "3.56…10.96 表中值",
      "recomputed": "3.56/3.46/3.55；9.79/9.80/9.85；9.11/9.06/9.26；9.37/9.37/9.51；9.52/9.64/9.82",
      "status": "matched",
      "source": "pack/stages/3/public/data/fracture_force_displacement.csv"
    },
    {
      "claim": "d@Fmax 与 d_end 15 条件（如 CHD6 TD 0.88/1.24、NDBR25 RD 1.53/2.32、NDBR6 TD 0.84/1.24 mm）",
      "reference": "表中值",
      "recomputed": "全部一致（0.88/1.24、1.53/2.32、0.84/1.24 等）",
      "status": "matched",
      "source": "pack/stages/3/public/data/fracture_force_displacement.csv"
    },
    {
      "claim": "梯形积分功 15 条件（SH 5.87/5.54/5.61；CHD6 12.31/11.89/11.06；NDBR25 19.39/19.28/18.02；NDBR10 14.73/14.46/13.20；NDBR6 12.42/11.82/10.96 J）",
      "reference": "表中值",
      "recomputed": "5.87/5.54/5.61；12.31/11.89/11.06；19.39/19.28/18.02；14.73/14.46/13.20；12.42/11.82/10.96 J",
      "status": "matched",
      "source": "pack/stages/3/public/data/fracture_force_displacement.csv"
    },
    {
      "claim": "TD/RD 功比 0.956/0.898/0.929/0.896/0.882；d_end 0.960/0.884/0.915/0.884/0.858；DD/RD 0.944/0.965/0.994/0.982/0.952",
      "reference": "同上",
      "recomputed": "0.9556/0.8983/0.9294/0.8961/0.8824；0.9603/0.8837/0.9148/0.8836/0.8579；0.9437/0.9653/0.9941/0.9817/0.9516",
      "status": "matched",
      "source": "pack/stages/3/public/data/fracture_force_displacement.csv"
    },
    {
      "claim": "RD 功几何排序 NDBR25 19.39 > NDBR10 14.73 > NDBR6 12.42 > CHD6 12.31 > SH 5.87 J",
      "reference": "同序",
      "recomputed": "19.39 > 14.73 > 12.42 > 12.31 > 5.87",
      "status": "matched",
      "source": "pack/stages/3/public/data/fracture_force_displacement.csv"
    },
    {
      "claim": "13/15 条曲线位移回退 ≤0.00186 mm；排序 vs 原序积分功差 <0.001 J",
      "reference": "13/15，≤0.0019 mm，差 <0.001 J",
      "recomputed": "13/15，max 0.00186 mm，max diff 0.00011 J",
      "status": "matched",
      "source": "pack/stages/3/public/data/fracture_force_displacement.csv"
    },
    {
      "claim": "原始 30 列文件中含重复 4 个 True_Pl_Strain 表头、r 块删除 4 个全空行、source_data SHA256",
      "reference": "provenance 描述",
      "recomputed": "unchecked（pack 未含 source_data/ 原始文件与 SHA256SUMS）",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "仅依据 pack/ 内公开 CSV 复算；pack 未包含 source_data/ 原始 30 列文件、evidence/ 下复算与审计脚本、reference_output.txt 及 task.json，故 provenance 中的 SHA256、原始列结构、删除全空行操作与 not_for_upload 字段无法独立核验；未联网访问 Zenodo/论文 DOI 核对元数据与许可，仅依据 provenance.md 记录；E 采用 0.02–0.2% 普通最小二乘拟合（与参考答案方法一致，但题面未指明 OLS 或端点斜率，属方法口径约定）；r 窗口按 0.05≤ε≤0.15 含端点处理，复现出参考答案的窗口点数，确认口径一致；未对曲线做重复点/异常值剔除等进一步清洗；单位换算假定 CSV 列头单位无误（kN、mm、MPa、%/−）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-acd2803c8648099dc506181c1e6e67dfb03aa04f42b627816dbf00128b27c38a`
- 科研协作设计专家：`local-d9451dca76a240ca7e89e5d97ee704d085635d7cdfd8c99a6f918649fdccf10d`
- 证据审计专家：`local-cc31cbf96047a759f46a8225d4ab24343a139365648c4c9009c56b150b69826a`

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
