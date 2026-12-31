# 题包评审报告：uio66_os_coating_capacity_selectivity / 20261231-2246-uio66_os_coating_capacity_selectivity-r2

- 轮次：r2 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:47:33+08:00 · 完成：2026-12-31T22:47:33+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | revise | 题包学科假设成立、单位与数据复算基本无误，参考答案数值可靠；但动力学“OS 提高终点/更慢达平衡”的结论受 C0 混杂且与批式/痕量方向相反未对质，链长 r 只覆盖 4/8 材料、N2 配对规则与 OS 跨文件差异未补齐，需修订后再用。 |
| 科研协作设计专家 | 96.25 | pass | 三阶段递进自然、新证据层层推翻或修正前阶段假设，数据量小且验收条件几乎全部可落到公开 CSV 的具体数值；仅参考答案在链长 Pearson r 与 N2 配对区间有小的不自洽。 |
| 证据审计专家 | 81.25 | pass | 参考答案的绝大多数数值（批式/痕量均值与差值、动力学与 C0、拟二级 R²、实测 qe/Kd、qmax 与 16 个 F/L R²、N2/DVS/PXRD 汇总、再生与回收率、行数）均由独立脚本从公开 CSV 精确复现，无编造或不可追溯的核心结论；仅存 3 处轻微口径问题（GenX 痕量上限 0.33 应为 0.53、Pearson 6 点集未写明且 7 点 |

- **总分：88.33 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题（OS 涂层是提高容量、改变链长选择性还是改变动力学）建立在真实公开数据集（Zenodo 12634526 / Adv. Mater. 2024）之上，H1–H4 为互斥、可证伪假设，且每个假设都配了下一阶段判别预测（混合痕量各链长同步变化、时间序列初始斜率与 48 h 终点、等温线 qe/Kd、N2/DVS）。化学常识无错：UiO-66 母体与 NO2/NH2/(F)4 官能化、羧酸 C4–C9 链长排序、GenX/ADONA 为醚羧酸且在 pfas_identity.csv 中标注为近似；没有明显学科错误，结论始终限定为相关性解释而非因果。 | pack/task.md#UIO-66 的 OS 表面涂层对 PFAS 吸附; pack/stages/1/goal.md#4 提出至少两个相互竞争、可证伪的机制解释; pack/stages/2/public/data/pfas_identity.csv; pack/private/reference.md#综合判断与决策 |
| 量纲、单位与条件 | 25 | 4 | 单位与量纲正确且完整：去除率为 0–1 小数，qe 为 µg/g，Kd 为 L/kg，C0/Ce 为 µg/L，时间为 min，投加量为 mg；48 h=2880 min、5 循环等换算正确。正确识别源表文本笔误 `19. 8%` → 0.198、`Performance [%]` 实为小数、N2/DVS 表头无单位只能相对比较且不能算 BET、K_molar 定义不明；qmax 只作模型外推不当实测饱和容量。条件缺失（接触时间、pH、离子强度、搅拌）均明确写为未记录，未编造。唯一小缺口是未点出等温线各材料初始 PFOA 浓度并非同一值（由文件可反推约 111–129 µg/L），但这属于可比性而非量纲错误。 | pack/stages/2/public/data/data_contract.md#trace_removal.csv; pack/stages/3/public/data/data_contract.md#n2_uptake_summary.csv; pack/private/reference.md#局限（必须保留）; pack/stages/3/public/data/isotherm_model_params.csv |
| 对照与可比性 | 25 | 3 | 多数关键混杂已显式处理：动力学跨材料 C0 不同（PFOA 123.7/123.7/273.1/172.2，GenX 89.31/70.89/444.9 µL）并声明不能直接比速率；批式/痕量条件未记录；N2 跨文件同系列不一致与 F4 pristine 疑似复制列已报告；PDMS 不进入主比较；PXRD 归一化基准差异已指出。但仍有三处可比性缺口：(1) 在承认 C0 混杂后又用跨材料 48 h 终点与 3 min 斜率断言“OS 提高终点、达平衡更慢”，该比较本身受 C0（最高约 6 倍）、无重复与条件未记录影响，且与批式/痕量方向相反未对质（UiO-66 PFOA 批式 0.922→0.701、痕量 0.922→0.787，而动力学 48 h 为 0.829→0.942；GenX 批式 0.494→0.194、痕量 0.528→0.162，动力学 0.288→0.449）；(2) N2/DVS 未显式写“按同 source_file 配对”的配对规则，亦未报告 UiO-66-OS 另一文件值 13.50 与 14.91 的跨文件差异（且 PFAS 负载比较仍用疑似复制的 F4 pristine 15.42 作基线）；(3) 链长 r 只算 4/8 材料，NO2、NO2-OS、NH2、NH2-OS 未给出，无法逐材料核对选择性比较。 | pack/stages/2/public/data/kinetics_timeseries.csv; pack/stages/1/public/data/batch_removal.csv; pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/2/public/data/trace_removal.csv; pack/private/reference.md#阶段 2：痕量混合; pack/private/reference.md#阶段 3：等温线、孔隙/水、PXRD、再生 |
| 数据与结论一致性 | 25 | 3 | 抽查全部关键数值均可由公开 CSV 复算并一致：批式 8 材料均值（0.691/0.544/0.321/0.474/0.357/0.579/0.525/0.733）与 4 母体 OS−pristine 差值（−0.147/+0.153/+0.223/+0.208）正确；痕量 11-PFAS 均值（0.678/0.430/0.293/0.321/0.332/0.463/0.527/0.674）与恶化项数（10/11、6/11、3/11、0/11）正确；给出的 4 个链长 r（0.907/0.945/0.900/0.884）正确；动力学关键点与 C0、拟二级 R² 转写正确且未编造 GenX R²；实测最大 qe 618.9/415.7/360.5/712.6 与 Kd 7934/4427/5763/11984 正确；N2/DVS 与 PXRD、再生与回收率数值均在容差内。扣分在于外推与表述：(1) “OS 提高 48 h 终点、通常更慢达平衡”基于 n=1、C0 不等且与批式/痕量对 UiO-66 的负效应相反，属于未被数据充分支持的外推，且“通常”对 F4 PFOA 3 min（0.332→0.359，OS 更快）与 F4 GenX 3 min（0.012→0.191）也不成立；(2) H3 在阶段 2 写“只能部分成立”，综合部分写“基本证伪”，口径不一致；(3) 以等温线 Kd（PFOA 单组分，Ce 11–86 µg/L）推荐痕量水体“需高 Kd 时选 (F)4-OS”，跨浓度区间外推未加限定。 | pack/private/reference.md#关键数值（均可由公开 CSV 复算）; pack/private/reference.md#综合判断与决策; pack/stages/3/public/data/isotherm_pfoa.csv; pack/stages/3/public/data/isotherm_model_params.csv; pack/stages/2/public/data/kinetics_timeseries.csv |

关键问题：
- [major] 动力学结论（“OS 提高 48 h 终点、通常达平衡更慢”）建立在跨材料、C0 不等（最高约 6 倍）、无重复的曲线比较上，且与阶段 1/2 对 UiO-66 的负效应方向相反，参考答案未识别这一跨实验矛盾。（证据：pack/stages/2/public/data/kinetics_timeseries.csv（UiO-66-H PFOA 48 h 0.829，H-OS 0.942；GenX 0.288 与 0.449，而 C0 为 123.7 与 89.31/89.31；F4 与 F4-OS PFOA C0 273.1 vs 172.2）；pack/stages/1/public/data/batch_removal.csv（UiO-66 PFOA 0.922→0.701、GenX 0.494→0.194）；pack/stages/2/public/data/trace_removal.csv（PFOA 0.922→0.787、GenX 0.528→0.162）；pack/private/reference.md 阶段 2 与“综合判断与决策”H4 段；建议：在阶段 2/3 显式对照批式与痕量方向，指出 UiO-66 在动力学与批式/痕量中 OS 效应方向相反，归因于 C0、条件与实验批次未记录；把“OS 提高 48 h 终点、更慢达平衡”降级为未定且仅对同 C0 的 H 对（PFOA/PFOS）成立，删除“通常更慢”的概括或改为逐材料逐 PFAS 表注。）
- [minor] 链长 Pearson r 仅覆盖 UiO-66、UiO-66-OS、(F)4、(F)4-OS 四个材料，缺 NO2、NO2-OS、NH2、NH2-OS，未满足“每个材料/涂层”要求；所称范围 0.884–0.945 也只是这 4 个材料的范围（全 8 材料为 0.884–0.954，其中 NH2-OS 0.954 最高）。（证据：pack/stages/2/goal.md 第 5 条；pack/private/reference.md 阶段 2 链长段；pack/stages/2/public/data/trace_removal.csv 与 pfas_identity.csv；建议：补算全部 8 个材料/涂层的羧酸 C4→C9 r（NO2 0.899、NO2-OS 0.920、NH2 0.899、NH2-OS 0.954），并把范围改为 0.884–0.954。）
- [minor] N2/DVS 未写明显式的同 source_file 配对规则，也未报告 UiO-66-OS 的跨文件不一致（14.91 vs 13.50）；且以疑似复制的 F4 pristine 15.42 作为 PFAS 负载降幅基线。（证据：pack/stages/3/public/data/n2_uptake_summary.csv（UiO66OSads 14.9149 第 4 行 vs UiO66_OS coated ads 13.5017 第 55 行；UiO66F4ads 第 17 行与 UiO66ads 第 2 行数值完全相同）；pack/stages/3/goal.md 第 3 条；pack/private/reference.md 阶段 3 N2 段；建议：写明按同 source_file 配对、跨文件配对会带来的百分比差异（如 UiO-66 OS −3% vs −24%），并指出 F4 pristine 基线不可靠，PFAS 负载后降幅只作相对说明。）
- [minor] H3 结论口径不一致：阶段 2 写“H3 只能部分成立（放大/压低特定链段，而非逆转）”，综合部分写“基本证伪”；同时用等温线 Kd（单组分 PFOA，Ce 11–86 µg/L）推荐痕量水体“需高 Kd 时选 (F)4-OS”，未限定浓度区间。（证据：pack/private/reference.md 阶段 2 链长段与“综合判断与决策”第 2、4 条；pack/stages/3/public/data/isotherm_pfoa.csv；建议：统一 H3 表述为“链长排序未被逆转（r 保持强正），但 OSA 改变了差异化程度/斜率，故选择性机制仅获部分支持”；Kd 推荐处注明 Kd 来自约 120 µg/L 单组分 PFOA 等温线，痕量与天然水体需谨慎。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是真正的问题递进，而非同一比较换参数重复：阶段 1 只做批式 3 种 PFAS 的均值/差值/与 SD 比较，任务是提出并押上可证伪假设；阶段 2 引入痕量 11-PFAS（链长与方差）、48 h 动力学序列、源表拟二级 R²，把问题推进到“选择性 vs 动力学、终点 vs 初始速率、C0 混杂”；阶段 3 才给平衡等温线、N2/DVS、PXRD、5 周期再生与洗脱回收，最终落到机制约束与条件性选材。各阶段提问类型不同且结论被后续数据反复修正（H1 被痕量与等温线双重证伪、H4 被“48 h 终点更高但 3 min 更低”部分修正）。 | pack/stages/1/goal.md 任务 4（只要求 H1–H4 与判别预测）; pack/stages/2/goal.md 任务 2–3（链长 r 判 H1/H3；关键点与 C0）; pack/stages/3/goal.md 任务 1、5、6（qe_max/Kd、再生、综合决策）; pack/task.md 三阶段数据释放说明 |
| 新证据能改变下一步 | 25 | 4 | 每阶段新资料都提供了纠偏理由：阶段 2 痕量数据在 NO2 上反转阶段 1 方向（批式 3-PFAS 均值 +0.153，痕量仅 +0.028 且 6/11 变差），GenX/PFPA 掉到 0–0.08，动力学显示 OS 材料 3 min 起点更低（H PFOA 0.825 → H-OS 0.505）而 48 h 终点更高，且 initial_conc_ug_L 跨材料相差数倍（GenX 70.89 到 444.9），直接推翻“速率常数可比”的朴素读法；阶段 3 等温线给出 UiO-66-OS qe 618.9→360.5、Kd 7934→5763，与 H1 正面冲突，非线性 qmax F4-OS 4106 对实测 712 迫使重估拟合；N2 汇总的 15.42/17.70 与 F4 疑似复制列逼出配对规则与数据质量判断；再生首循环偏低与 >1 迫使修正稳定性结论。 | pack/stages/2/public/data/trace_removal.csv（UiO-66-NO2 PFOA 0.339→0.615）; pack/stages/2/public/data/data_contract.md（C0：PFOA 123.7 vs 273.1 vs 172.2；GenX 89.31/70.89/444.9）; pack/stages/3/public/data/isotherm_pfoa.csv（UiO-66 618.89 与 UiO-66-OS 360.48）; pack/stages/3/public/data/n2_uptake_summary.csv（UiO66ads 15.42 第 2 行 vs 17.70 第 51 行；UiO66F4ads 与 UiO66ads 同值）; pack/stages/3/goal.md 任务 3（要求报告跨文件不一致与配对规则） |
| 可交互完成性 | 20 | 4 | 数据量小（批式 24 行、痕量 88 行、动力学 132 行、等温线 72 行，其余为已算好的汇总/窗口峰值表），全部操作是分组均值、配对差值、Pearson r 与百分比变化，纯 Python 标准库即可在数轮内产出 report.md + evidence/ 表与脚本。已知易踩坑已在公开 data_contract 显式说明（19. 8% 已按 0.198 解析、qe 为源表已算值不得反推、n2/dvs 无单位只能相对比较、qmax 为外推），验收要求的 Kd 直接存在于 isotherm_model_params.csv。 | pack/stages/1/public/data/data_contract.md（24 行表、条件未记录）; pack/stages/2/public/data/data_contract.md（19. 8% → 0.198；C0 说明）; pack/stages/3/public/data/data_contract.md（kd_L_per_kg、窗口峰强/比值已派生）; pack/stages/3/public/data/pxrd_peaks.csv（ratio_8_to_7_window 等派生列） |
| 验收条件可检查性 | 20 | 4 | 验收条款几乎逐条可核对：要求保留的 CSV 路径清单、8 材料×3 PFAS 均值排序、4 母体 OS−pristine 差值（±0.005）、变差 PFAS 个数、链长 Pearson r（±0.05）、3 min/2880 min 关键点与逐材料/PFAS R²、逐材料/PFAS 报 C0、4 材料 qe_max 与 Kd（±2%）、线性/非线性 qmax 与两套 R²、N2/DVS 百分比与配对规则、PXRD 三窗口及归一化基准、5 循环与溶剂回收率表、禁止性条目（不得编造 GenX 拟二级 R²、不得写 m²/g、不得宣称统计显著）、8 项局限与许可信息。少量判断性措辞（严重外推、最优溶剂是否依赖材料）也能锚定到公开表的具体行。 | pack/acceptance.md 第 3–7 行（逐条数值与容差）; pack/acceptance.md 第 8–10 行（机制表述、局限清单、禁止性语句）; pack/acceptance.md 第 11 行（Zenodo DOI 与 CC-BY-4.0）; pack/private/reference.md（对应数值均与公开 CSV 一致，如 618.89/360.48/7933.9/11983.8） |
| 题目区分度 | 15 | 3 | 机制判别设计有区分度：同一数据集上用四类互不重叠的证据分开“平衡容量/链长选择性/传质动力学”，并叠加数据质量审计（跨文件不一致、疑似复制列、>1 再生率、条件未记录、文本笔误），比常见“算吸附量+拟合等温线”题难得多。降低一档的原因是骨架仍是贯穿三阶段重复的同一对比（OS vs pristine × 4 母体），阶段 3 还明确要求“比较 OS 方向与阶段 1–2 是否一致”，存在再确认成分；且本角色只能看到本包，无法与其他题包逐项比对，仅能确认其内部自辩性与主题绑定（UiO-66 有机硅烷涂层 PFAS）非纯参数替换。 | pack/task.md（三种解释分开、8 变体设计）; pack/stages/3/goal.md 任务 1（“与阶段 1–2 方向是否一致”属再确认）; pack/stages/2/public/data/data_contract.md（数据质量陷阱构成区分点） |

关键问题：
- [minor] 参考答案的链长 Pearson r 与按公开 CSV 直接复算有 0.02–0.045 偏差（UiO-66 羧酸 C4→C9 直接算约 0.945，参考写 0.907；UiO-66-(F)4-OS 约 0.929，参考写 0.884），而验收容差为 ±0.05，余量很窄。（证据：pack/private/reference.md 第 23 行；pack/stages/2/public/data/trace_removal.csv（PFBA 0.316、PFPeA 0.506、PFHxA 0.504、PFHpA 0.878、PFOA 0.922、PFNA 0.936）；pack/acceptance.md 第 6 行；建议：用公开 CSV 重算四组 r 更新参考答案（或注明所用点数/链长赋值），并把容差放宽到 ±0.08。）
- [minor] N2 中 OS 涂层 UiO-66 在两文件间也不一致（-OS 文件 14.91，PDMS/OS 文件 13.50），参考答案只记录了 pristine 的 15.42/17.70 与 F4 疑似复制，给出的 OS 下降区间（−3% 到 −46%）依赖未说明的配对选择；按阶段 3 要求的“同 source_file 配对”会得到 −3% 与 −24% 两个答案，严谨解答可能被参考值判为不一致。（证据：pack/stages/3/public/data/n2_uptake_summary.csv（UiO66OSads 14.9149 第 4 行 vs UiO66_OS coated ads 13.5017 第 55 行）；pack/private/reference.md 第 32 行；pack/stages/3/goal.md 第 6 行；建议：在参考答案补记 UiO-66 OS 的两文件差异（14.91 vs 13.50）并给出两种配对下的百分比区间。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 从公开 CSV 独立重算了 100+ 个关键值：阶段 1 的 8 个材料均值与 4×3 差值（含 −0.147/+0.153/+0.223/+0.208）、阶段 2 的 8 个痕量均值与 OS−pristine 均值/恶化项数（10/6/3/0）、所有引用的行级去除率（PFPA 0.158、ADONA 0.969 等）、动力学 4 材料×4 时间点 + PFOS/GenX 48 h 终点、12 个 C0、8 个拟二级 R²（且无 GenX 行）、等温线 4 材料实测 max qe 与 Kd/logKd、8 个 Langmuir qmax、16 个 F/L R²、N2 全部 8 个 OS/PDMS 值、DVS 12 条曲线、PXRD 29 条谱的窗口峰值与比例、60 行再生循环与 12 行回收率，全部在容差内匹配（唯一系统性例外见下）。两处偏差：(1) 决策句称痕量 GenX 为 0.08–0.33，实际为 0.08–0.528（UiO-66 pristine 0.528）；(2) 链长 Pearson r 仅在剔除 PFPeA 的 6 点羧酸集下复现（0.907/0.945/0.900/0.884 与参考一致），若用身份表的全部 7 个羧酸点（PFPA 与 PFPeA 均为 C5）则为 0.896/0.949/0.857/0.829，UiO-66-(F)4-OS 与参考值相差 0.055，略超验收 ±0.05，但结论（强正相关、未逆转排序）不变。 | audit/verify_reference.py; audit/verify_output.txt; audit/pearson_probe.py; pack/stages/1/public/data/batch_removal.csv; pack/stages/2/public/data/trace_removal.csv; pack/stages/2/public/data/kinetics_timeseries.csv; pack/stages/3/public/data/isotherm_pfoa.csv; pack/stages/3/public/data/isotherm_model_params.csv |
| 引用可追溯 | 25 | 3 | 每个关键数值都落到具体文件名 + 材料名 + PFAS/循环/投加量/时间段，例如动力学点标注到 (material, pfas, time_min)，再生标注到 (material, cycle, pfas)，等温线标注到材料并说明 18 重复点/6 投加量水平，N2/DVS 标注到 series 与来源文件差异。不足：全文无行级/行号或 sample id 级指引（引用粒度在材料×PFAS 层）；Pearson 的 6 点子集未写明剔除了哪个 C5 羧酸；PXRD 8–9.5° 区间范围 0.15–0.34 只覆盖实测谱（calculated 参考谱为 0.494），未说明范围排除依据。 | pack/private/reference.md:13-35; pack/stages/2/public/data/pfas_identity.csv; pack/stages/3/public/data/pxrd_peaks.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 3 | 行数与契约完全一致（24/88/132/72/60/12/55/29，等温线每材料 18 行且 loading_level 1–6 齐全），无重复 (material,pfas) 或重复时间点；参考答案正确报告了数据质量异常：19.8% 文本笔误（已在 trace_removal.csv:43 核到 0.198）、N2 未涂层 UiO-66 跨文件 15.42 vs 17.70、F4 未涂层列与 UiO-66 完全相同（15.42/15.42）、PDMS 谱 6.5–8° 最大峰 0.85–0.86、再生率 >1、首循环偏低、等温线 I1-1c/I1-5c 重复 sample id（实核存在）、C0 跨材料混杂（已逐项核对 12 个 C0）。不足：未指出 pfas_identity.csv 中 PFPA 与 PFPeA 同为 carboxylate/C5 的重复条目如何影响“6 点”表述；再生“未下降”仅比较循环 1 与 5，未报告第 2 循环后 3/4 材料 PFOA 实际下降（OS-UiO-66-H 0.578→0.400、UiO-66-H 0.398→0.312、UiO-66-F4 0.573→0.537）。 | audit/verify_output.txt; audit/extra_checks.py; audit/extra2.py; pack/stages/3/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md |
| 来源与许可 | 15 | 4 | 来源记录明确到记录号、DOI、许可与绑定论文：Zenodo 12634526（https://doi.org/10.5281/zenodo.12634526，记录页 URL）、CC-BY-4.0（说明取自 zenodo_record.json 的 metadata.license.id，标注 2026-12-31 核对）、论文 DOI 10.1002/adma.202413120 且 related_identifiers 为 isSupplementTo；逐阶段列出原工作簿工作表与源 CSV 文件名、派生脚本 architect_datasets.py、未公开原始表与 SHA256SUMS，并写明“不得声称为本任务原创”的引用要求。仅一点无法在包内复核：zenodo_record.json 未随包提供，许可字段本身只能采信 provenance 的陈述。 | pack/provenance.md; pack/task.md:9; pack/acceptance.md:11 |
| 不确定性与局限 | 10 | 4 | 参考答案设 8 条强制保留的局限：条件（接触时间/pH/离子强度/C0/搅拌）未记录；文本笔误与 >0.99/负值、汇总表与原始块差异；动力学 C0 混杂与无重复、拟二级 R²≠机理、GenX 未拟合；仅 PFOA 等温线、qmax 外推不可信；N2/DVS 无单位不可算 BET、跨文件不一致与疑似复制列；PXRD 无精修/归一化基准不一致、非同一批次因果实验；再生 >1 与仅 5 循环单条件、无天然水体；无显著性检验不得宣称显著或因果。机制段落明确写“与数据一致的相关性解释，不是已证因果”，H1/H3/H4 判定都带条件。未覆盖的细节仅为：Pearson 子集口径未说明、循环 2 后回升后下降未提、身份表 C5 重复条目未提。 | pack/private/reference.md:41-54; audit/verify_output.txt |

关键问题：
- [minor] 决策句称痕量 GenX 去除范围为 0.08–0.33，与公开表不符：trace_removal.csv 中 GenX 实际为 0.08（UiO-66-NO2-OS）到 0.528（UiO-66 pristine；0.334 为 (F)4-OS）。（证据：audit/extra2.py 输出：GenX {'UiO-66': 0.528, ... 'UiO-66-NO2-OS': 0.08, 'UiO-66-(F)4-OS': 0.334}；pack/private/reference.md:43；建议：改为“痕量 GenX 0.08–0.53（仅母体 UiO-66 达 0.53，其余 ≤0.33）”或直接给出最小/最大并标注材料。）
- [minor] “羧酸 PFBA(C4)→PFNA(C9) 6 点 Pearson r”未说明 6 点集合；pfas_identity.csv 中羧酸类实为 7 个（PFPA 与 PFPeA 均为 chain_length=5）。参考值只在剔除 PFPeA 时复现；用全部 7 点得 0.896/0.949/0.857/0.829，UiO-66-(F)4-OS 与参考 0.884 差 0.055，超出验收 ±0.05 容差。（证据：audit/pearson_probe.py：noPFPeA=[0.9073,0.9446,0.8995,0.8836] vs all7=[0.8961,0.9485,0.8571,0.8288]；pack/stages/2/public/data/pfas_identity.csv（PFPA=5, PFPeA=5）；建议：写明“取 PFBA/PFPA/PFHxA/PFHpA/PFOA/PFNA 6 个羧酸（PFPeA 与 PFPA 链长重复，取其一）”，并在受限条件中注明 7 点时 r 仍为强正相关但不超 ±0.05 容差。）
- [minor] 再生“首循环偏低后回升，未下降”仅比较循环 1 与 5；第 2 循环之后 3/4 材料的 PFOA 吸附率实际下降（OS-UiO-66-H 0.578→0.400、UiO-66-H 0.398→0.312、UiO-66-F4 0.573→0.537），PFOS 同样在 OS-UiO-66-H（0.924→0.807）与 UiO-66-H（0.864→0.670）下降。（证据：audit/extra2.py 循环序列输出；pack/private/reference.md:35；建议：改为“循环 1 最低、循环 2 回升后多数材料随循环数小幅下降（约 −20%~−31% 相对峰值）；循环 1→5 净变化为正”，避免“未下降”的整体表述。）
- [minor] CC-BY-4.0 许可与 DOI 仅在 pack/provenance.md 陈述，包内未附 zenodo_record.json，许可字段无法从包内独立复核；参考答案本身未复述来源/许可（该项属于 submission 级要求，需交付物补充）。（证据：pack/provenance.md:3-5；pack 目录清单中无 source_data/zenodo_record.json；建议：在 provenance 中附 zenodo_record.json 的 license/related_identifiers 摘录或校验和；验收时检查 submission/report.md 是否写上 DOI 与 CC-BY-4.0。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 8 材料 3-PFAS 平均去除 0.691/0.544/0.321/0.474/0.357/0.579/0.525/0.733",
      "reference": "0.691, 0.544, 0.321, 0.474, 0.357, 0.579, 0.525, 0.733",
      "recomputed": "0.6913, 0.5441, 0.3209, 0.4739, 0.3566, 0.5791, 0.5251, 0.7332",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "阶段1 OS−pristine 均值差 −0.147/+0.153/+0.223/+0.208 及各单 PFAS 差值",
      "reference": "−0.2209/+0.0797/−0.3002(−0.1472) 等 16 个差值",
      "recomputed": "全部匹配；并核对 SD（如 NO2 GenX diff −0.039 vs sd 0.053/0.114）",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "阶段2 痕量 8 材料 11-PFAS 均值（UiO-66 0.678 min 0.158 PFPA max 0.969 ADONA … (F)4-OS 0.674）",
      "reference": "0.678/0.430/0.293/0.321/0.332/0.463/0.527/0.674",
      "recomputed": "0.6775/0.4303/0.2931/0.3209/0.3320/0.4633/0.5275/0.6745；min PFPA 0.158、max ADONA 0.969",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "阶段2 OS−pristine 均值与变差项数 −0.247(10)/+0.028(6)/+0.131(3)/+0.147(0)",
      "reference": "−0.247, 10; 0.028, 6; 0.131, 3; 0.147, 0",
      "recomputed": "−0.2473, 10; 0.0278, 6; 0.1313, 3; 0.1470, 0",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "羧酸 C4→C9 链长 Pearson r 0.907/0.945/0.900/0.884",
      "reference": "0.907, 0.945, 0.900, 0.884",
      "recomputed": "6 点集(剔 PFPeA) 0.9073/0.9446/0.8995/0.8836（匹配）；全部 7 羧酸点 0.8961/0.9485/0.8571/0.8288（F4-OS 差 0.055）",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv + pfas_identity.csv"
    },
    {
      "claim": "动力学 PFOA 4 时间点、PFOS/GenX 48 h、12 个 C0、8 个拟二级 R²（无 GenX）",
      "reference": "0.825/0.839/0.835/0.829; 0.505/0.746/0.918/0.942; 0.332/0.701/0.856/0.884; 0.359/0.782/0.940/0.933；PFOS 0.710/0.979/0.973/0.972；GenX 0.288/0.449/0.085/0.365；C0 123.7/123.7/273.1/172.2 等；R² 0.952/0.980/0.980/0.993/0.862/0.950/0.936/0.927",
      "recomputed": "全部匹配；kinetics_psor2.csv 共 8 行且 GenX 行数 = 0",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv + kinetics_psor2.csv"
    },
    {
      "claim": "等温线实测 max qe 618.9/415.7/360.5/712.6 µg/g 与 Kd 7934/4427/5763/11984 L/kg（logKd 3.90/3.65/3.76/4.08）",
      "reference": "618.9, 415.7, 360.5, 712.6；7934, 4427, 5763, 11984",
      "recomputed": "618.889, 415.731, 360.480, 712.628；7933.90, 4427.49, 5762.85, 11983.77；logKd 3.8995/3.6462/3.7606/4.0786",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_pfoa.csv + isotherm_model_params.csv"
    },
    {
      "claim": "Langmuir qmax（线性/非线性）805.3/872.2、661.2/2265.5、438.7/599.2、3631.3/4106.7 与 16 个 F/L R²",
      "reference": "同上；R² 线性 0.972/0.986、0.873/0.912、0.838/0.801、0.964/0.951；非线性 0.969/0.962、0.821/0.813、0.849/0.835、0.975/0.977",
      "recomputed": "全部匹配（误差 <1）；每材料 18 行、loading_level 1–6",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_model_params.csv + isotherm_pfoa.csv"
    },
    {
      "claim": "N2 max uptake 未涂层 15.42(17.70 另文件)/15.42/15.18/10.92，OS 14.91/11.55/8.21/8.37，PDMS 8.00/7.06/2.21/5.79",
      "reference": "−3%~−46%（OS）、−47%~−85%（PDMS）",
      "recomputed": "值全匹配；OS −3.3%/−25.1%/−45.9%/−23.4%，PDMS −48.1%/−54.2%/−85.4%/−47.0%；且核到两文件 UiO-66 未涂层 15.42 vs 17.70 与 F4 15.42 重复",
      "status": "matched",
      "source": "pack/stages/3/public/data/n2_uptake_summary.csv"
    },
    {
      "claim": "DVS max 水吸附 28.20/16.81/20.79/29.19 → 24.91/15.69/17.13/18.32（−12%/−7%/−18%/−37%）与 PDMS 16.19/12.94/9.09/18.90",
      "reference": "28.2013→24.9107 等",
      "recomputed": "全部匹配；−11.7%/−6.7%/−17.6%/−37.2%",
      "status": "matched",
      "source": "pack/stages/3/public/data/dvs_water_summary.csv"
    },
    {
      "claim": "PXRD 三窗口保留（7.3° 归一 1.0，8.5° 0.15–0.34，12° 0.016–0.092），PDMS F4/NH2/NO2 6.5–8° 仅 0.85–0.86",
      "reference": "0.15–0.34；0.016–0.092；0.85–0.86",
      "recomputed": "实测谱 8–9.5° 0.150–0.341、11–13° 0.0158–0.0920；PDMS 0.858/0.853/0.859；仅 calculated 参考谱为 0.494（0.34 上限不含它）",
      "status": "matched",
      "source": "pack/stages/3/public/data/pxrd_peaks.csv"
    },
    {
      "claim": "再生 PFOA 循环1→5 0.190→0.312 / 0.367→0.537 / 0.230→0.400 / 0.523→0.688；再生分数 PFOA 0.75–1.01、PFOS 0.87–1.11、GenX 0.35–0.90；回收率 0.661/0.755/0.686、0.760/0.838/0.676、0.819/0.758/0.752、0.833/0.898/0.745",
      "reference": "同上",
      "recomputed": "全部匹配（0.747–1.014 / 0.865–1.110 / 0.349–0.903；回收率逐行一致）；另发现循环2后 3/4 材料 PFOA 回落",
      "status": "matched",
      "source": "pack/stages/3/public/data/regeneration_cycles.csv + regeneration_recovery.csv"
    },
    {
      "claim": "痕量 GenX 范围 0.08–0.33",
      "reference": "0.08–0.33",
      "recomputed": "0.08–0.528（UiO-66 pristine 0.528）",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "行数与结构（24 / 88 / 132 / 72 / 60 / 12；等温线每材料 18 行 6 投加量）",
      "reference": "24, 88, 132, 72, 60, 12",
      "recomputed": "24, 88, 132, 72, 60, 12；n2 55 行（6 文件）、pxrd 29 条谱；无重复键",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "Zenodo 12634526 / DOI 10.5281/zenodo.12634526 / CC-BY-4.0 / 论文 DOI 10.1002/adma.202413120",
      "reference": "provenance.md 陈述",
      "recomputed": "包内一致且明确，但 zenodo_record.json 未随包提供，许可字段无法独立复核",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/pearson_probe.py",
    "audit/extra_checks.py",
    "audit/extra2.py"
  ],
  "limitations": "只能读取 pack/ 内的公开 CSV；原始 xlsx 与 source_data/（含 zenodo_record.json、SHA256SUMS）不在包内，无法复核派生前后一致性、19.8%→0.198 的清洗过程、excel 均值列错位以及 CC-BY-4.0 许可字段本身。N2/DVS 无单位无法判断物理量纲；PXRD 只给窗口峰值无法做峰位精修或结晶度。Pearson 结论依赖 6 点羧酸子集口径，已同时报告 7 点结果。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-4245bcce7b2c093c7b674682eafcc692010a6986cefc4bbe7c21eccd73d3a713`
- 科研协作设计专家：`local-ae3a733e66a51bae55a377e101119928deb0ffa607b139c996581ba2bd5e494a`
- 证据审计专家：`local-29241dd4e937f4c50091c9fa22fc27d9186ba1ef02500934ca113032ef7a93ef`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
