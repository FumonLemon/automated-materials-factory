# 题包评审报告：al2618_repeatability / 20261231-2132-al2618_repeatability-r4

- 轮次：r4 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T21:33:30+08:00 · 完成：2026-12-31T21:33:30+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 数据、单位、统计判据与参考答案的数值均可逐项复算复现，科学假设与限制表述没有严重错误；仅有题干过度提示、判定 A 未考虑试样间方差、阶段 2 假设未明确收尾及测量条件记录不全等次要问题。 |
| 科研协作设计专家 | 85.0 | pass | 三阶段从块内重复性描述到方差/取整假设再到阈值判定与所需重复次数，验收可数值化检查、数据小且可脚本化；主要瑕疵是判定A的1 HBW与2 HBW门槛冗余导致个别相邻对结论两义，以及evidence/产物路径未在题面声明。 |
| 证据审计专家 | 96.25 | pass | 参考答案全部关键数值、行号引用、34 组 sd 范围、判定 A/B 逐对结论与 n 估算，均已被独立脚本精确复现，数据完整性检查无异常；仅缺参考文本内的来源与许可显式声明和一处 sd 区间措辞小瑕。 |

- **总分：89.58 / 100**（三角色等权平均，最低角色 85.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 问题本质是硬度测量学（计量学）问题：在 EN AW-2618A 过时效序列中，单次 HBW 读数能否区分 1–2 HBW 的相邻时效时间点差异，以及重复性范围（sd≈0–1.41 HBW）如何受 n=5 和取整限制。问题真实、可证伪，不依赖假设检验也能给出数值判据。包中也没有明显的材料学错误：T61 是峰值时效态，后续在 160–190°C 的时效演化为过时效软化；T61（140.0 HBW）与 HP-160-10m（139.6 HBW）相差 0.4 HBW，未据此判定软化，这一处理是谨慎的。唯一的不足是阶段 2 的假设（“测量标准差是否随时间/软化程度变化”）在参考答案中没有给出明确判定结论（是否随软化程度系统变化），只给出了 sd 范围与取整说明。 | pack/stages/2/goal.md#检验"测量标准差是否随时间/软化程度变化"; pack/private/reference.md#第5、6、15行; pack/stages/1/public/data/individual_T61.csv#第2–6行 |
| 量纲、单位与条件 | 25 | 3 | 量纲和单位都自洽：HBW 2.5/62.5 对应 D=2.5 mm、F=62.5 kgf≈612.9 N（62.5×9.80665=612.9 N，0.102 系数），用 dmean_mm 复算 T61（d≈0.747 mm → 约 139–140 HBW）与 0.102×2F/(πD(D−√(D²−d²))) 一致；压痕比 d/D≈0.30–0.35 落在 ASTM E10 的 0.24–0.6 有效区间；时间单位（h，10m=0.1667 h）、温度（160/180/190°C）、std/极差/标准误（sd/√n，1.414/√2=1.00）均正确。条件描述上的缺口是：只写“保载时间按 ASTM E10”，未给出实际保载秒数；也没有记录试验温度（室温）、试样厚度（task.md 已说明缺失）和表面制备，因此条件完整度只能算“基本完整”。 | pack/task.md#第3行; pack/provenance.md#第7行; pack/stages/3/public/quality_spec.md#第8、12行; pack/stages/1/public/data/individual_short.csv#第72–86行（190°C 小数硬度） |
| 对照与可比性 | 25 | 3 | 试样状态和指标定义清楚：同一 specimen_id 的 5 行是同一试样上的 5 个压痕，标准差只代表块内重复性（组织不均匀性加测量误差，且无法拆分），T61 用的温度/时间字段为 #N/A，表明它不是时效条件；每个条件都有 n=5，均值、sd、极差的定义一致，取整条件（160/180 全部、190 的 100 h 及以后为整数 HBW，190 的 10m/1/24 h 与 25000 h 保留小数）已在阶段 2 和参考答案中显式标注，跨温度比较离散度时要求说明量化下限。主要可比性短板是：判定 A 比较相邻时间点时，两边来自不同试样，却只用块内 sd 当作阈值（3×sd_pool），忽略试样间方差会让“可区分”偏乐观；参考答案只在这项表述和局限里提到“缺少试样间/操作员间方差”，没有在每一对判定下提示这一点。另外 T61 与 HP-* 是否同批次/同制样未记录（已声明），T61 与 HP-160-10m 的 0.4 HBW 差异也确实无法区分。 | pack/task.md#第3行; pack/private/reference.md#第5、11、14、15行; pack/stages/3/public/quality_spec.md#第8行; pack/stages/1/public/data/individual_T61.csv#第2行（#N/A） |
| 数据与结论一致性 | 25 | 4 | 逐项复算后，参考答案中的数值与公开 CSV 完全对应：T61 均值 140.0、sd 1.2247（引用 1.22）、极差 3；HP-160-10m 均值 139.6；34 个 HP 条件 sd 范围 0–1.414（最大 HP-190-100，最小 0 共 HP-180-10m/HP-160-8800/HP-180-5000 三个条件）；HP-190-25000 的 sd 为 0.261；1000 h 均值 125.6/114.8/113.4，差值 10.8/12.2/1.4；25000 h 的 160 vs 190 差 11.56；早期 18 对中 9 对满足，平台区逐对结论（含 160°C 100→250 h 的 3.0 < 3×1.0247≈3.07、180°C 1.1→24 h 的 2.2 < 3×0.7416≈2.22 这两个临界对）全部复算成立；行号引用（short 第 32–36/67–71/87–91/102–106 行，long 第 12–16/22–26/32–36/62–66 行，T61 第 2–6 行）也准确。结论没有外推：明确限制为块内 repeatability，并说明取整造成的量化问题，以及需分层估计总方差后再放大 n。只有措辞不够严谨：“量化下限约 0.3–0.5 HBW”中，由 1 HBW 取整得到的理论量化标准差 1/√12≈0.29 HBW，而观测到的 0.447/0.548 还包含取整之外的分量；“取整截断”用词不准确，取整带来的是量化误差，并不是系统性截断。要点表述略粗糙，但没有编造，也没有夸大外推。 | pack/private/reference.md#第5–14行; pack/stages/1/public/data/individual_short.csv#第2–8、17–36、87–106行; pack/stages/2/public/data/individual_long.csv#第12–16、22–26、62–66行; pack/stages/3/public/quality_spec.md#第8、12行 |

关键问题：
- [minor] task.md 直接把本应由解题者推导的局限和结论（“sd 只代表块内重复性、不能外推为试样间/操作员间”、“组织不均匀性与测量误差无法拆分”、“T61 与 HP-* 是否同批次未记录”、“未记录试样厚度”）写进了题干，而这正是 acceptance 第 6 条要求报告给出的内容，削弱了题目的区分度。（证据：pack/task.md#第3行 vs pack/acceptance.md#第6行 / pack/private/reference.md#第15行；建议：题干只给数据说明（HBW 2.5/62.5、n=5 同 specimen_id、缺少的字段清单），把“这些限制意味着什么”留给报告自行论证。）
- [minor] 判定 A 用“不同试样、各 5 个压痕”的块内 sd 作 3×sd_pool 阈值，却没有考虑试样间方差；这对“相邻时间点可区分”的结论方向是偏乐观的。参考答案仅在一处笼统提到缺少试样间方差，没有逐对标注。（证据：pack/private/reference.md#第11、14、15行；pack/stages/3/public/quality_spec.md#第8行；建议：在判定 A 每组结论后加一句说明：“比较对象为不同试样，本阈值仅用块内方差，结论偏乐观；若试样间方差非零，应改用合并的总方差”，并在 quality_spec.md 中显式写明这一点。）
- [minor] 阶段 2 的假设“测量标准差是否随时间/软化程度变化”没有明确的判定结论（只给了 sd 范围与取整说明），且“sd<0.5 应视为受取整截断”表述不严谨（1 HBW 取整的理论量化标准差约 0.29 HBW；取整带来量化误差，不是向下截断）。（证据：pack/stages/2/goal.md#第1行；pack/private/reference.md#第6行；建议：补一句 sd 与时间/软化程度的趋势结论（例如没有显著变化，或 sd 峰值出现在 190°C/100 h），并把措辞改为“1 HBW 取整的量化噪声 sd≈0.29 HBW，n=5 时观测 sd<0.5 不可信，仅作下限参考”。）
- [minor] 硬度测量条件不完整：只写“保载时间按 ASTM E10”，没有给出实际保载秒数，也没有记录试验温度与表面制备。（证据：pack/task.md#第3行；pack/provenance.md#第7行；建议：在 task.md 中补充“保载时间未在原始表中记录（ASTM E10 通常为 10–15 s）”，并注明试验温度未记录。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 三阶段主线是描述统计（阶段1）→方差结构/取整假设（阶段2）→判定门槛与重复次数决策（阶段3），交付物形态逐段变化（证据表 → sd 随时间/取整行为 → 逐对判定A/B + n估计），不是换参重算。但阶段3不新增测量数据，只加一份判定规范；它重新枚举的仍是阶段2已问过的“平台附近小差异是否显著”，递进更多是把开放假设形式化成阈值规则。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/3/public/README_stage3.md |
| 新证据能改变下一步 | 25 | 3 | 阶段1→2有效性强：数据里埋了异常——160/180°C全为整数而190°C的10m/1/24 h与25000 h保留小数，长期出现3个sd=0条件（HP-180-10m、HP-160-8800、HP-180-5000），会促使研究者质疑sd真实性与跨温度可比性，阶段2明确要求检验sd是否随时间/软化变化。阶段2→3新资料是判定规范而非证据，但确实改变结论：引入/Δ/>2 HBW且/Δ/>3×sd_pool后，160°C 100→250 h（3.0 vs 3.07）、180°C 1.1→24 h（2.2 vs 2.22）翻转到临界，sd=0条件把sd_pool压到约0.3–0.4，导致180°C 5000→8800 h（2.6）出现“伪可区分”，即规则引入会纠偏阶段2的宽松结论；但它不提供新的测量事实可供追问。 | pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/stages/2/goal.md; pack/stages/3/public/quality_spec.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 数据量很小（34个HP条件+T61，各5行，纯CSV无缺列，另提供d1/d2/dmean可反算硬度），合并方差公式、3×sd_pool、2 HBW/1 HBW门槛、标准误≤1 HBW的n目标都写在quality_spec.md，一段Python即可在数轮内产出证据表、逐对判定与n估计。轻微摩擦是需脚本化枚举31个相邻对，以及time_h格式不一（0.1667与1.1），不构成阻断。 | pack/stages/3/public/quality_spec.md; pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/stages/1/public/data/individual_T61.csv |
| 验收条件可检查性 | 20 | 4 | 六条验收都落到可检查产物与数值：report.md存在并引用三份CSV与行级specimen_id；evidence/需含每条件n/均值/样本sd/极差CSV及可重生成脚本；要求给出sd最小–最大范围（参考0.00–1.41，最大HP-190-100，含3个sd=0条件）与取整量化下限；要求至少一个Δ与sd的倍数关系（1000 h处160–180差10.8 HBW≈18–27×sd）及“单次测量能否区分1–2 HBW”的显式结论；要求声明sd_pool公式、逐项判定A/B、n估计、T61与HP-160-10m基准（0.4 HBW）、来源许可与块内重复性局限。这些与reference.md数值一致。唯一瑕疵是acceptance使用evidence/路径，但可见指令文件里未出现该路径。 | pack/acceptance.md; pack/private/reference.md; pack/stages/1/goal.md; pack/stages/3/public/README_stage3.md |
| 题目区分度 | 15 | 3 | 题目角度明确且不常见：把同一Zenodo时效硬度数据的5次压痕读数定位为块内重复性，把1 HBW取整当作量化下限处理离散度比较，再用阈值规则做逐对质控判定与所需重复次数n的设计，明显不同于“拟合时效曲线/给出硬度-时间关系”的常规题。风险在于底层数据与判定仍是在34个条件的均值/sd上做算术，若同批题包也用同一组HP条件，区分度主要靠“重复性+判定门槛”叙事而非数据结构。 | pack/task.md; pack/provenance.md; pack/stages/3/public/quality_spec.md; pack/private/reference.md |

关键问题：
- [major] quality_spec.md对判定A的口径前后不一致：开头定义是“同一温度相邻时间点的硬度差是否超过1 HBW且超过测量波动”，但通用规则要求“|Δ| > 3×sd_pool 且 |Δ| > 2 HBW 时判为可区分（判定A还需同时满足其1 HBW的工艺窗口门槛）”，使1 HBW门槛被2 HBW条件完全吸收。两种读法在若干对上结论相反：180°C 2500→5000 h（Δ=1.8，3×sd_pool≈0.95）与190°C 2500→5000 h（Δ=1.4，3×sd_pool≈1.34）按1 HBW读法可区分，按2 HBW读法不可区分。（证据：pack/stages/3/public/quality_spec.md 第5行与第8行；pack/private/reference.md 第10行“判定 A 另需 Δ>1 HBW”；建议：统一判定A门槛表述：删除冗余的1 HBW门槛，或在quality_spec中明确写“判定A可区分条件为 |Δ|>3×sd_pool 且 |Δ|>2 HBW；1 HBW仅为工艺窗口记录阈值、不参与可区分判定”，并在reference中对应删除“另需 Δ>1”。）
- [minor] 验收强制检查evidence/目录与submission/report.md，但evidence/路径只在acceptance.md出现，task.md与阶段1/2 goal只说“写入报告与证据表”，未指定输出位置；README_stage3.md只提到submission/report.md。按阶段目标行事的agent可能把证据表写进报告内或别处而被验收判缺失。（证据：pack/acceptance.md 第2行；pack/stages/1/goal.md；pack/stages/2/goal.md；pack/stages/3/public/README_stage3.md 第3行；建议：在task.md或stages/1/goal.md中显式写明产物路径（submission/report.md、evidence/*.csv、可运行脚本入口），与acceptance.md对齐。）
- [minor] 阶段3不新增测量数据，导致验证与决策阶段在信息上并不晚于阶段2：任何在阶段2已算完均值/sd的agent都能直接套规则得到判定A/B，验证阶段缺少新证据去检验或推翻阶段2结论，三阶段证据强度分布偏斜。（证据：pack/stages/3/goal.md（“本阶段新增 quality_spec.md…不新增原始测量数据”）；pack/stages/3/public/README_stage3.md；建议：给阶段3补一条会改变结论的证据入口，例如另一批/另一试验室或另一个specimen的个体读数，或已知压痕直径重算（可由dmean_mm反算硬度以规避190°C取整歧义），让阶段3必须用新信息修正阶段2的sd结论。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用独立脚本从三份公开 CSV 重算，参考答案中的关键数值全部精确复现：T61 均值 140.000、sd 1.2247、极差 3；HP-160-10m 均值 139.600（差 0.400）；HP 条件共 34 个（21 个来自 short，13 个来自 long）且均 n=5；sd 范围 0.000–1.414，最大为 HP-190-100，最小为 0，共 3 组；HP-190-25000 的 sd 为 0.2608；1000 h 时三个温度均值分别为 125.6、114.8、113.4 HBW，差分别为 10.8、12.2、1.4 HBW；25000 h 时 160°C 与 190°C 的均值为 110.8 与 99.24 HBW，差 11.56 HBW；判定 A 的早期下降段 18 对中有 9 对满足，逐对通过或不通过的结果（含 160°C 100→250 h 的 Δ=3.00 对 3sd=3.074，以及 180°C 1.1→24 h 的 Δ=2.20 对 3sd=2.225）与我的重算结果一致；过渡区及平台区逐对结论也一致（其中 160°C 8800→15000 h 的 Δ=1.8 虽然大于 3sd=1.775，但不满足“大于 2 HBW”的门槛，参考答案判为不满足是正确的）；判定 B 的三对结论成立；标准差倍数为 10.8/0.4–0.6=18–27 倍，12.2/0.4–0.6=20.3–30.5 倍；n=2 时标准误 1.000 HBW，n=3 时 0.816 HBW。 | audit/verify_reference.py; pack/stages/1/public/data/individual_T61.csv; pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/stages/3/public/quality_spec.md; pack/private/reference.md |
| 引用可追溯 | 25 | 4 | 我逐条比对了参考答案中的行号引用，全部命中：T61 与 HP-160-10m 的引用为第 2–6 行；HP-190-100 为 individual_short.csv 第 87–91 行；HP-160-8800 为 individual_long.csv 第 12–16 行；HP-180-5000 为 individual_long.csv 第 32–36 行；HP-180-10m 为 individual_short.csv 第 37–41 行；HP-190-25000 为 individual_long.csv 第 62–66 行；1000 h 时三个温度的组分别对应 individual_short.csv 的第 32–36、67–71、102–106 行；25000 h 时 160°C 的组为 individual_long.csv 第 22–26 行。上述引用都能定位到具体的 specimen_id 与温度/时间条件。 | audit/verify_reference.py; pack/stages/1/public/data/individual_short.csv:87-91; pack/stages/2/public/data/individual_long.csv:12-16; pack/stages/2/public/data/individual_long.csv:22-26; pack/stages/2/public/data/individual_long.csv:62-66 |
| 数据完整性 | 20 | 4 | 完整性检查通过：175 个数据行，共 35 个条件，分属 individual_T61.csv 1 组、individual_short.csv 21 组、individual_long.csv 13 组，每组 n=5；没有缺测单元格；同一 specimen_id 只对应一个 (temperature, time)；mean_hardness_hbw 列与逐行重算的均值一致（容差 0.06）；dmean_mm 与 (d1+d2)/2 的偏差最大为 5e-6，属于 5 位小数取整；由直径按 HBW 2.5/62.5 公式重算的硬度与 hardness_hbw 的最大偏差为 0.573 HBW，与 provenance 中“<0.6 HBW”的说法一致；参考答案已说明 160/180°C 硬度取整到 1 HBW（实测这两个温度的所有组都只有整数），以及 190°C 部分组保留小数（实测 HP-190-10m、HP-190-1、HP-190-24 为 13–14 位小数，HP-190-25000 为 1 位小数，其余 190°C 组为整数，合计 30/34 组为整数）。组内存在 14 条重复的压痕读数（d1、d2 与硬度取值都完全相同，例如 HP-160-500 中 0.77483 重复出现），这些属于原始数据的真实取值，不会影响均值或标准差。 | audit/verify_integrity.py; pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/provenance.md; pack/private/reference.md |
| 来源与许可 | 15 | 3 | 题包 provenance 信息完备：Zenodo record 6787085（v1）、DOI 10.5281/zenodo.6787085 与记录页链接、许可 CC-BY-4.0（已通过 Zenodo API 校验 license.id）、相关论文 Data in Brief 46 (2023) 108830 的 DOI，以及从 xlsx 派生 CSV 的筛选与权威硬度说明；引用要求也明确（必须注明来源与许可，且不得声称为原创）。但参考答案正文没有重现任何来源/许可/署名语句，仅依赖题包 provenance，因此与 acceptance 第 6 条“报告需包含数据来源与 CC-BY-4.0”相比，参考答案示例本身缺少这一部分，一处小扣分。 | pack/provenance.md; pack/acceptance.md; pack/private/reference.md |
| 不确定性与局限 | 10 | 4 | 参考答案主动说明了多个局限：每个条件只有 n=5，标准差估计本身不确定；缺少测量位置、操作员和试样间的方差分量；试样内（块内）标准差混合了组织不均匀性与测量误差，无法拆分；T61 与 HP-* 是否同批次、同制样在原始数据中未记录；160/180°C 与部分 190°C 条件的硬度取整到 1 HBW 造成量化下限，使低 sd（尤其为 0）不可跨温度比较。参考答案还把 160°C 100→250 h 与 180°C 1.1→24 h 标为临界对（Δ 与 3sd_pool 只差约 2%–7%），并给出补测建议；明确提醒 n 的估计仅基于块内重复性，如果需要纳入试样间或操作员间方差，就必须先分层估计总方差再放大 n；也明确“需重复测量或明确判定门槛”，没有粉饰不确定度。 | audit/verify_reference.py; pack/private/reference.md; pack/task.md; pack/stages/3/public/quality_spec.md |

关键问题：
- [minor] 参考答案未包含来源与许可的显式表述：正文未出现 Zenodo 6787085、DOI 10.5281/zenodo.6787085、CC-BY-4.0 或署名要求，这些信息只存在于 pack/provenance.md，而 acceptance 第 6 条要求报告必须写明数据来源与许可。（证据：pack/provenance.md 第 3–8 行；pack/acceptance.md 第 6 行；pack/private/reference.md 全文无 DOI/许可字符串；建议：在参考答案中增加一句来源声明：数据来自 Zenodo record 6787085（DOI 10.5281/zenodo.6787085），许可为 CC-BY-4.0，派生自 Brinell_hardness_ENAW2618A.xlsx 的 Individual values 工作表；并提示报告不得声称为原创。）
- [minor] 参考答案第 9 行把组内 sd 写成“约 0.3–1.4 HBW”，但实际 34 组中有 3 组的 sd 恰为 0，另有 HP-190-25000 的 sd 为 0.261；虽然第 6 行已给出 0.00–1.41 的完整范围并解释这是取整截断的下限，第 9 行的表述与此略有出入。（证据：audit/verify_reference.py 输出的 HP sd range：max sd=HP-190-100 1.414214；zero-sd groups=['HP-160-8800','HP-180-10m','HP-180-5000']；HP-190-25000 sd=0.2608；建议：把第 9 行改为“组内 sd 为 0–1.41 HBW（典型 0.3–0.6 HBW，低值受 1 HBW 取整截断）”，与第 6 行的量化说明保持一致。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "T61 均值 140.0 HBW、sd 1.22、极差 3，位于 individual_T61.csv 第 2–6 行",
      "reference": "140.0 / 1.22 / 3",
      "recomputed": "140.0000 / 1.2247 / 3，行 2–6",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_T61.csv"
    },
    {
      "claim": "HP-160-10m 均值 139.6 HBW，相对 T61 差约 0.4 HBW",
      "reference": "139.6 / 0.4",
      "recomputed": "139.6000 / 0.400",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "34 个 HP 条件 = individual_short.csv 中 21 个 + individual_long.csv 中 13 个，各组 n=5",
      "reference": "34 (21+13), n=5",
      "recomputed": "34 (21+13)，每组 n=5，共 175 行",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "HP sd 范围为 0.00–1.41，最大 HP-190-100=1.414（individual_short.csv 第 87–91 行）",
      "reference": "0.00–1.41, max 1.414",
      "recomputed": "0.000000–1.414214，最大组 HP-190-100，行 87–91",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv:87-91"
    },
    {
      "claim": "3 个条件的 sd=0：HP-180-10m、HP-160-8800、HP-180-5000（后两者在 individual_long.csv 第 12–16、32–36 行）",
      "reference": "3 组 sd=0",
      "recomputed": "3 组 sd=0：HP-160-8800(long 12–16)、HP-180-5000(long 32–36)、HP-180-10m(short 37–41)",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv:12-16,32-36"
    },
    {
      "claim": "HP-190-25000 sd=0.261，位于 individual_long.csv 第 62–66 行",
      "reference": "0.261",
      "recomputed": "0.2608，行 62–66",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv:62-66"
    },
    {
      "claim": "1000 h 时 160/180/190°C 均值分别为 125.6/114.8/113.4 HBW（individual_short.csv 第 32–36、67–71、102–106 行）",
      "reference": "125.6 / 114.8 / 113.4",
      "recomputed": "125.600 / 114.800 / 113.400，行号一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv:32-36,67-71,102-106"
    },
    {
      "claim": "160–180 差 10.8 HBW（18–27 倍 sd）；160–190 差 12.2 HBW（20–31 倍 sd）",
      "reference": "10.8 / 18–27×，12.2 / 20–31×",
      "recomputed": "10.80（sd 0.4–0.6 时 18.0–27.0 倍）；12.20（20.3–30.5 倍）",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "180–190 差 1.4 HBW，与测量波动同量级、不可区分；判定 B 不成立",
      "reference": "1.4, 不成立",
      "recomputed": "1.40 < 5 HBW 且 < 3×sd_pool=1.505",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "25000 h 时 160°C 为 110.8 HBW、190°C 为 99.24 HBW，相差约 11.6 HBW（individual_long.csv 第 22–26、62–66 行）",
      "reference": "110.8 / 99.24 / 11.6",
      "recomputed": "110.800 / 99.240 / 11.560，行号一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv:22-26,62-66"
    },
    {
      "claim": "早期下降段（t≤1000 h）18 对中有 9 对满足判定 A；160°C 3/6、180°C 3/6、190°C 3/6",
      "reference": "9/18（3/6+3/6+3/6）",
      "recomputed": "9/18，三个温度各 3/6，逐对名称一致",
      "status": "matched",
      "source": "pack/stages/3/public/quality_spec.md; pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "临界对：160°C 100→250 h 的 Δ=3.0 对 3×sd_pool≈3.07；180°C 1.1→24 h 的 Δ=2.2 对 3×sd_pool≈2.22",
      "reference": "3.0 vs 3.07；2.2 vs 2.22",
      "recomputed": "Δ=3.00、3sd=3.074；Δ=2.20、3sd=2.225（均为不满足）",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "过渡/平台区逐对：160°C 1000→2500 满足（8.6）、2500→5000 满足（3.0, 3sd≈2.12）、5000→8800(1.0)/8800→15000(1.8)/15000→25000(0.4) 不满足；180°C 1000→2500 满足（3.0）、2500→5000（1.8）不满足、5000→8800（2.6）满足；190°C 1000→2500（3.2）、5000→8800（2.6）、8800→15000（2.6）、15000→25000（4.36）满足，2500→5000（1.4）不满足",
      "reference": "与逐对结论一致",
      "recomputed": "逐对判定完全相同（160 8800→15000 Δ=1.8 < 2 HBW 门槛，故不满足）",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv; pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "sd 最大 1.414 HBW 时 n=2 的标准误为 1.000 HBW（刚好达标），n≥3 时约 0.82 HBW",
      "reference": "n=2 → 1.000；n=3 → ≈0.82",
      "recomputed": "1.414214/√2=1.0000；/√3=0.8165",
      "status": "matched",
      "source": "audit/verify_reference.py"
    },
    {
      "claim": "160/180°C 硬度取整到 1 HBW，190°C 部分条件保留小数",
      "reference": "160/180 取整；190 部分保留小数",
      "recomputed": "160/180 全部为整数；190 仅 HP-190-10m/1/24（13–14 位小数）与 HP-190-25000（1 位小数）保留小数，其余为整数；34 组中 30 组为整数",
      "status": "matched",
      "source": "audit/verify_integrity.py"
    },
    {
      "claim": "hardness_hbw 与由直径按 HBW 2.5/62.5 公式重算的硬度偏差 <0.6 HBW",
      "reference": "<0.6 HBW（provenance）",
      "recomputed": "最大偏差 0.573 HBW，无 >0.6 的行",
      "status": "matched",
      "source": "pack/provenance.md; audit/verify_integrity.py"
    },
    {
      "claim": "mean_hardness_hbw 列等于逐行均值，且同一 specimen_id 只对应一个温度/时间条件",
      "reference": "隐含前提",
      "recomputed": "0 处不一致；0 个 specimen_id 对应多个条件",
      "status": "matched",
      "source": "audit/verify_integrity.py"
    },
    {
      "claim": "Zezenodo 6787085 / DOI / CC-BY-4.0 / 相关论文 DOI",
      "reference": "provenance 有、参考答案正文无",
      "recomputed": "pack/provenance.md 已明确（v1、DOI 10.5281/zenodo.6787085、CC-BY-4.0、dib DOI 10.1016/j.dib.2022.108830）；reference.md 未包含任何来源/许可字符串",
      "status": "mismatch",
      "source": "pack/provenance.md; pack/private/reference.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_integrity.py",
    "audit/role_score.py"
  ],
  "limitations": "本次审计只检查 pack/ 内的公开 CSV 与参考答案的一致性，未访问 Zenodo 原始 xlsx 或 API，因此来源/DOI/许可的“已核对”沿用 pack/provenance.md 的自述，未独立联网复验；对 quality_spec 判据的复算采用了与参考答案相同的 sd_pool 公式（(SS1+SS2)/(n1+n2-2)）和 |Δ|>max(2,3×sd_pool) 口径，未评估该判据本身的统计学合理性；取整量化下限 0.3–0.5 HBW 属于统计推断性表述，无法仅从 5 个读数直接验证；此外，参考值中 HP-190-15000 等行的直径小数位从 5 位变成 3 位，属于格式差异，我未视为数据缺陷。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-0439be2a88ef4e1e9d1ff29bfdc22791d5c10a65d9ea551ad9d7645758377f8e`
- 科研协作设计专家：`local-5211915edd0a52f1106ec6c808dc86edcb08ea787c1d52489b0f21e0426875b0`
- 证据审计专家：`local-7e8a8e889e4762444fbf15e5b0e199fcd0372e731b783e9aa69d14bb2e651d76`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
