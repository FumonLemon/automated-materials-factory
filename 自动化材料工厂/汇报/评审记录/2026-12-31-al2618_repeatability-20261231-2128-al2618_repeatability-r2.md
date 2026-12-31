# 题包评审报告：al2618_repeatability / 20261231-2128-al2618_repeatability-r2

- 轮次：r2 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T21:29:30+08:00 · 完成：2026-12-31T21:29:30+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包科学设定、标尺单位与对照设计均正确，参考答案关键数值与 CSV 逐条吻合且局限写得克制；仅存在判定 A 平台区笼统化、倍数关系未显式写出、n 估计未与方差来源关联三处minor问题，不影响通过。 |
| 科研协作设计专家 | 85.0 | pass | 三阶段可递进且数据与验收条件均可复算是合格题包，但阶段 3 判定 A 的门槛与判据同值使该环节退化为定义性比较，且阶段 3 无新证据，属需小幅修订而非阻断。 |
| 证据审计专家 | 83.75 | revise | 参考答案数值全部可从公开数据精确复现、引用行号逐一对应、来源与许可完整；但判定 A 的结论与逐对数据不符且缺少逐项依据，另有两处小遗漏，需修订后通过。 |

- **总分：87.5 / 100**（三角色等权平均，最低角色 83.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 问题本质是测量重复性与不确定度评估：对同一试样上 5 个压痕给出块内标准差，再判断时效硬度差是否超出测量波动；问题真实、可证伪，而且设定正确。参考答案明确区分块内重复性与试样间、操作员间重复性，并把 5 行数据同属一个 specimen_id 作为不可外推的前提；这是对数据结构的正确解读，没有把重复性误当成工艺差异。 | pack/task.md#L3; pack/stages/1/goal.md#L1; pack/private/reference.md#L5 |
| 量纲、单位与条件 | 25 | 4 | 硬度标尺标识完整：HBW 2.5/62.5，D=2.5 mm、F=62.5 kgf≈612.9 N，与 0.102 系数一致；温度单位为 °C，时间单位为 h（10m=0.1667 h 正确），压痕直径单位为 mm。160/180°C 硬度取整到 1 HBW 导致 sd 量化下限约为 0.3–0.5 HBW，这一重要条件已在题包中说明，且与均匀量化误差 1/√12≈0.29 和 n=5 的最小非零 sd≈0.45 吻合。缺失项（试样厚度、保载时间未记录，T61 的 #N/A 保留）都已显式声明。 | pack/task.md#L3; pack/provenance.md#L7; pack/private/reference.md#L6; pack/stages/1/public/data/individual_T61.csv#L2-L6 |
| 对照与可比性 | 25 | 4 | 对照设计清楚：T61 作为初始状态基准单独成表，温度/时间为 #N/A；HP 条件按温度×时间完整标注；比较点 1000 h 与 25000 h 在三温度下都有对应条件。跨条件比较的不可比因素（160/180 取整到 1 HBW、190°C 部分条件保留小数、n=5 块内、缺厚度和试样间方差）均明确点名；判定口径也限定为描述性判据，而非显著性检验。 | pack/task.md#L3; pack/stages/2/goal.md#L1; pack/stages/3/public/quality_spec.md#L8-L13; pack/private/reference.md#L6; pack/private/reference.md#L10 |
| 数据与结论一致性 | 25 | 3 | 关键数值全部与 CSV 核对一致：T61 均值 140.0、sd 1.22、极差 3；HP-160-10m 均值 139.6；34 个条件（21+13）sd 范围为 0–1.41，最大 HP-190-100 为 1.414，最小 0 见 HP-160-8800 与 HP-180-5000，HP-190-25000 为 0.261；1000 h 均值 125.6/114.8/113.4，温度差 10.8/12.2/1.4 HBW；25000 h 为 110.8/99.24 HBW。局限与外推边界写得克制。扣分点：判定 A 把“平台区不成立”笼统化，但 190°C 相邻段 HP-190-5000→8800 的差值为 106.2-108.8=-2.6 HBW，sd≈0.45，满足 /Δ/>3sd，且 /Δ/>2 HBW，判据实际成立（括号内“相邻差≤2 HBW”使其形式上自洽，但框架偏松）；另外，acceptance 要求的“差值与 sd 的倍数关系”只给了 10.8/12.2 与 0.4–0.6 HBW，未显式换算倍数（约 18–27×）。 | pack/private/reference.md#L5-L9; pack/stages/1/public/data/individual_short.csv#L87-L106; pack/stages/1/public/data/individual_T61.csv#L2-L6; pack/stages/2/public/data/individual_long.csv#L47-L56; pack/acceptance.md#L4 |

关键问题：
- [minor] 判定 A 的结论“平台区不成立”是对整段平台区的笼统结论，但数据中存在反例：190°C 下 HP-190-5000 均值 108.8 到 HP-190-8800 均值 106.2，差 2.6 HBW，组内 sd≈0.45，同时满足 |Δ|>3sd 与 |Δ|>2 HBW，按 quality_spec 应判为可区分（证据：pack/stages/2/public/data/individual_long.csv#L47-L56；pack/private/reference.md#L9；pack/stages/3/public/quality_spec.md#L8；建议：改为逐温度、逐相邻时间点列举判定 A 结果，或把结论限定为“平台区多数相邻差≤2 HBW，不满足 |Δ|>2 HBW 的绝对门槛；个别如 190 °C 5000→8800 h（2.6 HBW）满足判据，需单独标注”）
- [minor] acceptance 要求比较温度差与组内 sd 时给出倍数关系，参考答案只并列给出 10.8/12.2 HBW 与 sd 0.4–0.6 HBW，未显式计算倍数（证据：pack/acceptance.md#L4；pack/private/reference.md#L7；建议：补充“10.8/0.6≈18 倍、10.8/0.4≈27 倍，远大于 3×sd 门槛”一句）
- [minor] 标准误 sd/√n≤1 HBW 的 n 估计直接使用块内 sd；若加入试样间/操作员间方差，真实所需 n 会更大，参考答案虽在局限中提到了缺少试样间方差，但未把这一影响与 n 的估计关联（证据：pack/stages/3/public/quality_spec.md#L12-L13；pack/private/reference.md#L9-L10；建议：在 n 的估计处补一句“该 n 仅按块内重复性估计，含试样间/操作员间方差时需重新分层估计方差后放大 n”）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 阶段 1 用 ≤1000 h 短时数据做逐条件离散度与 T61 基准；阶段 2 补充 >1000 h 长时数据，把问题从“波动多大”推进到“sd 是否随时间/软化变化、平台区小差异是否显著”；阶段 3 引入质控判定规则，把描述性统计转为决策与所需重复次数。递进成立，但三个阶段的核心计算都是同一组 n/均值/sd/极差，阶段 3 甚至不引入新数据，只在同一份数据上换判据，存在一定“同题换口径”的痕迹。另外阶段 3 的判定 A 门槛（>2 HBW）与判据自带的 /Δ/>2 HBW 门槛重复，进一步压缩了第三阶段相对前两阶段的新增研究内容。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/3/public/quality_spec.md |
| 新证据能改变下一步 | 25 | 3 | 阶段 2 新增的长时数据确实能改变结论：长时条件出现 sd=0（如 HP-160-8800 五个读数均为 113、HP-190-25000 硬度只保留 0.1），显示 sd 的范围判断受记录精度影响，研究者需要回头修正阶段 1 的“sd 代表测量波动”的说法并加入量化下限讨论。阶段 3 的新增资料是判定规则而非新证据，只能让研究者把同一组均值差重新对照门槛，不能从数据层面触发新的假设或纠偏；且 180 与 190°C 在 1000 h 仅差约 1.4 HBW（pack/private/reference.md 第 7 行）这一不可区分点已在阶段 2 数据中可见，阶段 3 更多是收尾而非推进。整体属“部分推进、部分收尾”。 | pack/stages/2/goal.md; pack/stages/2/public/data/individual_long.csv; pack/stages/3/goal.md; pack/stages/3/public/README_stage3.md |
| 可交互完成性 | 20 | 4 | 数据量极小（individual_short.csv 105 行、individual_long.csv 65 行、individual_T61.csv 5 行），字段完整（specimen_id、温度、时间、d1/d2/dmean、hardness_hbw、mean_hardness_hbw），无需外部库即可用 pandas/csv 在数轮内完成分组统计、差值计算与判定。acceptance.md 要求的交付物是 report.md、evidence/ 下的 CSV 与可用 python3 运行的可复现脚本，全部可由公开数据一次读入完成，不存在工具或数据缺口。阶段 3 明确说明不新增原始数据、复用前两阶段 CSV，不制造额外的数据获取成本。 | pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/acceptance.md; pack/stages/3/public/README_stage3.md |
| 验收条件可检查性 | 20 | 4 | 六条验收条件逐条对应可验证产物：报告存在且引用三个 CSV 与具体 specimen_id/行级数值；evidence/ 需含 n、均值、样本标准差、极差的 CSV 与可运行入口（可重生成证据表）；给出全部 HP 条件 sd 的最小–最大范围并说明 160/180°C 整数化造成的量化下限（reference 给出 0.00–1.41 HBW，最大为 HP-190-100，可据此核对）；要求至少一个具体数值给出 Δ 与 sd 的倍数关系及“单次测量能否区分 1–2 HBW”的显式结论；按 quality_spec 给出判定 A/B 逐项结论与 n 估计（reference 得 n≥2）；要求 T61 与 HP-160-10m 基准比较、Zenodo 6787085/CC-BY-4.0 引用与 n=5 块内重复性等局限。数值与引用均可从公开 CSV 复算，未发现验收与参考答案矛盾。 | pack/acceptance.md; pack/private/reference.md; pack/stages/3/public/quality_spec.md; pack/provenance.md |
| 题目区分度 | 15 | 3 | 本题的落点是“测量重复性与质控决策”（组内 sd、量化下限、单次测量的分辨力、所需重复次数 n），而不是常见的“拟合时效曲线/预测硬度”类材料题，视角有明显辨识度；数据取自 Zenodo 6787085 的 Individual values 表并由 provenance.md 说明派生规则，引用链条清晰。扣分点在参考文件中带 HBW_PRIVATE_REF_MARKER_AL2 标记，提示同批可能存在同数据集（EN AW-2618A 布氏硬度）的其他变体题，若确实如此，则共享同一数据和同一统计量（组内 sd）会使区分度下降；仅凭当前题包无法核实差异度，只能判定为“视角独立但批量复用风险中等”。 | pack/task.md; pack/provenance.md; pack/private/reference.md; pack/stages/1/goal.md |

关键问题：
- [minor] 阶段 3 判定 A 的问法与判据重复使用 2 HBW 门槛，导致该项判定在 |Δ|≤2 时退化为循环定义（判定结论由定义直接得出，而非由测量波动数据支撑），削弱第三阶段作为“决策”环节的信息增量。（证据：pack/stages/3/public/quality_spec.md 第 5 行“判定 A：同一温度下相邻时间点的硬度差是否超过 2 HBW”，第 8 行判据“|Δ| > 3×sd 且 |Δ| > 2 HBW”；pack/private/reference.md 第 9 行“判定 A 在平台区（相邻差≤2 HBW）不成立”；建议：把判定 A 的门槛与判据门槛解耦（例如判定 A 门槛设为 1 HBW 或改为“是否超过测量分辨力”，判据保留 |Δ|>2 HBW 作为最小实用差），使结论真正依赖 sd 与重复次数，而不是靠门槛自比。）
- [minor] 阶段 3 不提供任何新数据，仅提供判定规则；作为三阶段递进的收尾它成立，但“新证据改变下一步”的强度偏弱，且 180 vs 190°C 不可区分这一关键结论在阶段 2 数据中已可看出。（证据：pack/stages/3/goal.md“本阶段新增 quality_spec.md（质量控制判定要求），不新增原始测量数据”；pack/stages/3/public/README_stage3.md 第 2 行；建议：在阶段 3 补一份外部质控规格或声称的工艺公差（如客户规范/标准允差数值表），或给出一个会改变判定方向的候选工艺窗口，使研究者必须据新约束修正结论。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我独立重算后，参考答案中的所有关键数值都精确复现：T61 均值 140.0、样本标准差 1.2247、极差 3（第 2–6 行）；HP-160-10m 均值 139.6、差值 0.4；HP 时效条件 21+13=34 个且每组 n=5；样本标准差范围 0.000–1.414；最大为 HP-190-100、1.414（第 87–91 行）；HP-190-25000 标准差 0.2608（第 62–66 行）；1000 h 时 160/180/190°C 均值 125.6/114.8/113.4、差值 10.8/12.2/1.4、组内样本标准差 0.548/0.447/0.548；25000 h 差值 11.56；n≥2 使 SE≤1（样本标准差 1.414 时 SE 恰为 1.000，属于临界）。但判定 A 的总体结论“平台区不成立、早期下降段成立”被数据部分否定：平台区（t≥5000 h）有 4 对相邻条件通过 3×样本标准差且/Δ/>2 HBW 判据（180°C 5000→8800：2.6；190°C 5000→8800：2.6；190°C 8800→15000：2.6；190°C 15000→25000：4.36），而早期段有 7 对不同时满足两项判据（如 160°C 100→250 h 的 Δ=3.0，但 3×样本标准差=3.42，不成立；180°C 1.1→24 h 的 Δ=2.2，但比值仅 2.46；190°C 10m→1 h 的 Δ=1.07）。加分项是数值完全可复现；扣分项是 A 的结论粗略且方向性偏错。 | pack/stages/1/public/data/individual_T61.csv:2-6; pack/stages/1/public/data/individual_short.csv:2-6; pack/stages/1/public/data/individual_short.csv:87-91; pack/stages/1/public/data/individual_short.csv:102-106; pack/stages/2/public/data/individual_long.csv:62-66; audit/verify_reference.py |
| 引用可追溯 | 25 | 3 | 抽查的 9 处文件与行号引用都精确对应到正确的 specimen_id 和条件：T61 第 2–6 行；HP-160-10m 第 2–6 行；HP-190-100 第 87–91 行；HP-160-8800 第 12–16 行；HP-180-5000 第 32–36 行；HP-190-25000 第 62–66 行；1000 h 三组第 32–36、67–71、102–106 行；160/25000 第 22–26 行。不足是：(1) 判定 A、B 的所有逐对比较没有给出具体行号或 specimen_id 对照；(2) 零样本标准差条件只举了 HP-160-8800、HP-180-5000，遗漏了 HP-180-10m（虽用“如”字，但仍是遗漏）；(3) 没有给出 1000 h 样本标准差 0.4–0.6 的具体出处行。 | pack/private/reference.md:5-9; pack/stages/2/public/data/individual_long.csv:12-16; pack/stages/2/public/data/individual_long.csv:32-36; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 重算确认了完整性与 provenance 一致：individual_T61.csv 有 5 行数据、individual_short.csv 有 105 行（21 组×5 行）、individual_long.csv 有 65 行（13 组×5 行），合计 34 个 HP 条件；每组 n=5；无缺测值、无重复 specimen_id；short 最大时间 1000 h、long 最小时间 2500 h，两文件条件集无交集；T61 的 temperature_c/time_h 确为 #N/A；160/180°C 共 110 个个体硬度值全为整数、190°C 60 个值中 20 个为小数，与“160/180 取整到 1 HBW、190 部分保留小数”完全一致；按 HBW 2.5/62.5 公式（D=2.5 mm、F=612.9 N、0.102）重算硬度，最大偏差为 0.573 HBW，低于 provenance 所称 0.6；dmean=(d1+d2)/2 的偏差≤1e-5 mm（仅舍入误差）。 | pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/provenance.md:7; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance.md 明确给出 Zenodo record 6787085（v1）、DOI 10.5281/zenodo.6787085、记录页 URL、许可证 CC-BY-4.0（含 2026-12-29 API 核对说明）、相关论文 Rockenhäuser et al., Data in Brief 46 (2023) 108830 / DOI 10.1016/j.dib.2022.108830，说明派生规则（从 Brinell_hardness_ENAW2618A.xlsx 的 Average / Individual values 表筛选 HP-*、T61 单列）与引用要求（须署名不得声称原创）。task.md 也写明 Zenodo 6787085 与 CC-BY-4.0、HBW 2.5/62.5 条件。压缩数据内的 HBW 公式自洽性已用代码复核。 | pack/provenance.md:1-8; pack/task.md:3; audit/verify_reference.py |
| 不确定性与局限 | 10 | 3 | 参考答案充分披露了核心局限：n=5、同 specimen_id 为同试样块内压痕，标准差不能外推到试样间或操作员间；标准差估计本身有不确定性；160/180°C 硬度 1 HBW 取整使低样本标准差条件不可比；缺测量位置/操作员/试样间方差信息；单一合金批次。也诚实指出 180–190 相差 1.4 HBW 与测量波动同量级不能判定。但判定 A 的“早期下降段成立”未限定例外条件，掩盖了多对早期相邻条件不满足 3×样本标准差（含 160°C 100→250 h），属于过度自信；另外，在 n≥2 这一估计中，样本标准差 1.414 时 SE 恰为 1.000，无余量；参考答案虽然写了“应留余量”，但未指出它恰在阈值上。 | pack/private/reference.md:8-10; pack/stages/3/public/quality_spec.md:11-13; audit/verify_reference.py |

关键问题：
- [major] 判定 A 的总体结论与数据不符，且缺少逐项依据。参考答案称“判定 A 在平台区不成立、在早期下降段成立”，但重算显示：平台区（t≥5000 h）有 4 对相邻条件满足|Δ|>3×样本标准差且|Δ|>2 HBW（HP-180-5000→8800：2.6；HP-190-5000→8800：2.6；HP-190-8800→15000：2.6；HP-190-15000→25000：4.36，比值 4.75–7.96）；早期段有 7 对不满足（HP-160-100→250：Δ=3.0，但 3×样本标准差=3.42；HP-180-1.1→24：Δ=2.2，但比值 2.46；HP-190-10m→1：Δ=1.07；HP-160-10m→1 和 HP-160-1→24 的 Δ≤0.6）。这也未满足 quality_spec 第 1 条“逐项给出判定 A 的结论及依据数值”。（证据：audit/verify_reference.py 输出: 'plateau pairs: 7, failing as ref claims: 3'（即 4 对通过）；'early pairs: 15, passing: 8, failing: 7'；pack/stages/3/public/quality_spec.md:11；pack/private/reference.md:9；建议：改为逐温度列出相邻时间点差值以及 |Δ|/样本标准差，并给出每对的通过/不通过判定：例如 160°C 100→250 h 差 3.0 HBW（|Δ|/样本标准差=2.63）不满足 3 倍判据；180°C 10m→24 h 差 2.4 HBW 不满足；190°C 5000→25000 h 各步差 2.6–4.36 HBW 反而满足。结论改成“早期下降段多数对满足，但个别相邻差<2 HBW 或<3×样本标准差的对不成立；平台区 160/180°C 的相邻差多≤2 HBW 不成立，190°C 在 5000–25000 h 仍有 2.6–4.4 HBW 的可分辨差异”。）
- [minor] 零样本标准差条件列举不完整：实际有 3 个条件样本标准差为 0（HP-180-10m、HP-160-8800、HP-180-5000），参考答案只列举 HP-160-8800、HP-180-5000。（证据：audit/verify_reference.py 输出: zero-sd groups: ['HP-180-10m', 'HP-160-8800', 'HP-180-5000']；建议：补上 HP-180-10m，或直接写“共 3 个条件样本标准差为 0”。）
- [minor] “按样本标准差最大约 1.4 HBW，需每组 n≥2”处在阈值边界：最大值实为 √2=1.414214，n=2 时标准误恰为 1.000 HBW，没有余量；参考答案虽提“应留余量”，但没有说明这等于恰好达到阈值。（证据：audit/verify_reference.py 输出: sd=1.414214 -> n>=2 (SE at n=2: 1.000000)；建议：写明最大样本标准差 1.414 HBW 下 n=2 时标准误=1.000（刚好满足，无余量），如要严格低于 1 HBW 则需 n≥3。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "T61 初始态 n=5，均值 140.0 HBW，样本标准差 1.22，极差 3，位于 individual_T61.csv 第 2–6 行",
      "reference": "140.0 / 1.22 / 3 / 行 2–6",
      "recomputed": "140.0000 / 1.2247 / 3.0 / 行 2–6",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_T61.csv"
    },
    {
      "claim": "HP-160-10m n=5，均值 139.6 HBW，位于 individual_short.csv 第 2–6 行，与 T61 相差约 0.4 HBW",
      "reference": "139.6 / 行 2–6 / 差 0.4",
      "recomputed": "139.6000 / 行 2–6 / 差 0.4000",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "34 个 HP 时效条件 = short 21 个 + long 13 个",
      "reference": "21 + 13 = 34",
      "recomputed": "21 + 13 = 34（105 行/65 行，均 n=5）",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "全部条件样本标准差范围 0.00–1.41 HBW，最大 HP-190-100（1.414，short 第 87–91 行）",
      "reference": "0.00–1.41 / 1.414 / 行 87–91",
      "recomputed": "0.0000–1.414214 / HP-190-100 1.414214 / 行 87–91",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "最小样本标准差 0（如 HP-160-8800 long 第 12–16 行、HP-180-5000 long 第 32–36 行）",
      "reference": "0 / 行 12–16、32–36",
      "recomputed": "0 / 行 12–16、32–36（另有 HP-180-10m 也为 0，short 第 2–6 行）",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "HP-190-25000 样本标准差 0.261（long 第 62–66 行），均值 99.24",
      "reference": "0.261 / 行 62–66 / 99.24",
      "recomputed": "0.260768 / 行 62–66 / 99.2400",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "1000 h 时 160/180/190°C 均值 125.6/114.8/113.4（short 第 32–36、67–71、102–106 行）",
      "reference": "125.6 / 114.8 / 113.4",
      "recomputed": "125.6000 / 114.8000 / 113.4000，行号一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "1000 h 温度差 160–180=10.8、160–190=12.2、180–190=1.4 HBW，组内样本标准差约 0.4–0.6",
      "reference": "10.8 / 12.2 / 1.4 / sd 0.4–0.6",
      "recomputed": "10.8000 / 12.2000 / 1.4000 / sd 0.548、0.447、0.548",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "160°C/25000 h 均值 110.8 与 190°C/25000 h 99.24 相差约 11.6 HBW（long 第 22–26、62–66 行）",
      "reference": "110.8 / 99.24 / 11.6",
      "recomputed": "110.8000 / 99.2400 / 11.5600，行号一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "160/180°C 硬度记录取整到 1 HBW，190°C 部分条件保留小数",
      "reference": "160/180 全整数；190 部分小数",
      "recomputed": "160：60/60 个个体值为整数；180：50/50 为整数；190：60 个中 20 个为小数（如 98.8、99.3、131.74）",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "HBW 2.5/62.5 公式重算硬度，最大偏差小于 0.6 HBW；dmean=(d1+d2)/2",
      "reference": "<0.6 HBW",
      "recomputed": "最大偏差 0.573 HBW；dmean 偏差 ≤0.00001 mm",
      "status": "matched",
      "source": "pack/provenance.md"
    },
    {
      "claim": "判定 B：160 vs 180（10.8）成立，160 vs 190（12.2）成立，180 vs 190（1.4）不成立",
      "reference": "成立/成立/不成立",
      "recomputed": "160–180 比值 19.72 成立；160–190 比值 22.27 成立；180–190 比值 2.56 且 |Δ|=1.4≤2 不成立",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "判定 A：平台区（相邻差≤2 HBW）不成立、早期下降段成立",
      "reference": "平台区不成立 / 早期成立",
      "recomputed": "平台区（t≥5000 h）7 对中 4 对通过（180-5000→8800=2.6；190-5000→8800=2.6；190-8800→15000=2.6；190-15000→25000=4.36）；早期段（t≤250 h）15 对中 7 对不通过（160 100→250 Δ=3.0 但 3sd=3.42；180 1.1→24 Δ=2.2 比值 2.46；190 10m→1 Δ=1.07；160 10m→1、1→24 Δ≤0.6；190 250→500 Δ=1.4）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "使标准误 sd/√n≤1 HBW，按样本标准差最大约 1.4 需每组 n≥2；样本标准差≤1 时 n=1 即可",
      "reference": "n≥2 / n=1",
      "recomputed": "sd=1.414214 时 n=2 给 SE=1.000000（临界满足，无余量），n=3 给 0.816；sd=1.0 时 n=1 给 SE=1.0",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "每个条件 n=5，无缺测，short≤1000 h、long≥2500 h，T61 温度/时间为 #N/A",
      "reference": "n=5 每条件",
      "recomputed": "所有 34 组 n=5；无空硬度值；short 最大 1000 h、long 最小 2500 h、组名无交集；T61 为 #N/A",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "本次审计仅依据题包内 CSV 的公开数据（未联网复核 Zenodo 记录页与 CC-BY-4.0 元数据，仅核对 provenance.md 的声明与包内数据自洽性）；判定 A 的“平台区/早期下降段”边界由审计脚本按 t≥5000 h 与 t≤250 h 自行划分，对边界对（如 500–1000 h）未纳入两类统计；单次标准差的最大值 1.414 对应 HP-190-100 只有 n=5 条读数，数值本身有抽样不确定性；HBW 公式核对依赖 provenance 给出的 F=612.9 N 与 0.102 系数，未独立查证试验力标定。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-a698027f0311b65edf11d07ff7cbc14737b0d59c6fd5d325b73647934bd4ab9c`
- 科研协作设计专家：`local-6d83dfbd3deef00485da79103297a61ac32282cbf75e890ef78e32717c483df2`
- 证据审计专家：`local-ab2ba71c1382e518b9b887020def712cc55544f1cd1b885bafd6936a98839519`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
