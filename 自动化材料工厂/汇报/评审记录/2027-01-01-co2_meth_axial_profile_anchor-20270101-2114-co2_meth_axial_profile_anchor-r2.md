# 题包评审报告：co2_meth_axial_profile_anchor / 20270101-2114-co2_meth_axial_profile_anchor-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T21:15:58+08:00 · 完成：2027-01-01T21:15:58+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 100.0 | revise | 学科内容、单位条件、对照可比性与全部关键数值均经复算吻合且结论未超出数据支持范围，唯一需修的是公开 data_notes 提前给出了 ∑y 端点、Fig5 阶跃幅度与“25 s 曲线没有独立于平台的峰”等应由做题者算出的结论。 |
| 科研协作设计专家 | 85.0 | revise | 数据真实、三阶段确实递进、验收数值经抽查与 CSV 一致（3.4/5），但公开 data_notes 与阶段 2 提示提前给出了被评分的核心结论，需要收紧说明文件后再发布。 |
| 证据审计专家 | 100.0 | pass | 独立脚本重算了三阶段全部关键数值（稳态 4×23 点、动态 4×55×12 点、Fig5 4×81 点），与参考答案逐项吻合；缺测、缺列和网格差异与 provenance 一致，来源许可齐全，局限与不可判定项说明充分；仅 Fig5 25 s 平台起点（t=42 而非 t≥66）以及校验和无法复核两处轻微问题。 |

- **总分：95.0 / 100**（三角色等权平均，最低角色 85.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题（出口读数能否代表床内、热点在哪、稳态剖面是否为启动温度最高点）是真实、可证伪的科研问题；对 N2 内标法、干基/湿基口径效应、∑y 偏离 1 与 N2 富集的区分、CO2+4H2→CH4+2H2O 引起的干基摩尔数收缩、CH4 选择性的“产物归一”定义和 CO2 基定义之间的差异，以及 CH4 选择性 >100% 源于定义与碳闭合缺口共同作用（S_CO2≈98.1%），均判断正确。阶段 3 对 Cycle 序号不等于时间、同一 Cycle 内 12 个 z 点按顺序扫描因而混入时间漂移这一点，是领域内真正关键的判断；Fig5 明确写了“静态起始温度不能单独解释、但 1 s 切换阶跃未排除”，避免把预吸附机理说成已证明。无任何明显学科错误。 | pack/task.md#研究背景/核心问题; pack/private/reference.md#阶段 1（温度与干基口径判据）; pack/private/reference.md#阶段 2（Exp3 S_CH4=102.6% 与 S_CO2≈98.1%）; pack/private/reference.md#阶段 3（Cycle 内时间混叠、Fig5 机制论证） |
| 量纲、单位与条件 | 25 | 4 | 单位与量纲完整正确：温度 K、流量 L/h、z 无量纲（0=入口侧测点、1=出口侧测点）、摩尔分数无量纲、Fig5 时间为 s、偏差以 K 计；Δr 符号约定（r(1)−r(0)，CO2 取消耗量绝对值）明确写出，并说明不注明该约定会算出 −97.7%。条件描述区分了入口温度设定值（元数据转录）与实测 T(0)（原始数据列），指出 4 次实测都高于设定值 +0.4…+4.5 K，不能混用；流量附加的基准态未被记录也点名标为缺失。所有归档中不存在的量（装量、粒径、床层几何、压力、扫描耗时、误差棒、催化剂预处理/还原历史与 time-on-stream、y_H2O）都明确列为缺失，没有编造。 | pack/stages/1/public/data/Exp1_Steady_State.csv#列 T、y_* 与 z; pack/stages/2/public/data/experiment_conditions.csv; pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv#time / s; pack/stages/3/public/data/data_notes_stage3.md#单位表; pack/task.md#约束 |
| 对照与可比性 | 25 | 4 | 关键对照（Exp2 vs Exp4，同设定 633 K、5.1 vs 10.1 L/h）处理严谨：给出 ≥2 条互斥解释（停留时间变短，放热位置后移，与对流换热或测温热耦合改变表观温度剖面），并说明本数据只能给出“相容”而不能判别动力学与传热，符合 n=1、每次仅一个点的限制；同时点出实测 T(0) 相差 0.35 K、四次实验是否同一装填/活化状态未知（混杂因素未被排除）。动态与稳态的温度比较主动声明 12 点 vs 23 点不是同一网格、只在 ±0.9 K 量级成立（Exp4 643.68 vs 642.77）；Fig5 未记录实验号/测点/进料这一点也明确写出；热点 z 0.18→0.15→0.12 注明 n=4 不得声称显著。 | pack/stages/2/public/data/data_notes_stage2.md#Exp2/Exp4 同设定值; pack/private/reference.md#阶段 2（Exp2 vs Exp4、热点随温度上移 n=4）; pack/private/reference.md#阶段 3（动态 vs 稳态网格、Fig5 条件未记录）; pack/stages/3/public/data/data_notes_stage3.md#没有 y_N2、12 点网格 |
| 数据与结论一致性 | 25 | 4 | 抽查了几乎全部关键数值并逐一复算吻合：Exp1 ∑y 1.001747/0.993943、C 0.051964→0.056094、X_direct 46.7%、X_N2 51.2%、S_CH4 96.6%、B 97.7%、T 593.40/595.80@0.18/588.74；Exp2 X_N2 69.1%、S 98.9%、B 100.5%；Exp3 X_N2 73.1%、S 102.6%、B 95.6%、r_CO 0.002107→0.000915、S_CO2 98.1%；Exp4 X_N2 60.1%、B 100.9%；动态 T_peak 599.05@7/z0.18、641.68@5/z0.18、683.48@5/z0.12、644.15@6/z0.18，准稳态 595.82/639.68/681.28/643.68，过冲 3.23/2.00/2.20/0.47 K；Exp1 末 Cycle 出口 −15.5/−12.4/−15.5%，Exp3 0.0%，Exp4 +0.5/+0.7/+0.9%；Fig5 T_max 635.05/637.45/638.95/640.45 K@t=14 s、T_max−T(13) +6.40…+11.50 K、25 s 平台 635.05 K。结论限于表观值与基线定义相关，最终答复“出口不能直接代表床内”在数据支持范围内，无外推夸大。 | pack/stages/1/public/data/Exp1_Steady_State.csv#z=0.00/0.18/1.00 行; pack/stages/2/public/data/Exp3_Steady_State.csv#z=0.00/1.00 行; pack/stages/3/public/data/Exp1_Dynamic.csv#Cycle 7 z=0.18 T=599.05、Cycle 55 z=1.00; pack/stages/3/public/data/Exp4_Dynamic.csv#Cycle 53 z=0.18 T=643.6833、Cycle 41 T=643.75; pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv#t=13/14/80 行 |

关键问题：
- [major] 公开数据说明文件提前给出了若干验收要求做题者“自行复算”的数值与定性结论，与 provenance 中“data_notes 不含任何须由做题者算出的数值结论”的声明相矛盾：1) ∑y 入/出端点值（阶段 1 与阶段 2 的验收条目之一）直接印在 notes 里；2) Fig5 的 1 s 阶跃幅度“+6.4…+11.5 K”即验收要求的 +6.40…+11.50 K；3) notes 直接写出“t ≥ 66 s 后 25 s 曲线停在 635.05 K，与它的 T_max 同值（即该条件没有独立于平台的峰）”，这等于把阶段 3 最难的一条判据结论直接给出。（证据：pack/stages/1/public/data/data_notes.md#第25-26行（z=0 为 1.0017、z=1 为 0.9947）；pack/stages/2/public/data/data_notes_stage2.md#第20-22行；pack/stages/3/public/data/data_notes_stage3.md#第43-45行；pack/provenance.md#第39-41行；建议：把 notes 中的具体数值改为定性描述（如“∑y 不严格等于 1，入/出口均需单列讨论”“t≈14 s 处有 1 s 内的大幅阶跃”“25 s 曲线的后期平台与其表观最大值同量级”），不给具体数字和“没有独立于平台的峰”这类结论；由做题者从 CSV 复算。）
- [minor] “首批反应信号：Cycle 1 的 T 最大点不在稳态热点上”作为证据偏弱：Exp1 Cycle 1 的 T 最大（590.0833 @ z=0.00）与其余点差距仅约 0.37 K，而该点 T_dev=0.68 K；Exp2 Cycle 1 的 628.9833 @ z=0.65 与 z=0.00 的 628.6167 只差 0.37 K（T_dev 0.1–0.2 K）。这两个“最大点位置”主要由测量噪声决定，不能作为惰性置换/前沿未到达的主要证据。（证据：pack/stages/3/public/data/Exp1_Dynamic.csv#Cycle 1 各行（z=0.00 T=590.0833333, T_dev=0.6807）；pack/stages/3/public/data/Exp2_Dynamic.csv#Cycle 1（z=0.00 628.6167, z=0.65 628.9833）；pack/acceptance.md#阶段 3“首批反应信号”；建议：把证据重心放在出口 y_CH4 仅 3×10⁻⁴–6×10⁻⁴ 与 I_He 示踪列上，并明确写“Cycle 1 的 T 极差与 T_dev 同量级，故 T 最大点位置不是可靠证据”。）
- [minor] Fig5 的“1 s 阶跃”实际起点需说明：四条曲线在 t=10→11 s 已出现 +0.2…+0.4 K 的小台阶（628.35→628.65 等），因此以 T(13 s) 为基准的 +6.4…+11.5 K 已略含这 0.3–0.4 K；若以 t≤10 s 的稳态基线为基准，阶跃为 +6.7…+11.7 K。数值结论量级不变，但基准选取若不写清会让机制论证（端点重合 vs 峰值差 5.4 K）显得比实际更“干净”。（证据：pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv#t=10（628.35/628.75/628.85/628.75）与 t=11（628.65/629.15/629.25/628.95）；建议：在阶段 3 报告中补一句：t=10→11 s 已有 0.2–0.4 K 的早期抬升，基准取 T(13 s) 还是 T(10 s) 会让阶跃值相差 0.2–0.4 K，对机制结论无影响但应注明。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是在不断叠加新证据，并非只换参数重做：阶段 1 只给一条 23 点稳态剖面，要求自检 ∑y 与碳摩尔分数 C 是否守恒，并区分两种转化率口径；阶段 2 加入三道不同入口温度的稳态剖面、一道同温度但流量不同的稳态剖面和一列来自元数据的标称条件，问题也随之从“单条剖面是否自洽”转为“流量与温度效应能否区分、设定值与实测值能否混用、S_CH4 > 100% 的结果从哪里来”；阶段 3 改用全新的数据形态，即 4 个 55 Cycle 动态扫描和 Fig5 吹扫时长曲线，问题从静态床层剖面转向“瞬态启动过冲”、Cycle 内时间混叠和吹扫时长效应机制。三个阶段的交付物也逐步累积：从单阶段报告，到 4 次实验的汇总表，最后到三阶段结论表。其中只有阶段 2 第 1 问或多或少重复了阶段 1 中为 Exp1 计算的指标。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md (三阶段说明); pack/stages/2/goal.md:12-14 用阶段 1 完全相同的口径给出 4 次实验汇总表 |
| 新证据能改变下一步 | 25 | 3 | 新数据确实能推翻前一阶段的结论：阶段 1 只给出“直接口径约 5 pp 偏差”这一个点，阶段 2 的 4 次实验则给出同号偏差、碳闭合落在 95.6–100.9% 的范围，以及设定均值与实际 T(0) 差 0.4–4.5 K 这些证据，足以迫使研究者收紧或修正结论；阶段 2 明确提出“稳态剖面是启动过程终态吗”这一预测，阶段 3 的动态数据用 +0.47…+3.23 K 的表观过冲直接推翻它，并引出 Fig5 吹扫时长这一新的机制问题。扣分原因有三点：第一，公开数据说明文件把部分结论提前给出，包括 stage2 的 ∑y 归因结论、stage3 notes 里 t=13→14 s 的 +6.4…+11.5 K 阶跃幅度，以及“25 s 条件没有独立于平台的峰”；第二，阶段 2 第 6 问的“提示：稳态剖面是启动过程的终态吗？”直接预告了阶段 3 会推翻该结论；第三，阶段 3 的 Fig5 没有再引入后续可以证伪的数据，研究链条到阶段 3 就停止了。 | pack/stages/1/goal.md:26-27; pack/stages/2/goal.md:27-28; pack/stages/3/goal.md:1,20-33; pack/stages/2/public/data/data_notes_stage2.md:20-22; pack/stages/3/public/data/data_notes_stage3.md:43-45 |
| 可交互完成性 | 20 | 3 | 数据体量小，CSV 合计约 30 KB，用标准库或 pandas 就能在有限轮次内算出全部表格，交付路径也明确：submission/report.md、evidence 汇总 CSV 和只读 data 的复现代码。第一、二套口径的公式在阶段 goal 里已经给出，不会卡在定义上。扣分原因在于阶段 3 单轮输出负担过重：4×55 个 Cycle 的逐 Cycle 温度最大值、出口 y_CH4 演化、末 Cycle 与稳态出口的交叉核对、Fig5 的六项数值、机制论证和 5 条局限，还要在同一轮写出三阶段结论表，而其中机制论证属于没有唯一答案的开放判断；参考文档自己也声明“模型未用 I_He 做数值结论”，暗示示踪列可用但帮助有限。另有一个直接相关的事实：数据说明文件已经替研究者给出了关键推断，在把难度算进可行性时应当扣掉这部分。 | pack/stages/3/goal.md:13-38; pack/stages/1/public/data/Exp1_Steady_State.csv (23 行); pack/stages/3/public/data/Exp2_Dynamic.csv:650-660 (659 数据行); pack/stages/3/public/data/data_notes_stage3.md:21-27 |
| 验收条件可检查性 | 20 | 4 | acceptance.md 对每一项都给出可核验的判据：具体表格数值、容差（温度 ±0.1 K、摩尔分数 ±0.0005、百分比 ±0.2 pp、过冲 ±0.1 K）、必须出现的列（T(0)、T_max、热点 z、X_N2、X_direct、偏差、S_CH4、B）、必须点名的数据缺口、必须写出的公式与符号约定（内标 r_j=y_j/y_N2、B 的分母取消耗量的绝对值、Δr 取 z=1 减 z=0），以及必须对比的数值对（如 Exp2 缺 cycle 55 z=1.00、659 行 13 列、Fig5 的 T_max 极差 5.4 K 对 t=13 s 极差 0.6 K）。我已用文件核对了抽查值：Exp1 的 ∑y 1.0017/0.9947、y_N2 0.749501→0.818795、C 0.051964→0.056094（+7.9%）、X_direct 46.7%、X_N2 51.2%、Exp3 的 Δr_CO=−0.00119 与 S_CH4 102.6%、S_CO2 98.1%、B 95.6%、Fig5 t=13→14 的 +6.40 K 阶跃、Exp2_Dynamic 659 数据行，均与 CSV 一致，未发现参考值与验收条件相互矛盾。剩余扣分点只有“≥2 条互斥解释”“写到什么程度”这类文字判断项，无法机器判定，需要评审者自行把握。 | pack/acceptance.md:3-9,13-27,32-45,51-55,62-76,88-113; pack/private/reference.md:14-31,70-77,114-122; pack/stages/2/public/data/Exp3_Steady_State.csv:2,24; pack/stages/3/public/data/Exp2_Dynamic.csv:650-660; pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv:15-16 |
| 题目区分度 | 15 | 3 | 本题基于一次具体实验数据（Zenodo 17358086，4 组稳态 + 4 组动态 + Fig5 吹扫时长），并非把某个模板参数换成新数值；任务骨架是“出口测量能否代表床内”，由内标口径、热点、启动过冲三条互相牵引的线索组成，还带有“不得编造缺失量、不得把推断写成表内事实、n=1 不得宣称显著”的认知纪律要求，与一般只改条件下参数的题包形态区别较大。扣分因为没有可见的同批题包清单，无法直接横向核验，只能根据题包内部特征判断；同时题包的重心落在同一张稳态表、同一个公式链（r_j=y_j/y_N2、Δr、B、S）上，如果同批题包也以固定床 CO2 甲烷化或同类质量平衡为主题，区分度就会明显下降，题包本身没有提供可自证区分度的定位说明。 | pack/task.md:1-8,20-21,34-41; pack/provenance.md:3-20,30-40 |

关键问题：
- [major] 公开的 data_notes 会提前给出 acceptance.md 中被评分的结论，把“由数据推出结论”变成“照抄说明文件”。具体有四处：(1) stage1 notes 已经给出 Exp1 两个 ∑y 值和“报告时应把 ∑y 偏离 1 与碳摩尔分数 C 沿床升高分开讨论”；(2) stage2 notes 直接给出四个文件的全部 ∑y 数值，并写出结论：“这是质谱总量闭合/标定误差，与‘碳摩尔分数 C 沿床升高’的口径效应是两回事”，而这正是 acceptance.md 阶段 1 第一条的判分点（把 ∑y 偏离 1 归因于反应本身即为不通过）；(3) stage3 notes 已经给出 Fig5 四条曲线 t=13→14 s 的 +6.4…+11.5 K 阶跃、t=0 不是切换前一刻，以及“25 s 曲线停在 635.05 K，与它的 T_max 同值（即该条件没有独立于平台的峰）”，而这正是阶段 3 的核心机制论证所要求的内容；(4) stage2 第 6 问的“提示：稳态剖面是启动过程的终态吗？”直接预告了阶段 3 的推翻方向。净效果是：若干高权重判断提前给出，题包作为多轮协作任务，其纠偏压力被削弱。（证据：pack/stages/1/public/data/data_notes.md:24-26；pack/stages/2/public/data/data_notes_stage2.md:20-22；pack/stages/3/public/data/data_notes_stage3.md:43-45；pack/stages/2/goal.md:27-28；对比 pack/acceptance.md:13-18,97-103；建议：data_notes 只保留列定义、单位、网格、缺失项和核对无误的行数、列数描述，删去所有结论性句子（∑y 的归因、C 升高属于口径效应的解释、阶跃幅度与时刻、25 s 无独立峰、t=0 不是切换前一刻等）。把 Exp1 的 ∑y 具体数值从 notes 中移除（它在 CSV 里，可以自行计算），并删除阶段 2 goal 中关于稳态终态的提示括号，改为中性的“写出阶段 3 要检验的预测”。）
- [minor] acceptance.md 中有一类条目不包含可机械核验的数值，而是判断“写得到不到位”：例如“给出 ≥2 条互斥解释”“说明本数据只能排除/相容到什么程度”“不得写成已证结论”“不得写‘严格单调回落’”。这类条目只能靠评审者阅读文字判断，容易出现同一份报告评分不一致，也可能诱导做题者堆砌结论性短语，而不是真正进行分析。（证据：pack/acceptance.md:43-45,97-103,110-113；建议：尽量把这类要求改写成可数、可判定的句式：例如“至少列出 A、B 两个假设，并对每个假设指出至少一个本数据中可对照的数值，再写明两个假设在本数据中能否互相区分”；再对出现“严格单调”的字样设定明确的禁用条件。）
- [minor] 阶段 2 第 1 问是阶段 1 第 1–4 问在 4 次实验上的重复，同一套公式链（∑y、X_direct、X_N2、S_CH4、B、T_max、z_hot）按实验逐次展开。虽然第 2–5 问引入了真正的对照组（Exp2 vs Exp4 中混杂的流量与传热）、设定值对照和 S>100% 的定义问题，但第 1 问本身只增加了数据行数。（证据：pack/stages/1/goal.md:11-24；pack/stages/2/goal.md:12-14；pack/acceptance.md:31-38；建议：把阶段 2 第 1 问压缩为“更新证据表”，并明确要求报告哪些是四组实验都复现的数值、哪些有例外；把省出的写作预算转到第 2、4 问的对照与前提检验上。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 审计脚本重算并复现了参考答案的全部关键数值：∑y（Exp1 1.0017/0.9947，四稳态 0.9799–1.0052）、C 相对变化 +7.9/+17.2/+10.4/+11.1%、X_direct/X_N2 与 +4.5/+5.2/+3.8/+4.2 pp 偏差、S_CH4 96.6/98.9/102.6/98.5%、B 97.7/100.5/95.6/100.9%、S_CO2(Exp3)=98.1%、Δr_CO(Exp3)=−0.00119 与 r_CO 0.00211→0.00092、T0/Tmax/z_hot/T1/跨度、4 组动态 T_peak 与过冲 +3.23/+2.00/+2.20/+0.47 K、Cycle 1 T 最大点与 z、出口 y_CH4 首值与最大@Cycle、末 Cycle 出口 vs 稳态出口（Exp1 −15.5/−12.4/−15.5%、Exp3 0.0%、Exp4 +0.5/+0.7/+0.9%）、Exp2 659 行/13 列/无 T_dev/缺 cycle55 z=1.00、Fig5 T(0)/T(13)/T_max@14 s/T(80)/Δ 与 1 s 阶跃 +6.40/+8.30/+9.70/+11.50，均落在 acceptance 容差内。仅 Fig5 25 s 平台起点表述不精确，不影响数值。 | audit/verify_reference.py; audit/extra_check.py; audit/fig5_trace.py; pack/stages/1/public/data/Exp1_Steady_State.csv; pack/stages/2/public/data/Exp2_Steady_State.csv; pack/stages/2/public/data/Exp3_Steady_State.csv; pack/stages/2/public/data/Exp4_Steady_State.csv; pack/stages/3/public/data/Exp1_Dynamic.csv; pack/stages/3/public/data/Exp2_Dynamic.csv; pack/stages/3/public/data/Exp3_Dynamic.csv; pack/stages/3/public/data/Exp4_Dynamic.csv; pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv |
| 引用可追溯 | 25 | 4 | 每个关键数字都能定位到具体文件、列、z 行或 Cycle：稳态取 z=0.00/1.00 行，z_hot 0.18/0.15/0.12/0.21 均为文件内实际网格局点；动态峰值可定位到实验、Cycle、z；Exp3 CO 数值可追到 r_CO 0.00211→0.00092；Fig5 数值可追到 time 列 t=0/13/14/80。非数值陈述（顺序扫描、Cycle 非时间、动态无 y_N2）在 data_notes_stage3.md 中有明确记载。仅 Fig5“t≥66 s 平台”一处需改为 t≥42 s。 | audit/verify_reference.py; pack/stages/3/public/data/data_notes_stage3.md; pack/stages/1/public/data/data_notes.md; pack/stages/2/public/data/data_notes_stage2.md |
| 数据完整性 | 20 | 4 | 独立核对：4 份稳态文件各 23 行 7 列、z 无重复、无空单元格、z 范围 0–1；动态文件 Exp1/3/4 各 660 行 14 列，Exp2 为 659 行 13 列（缺 T_dev 与 cycle55 z=1.00 行），每 Cycle 12 个 z 点，动态 z 网格（12 点）与稳态（23 点）不同；动态无 y_N2；Fig5 81 行 t=0…80 s、四列。所有缺测、缺列和网格差异均与 provenance.md、data_notes_stage3.md 一致，参考答案逐项点名，未插值或把缺失当 0。 | audit/verify_reference.py; audit/extra_check.py; pack/provenance.md |
| 来源与许可 | 15 | 4 | provenance.md 与 task.md 给出 Zenodo record 17358086（concept 17358085）、DOI 10.5281/zenodo.17358086、记录页 URL、revision 4、发布时间、zip 字节数、SHA256 与 md5 双校验和、作者 ORCID、论文 DOI 10.1002/cctc.202501636、许可 CC-BY-4.0 及 isSupplementTo 关系；三份 data_notes 均重复 DOI/许可。派生说明明确仅制表符→逗号转写，无取整、插值或增删；experiment_conditions.csv 明确标为 Zenodo 元数据转录而非源 txt 列。仅校验和本身无法在只读题包内复核（源 zip 不在 pack）。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_notes.md; pack/stages/2/public/data/experiment_conditions.csv |
| 不确定性与局限 | 10 | 4 | 参考答案显式标注不确定与不可判定：∑y 偏离 1 归为质谱标定误差而非 N2 富集，并入 y_H2O 缺失、干湿基口径未记录；动态明示 Cycle 内 12 点顺序扫描导致的时间混叠、无时间戳或扫描耗时，T_peak 与 z 只作扫描网格表观值；Exp4 过冲依赖基线定义，并列 13 处回升与 cycle41 643.75 K；Fig5 指出 t=13→14 s 的 1 s 阶跃意味着切换/测温伪影未排除，列 6 项混杂与可执行后续实验；Exp3 102.6% 说明是产物归一与 B<100% 共同结果并给出 S_CO2=98.1%；末 Cycle 不一致给出 ≥2 种原因；局限清单 9 条覆盖全部缺失量，无统计显著表述。 | pack/private/reference.md; pack/acceptance.md |

关键问题：
- [minor] Fig5 中 25 s 曲线的平台起点表述不精确：参考答案（及 data_notes_stage3.md）写“t≥66 s 的平台同为 635.05 K”，但 T_25s 在 t=14 s 升至 635.05 K 后回落至 634.55 K（t=20 s），自 t=42 s 起才稳定在 635.05 K 并持续到 t=80 s。数值（平台值 635.05 K 等于 T_max）与“25 s 条件没有独立于平台的峰”的结论仍成立，但低估了回落与回升过程。（证据：audit/fig5_trace.py 与 audit/fig5_25s.py 输出 T_25s：t=14→635.05，t=20→634.55，t=42→635.05，t=42–80 恒为 635.05；pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv；建议：改为“25 s 曲线在 t=14 s 升至 635.05 K、回落至 634.55 K（t=20 s），并在 t≥42 s 回到且保持 635.05 K，与平台同值”；同步修正 data_notes_stage3.md。）
- [minor] provenance.md 给出 Datasets.zip 的 SHA256/md5 与字节数，但只读题包不含该 zip，审计无法独立复核校验和与“CSV 与源 txt 逐行逐格一致”的声明。（证据：pack/provenance.md 第 18–20、26–29 行；pack 内仅含派生 CSV；建议：若条件允许，将 Datasets.zip 或 SHA256SUMS.txt 一并纳入审计材料；或不要把校验和列为可审计证据。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "Exp1 ∑y z=0 1.0017、z=1 0.9947；四稳态文件 0.9799–1.0052",
      "reference": "1.0017 / 0.9947; 0.9799–1.0052",
      "recomputed": "1.0017 / 0.9947; Exp2 0.9799/0.9939, Exp3 1.0040/0.9877, Exp4 1.0052/0.9941",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv; pack/stages/2/public/data/Exp2_Steady_State.csv, Exp3_Steady_State.csv, Exp4_Steady_State.csv"
    },
    {
      "claim": "Exp1 y_N2 0.749501→0.818795",
      "reference": "0.749501 → 0.818795",
      "recomputed": "0.749501 → 0.818795",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 碳摩尔分数 C 0.051964→0.056094 (+7.9%)",
      "reference": "0.051964 → 0.056094, +7.9%",
      "recomputed": "0.051964 → 0.056094, +7.9%",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 X_direct 46.7%、X_N2 51.2%、差 +4.5 pp",
      "reference": "46.7 / 51.2 / +4.5 pp",
      "recomputed": "46.7 / 51.2 / +4.5 pp",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 Δr_CH4 0.03344、Δr_CO 0.00119、Δr_CO2 −0.03545；S_CH4 96.6%、B 97.7%",
      "reference": "0.03344 / 0.00119 / −0.03545; 96.6% / 97.7%",
      "recomputed": "0.03344 / 0.00119 / −0.03545; 96.6% / 97.7%",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 T(0) 593.40、Tmax 595.80 @ z=0.18、T(1) 588.74、dT_max +2.40、跨度 7.06、T1−T0 −4.66",
      "reference": "593.40 / 595.80@0.18 / 588.74 / +2.40 / 7.06 / −4.66",
      "recomputed": "593.40 / 595.80@0.18 / 588.74 / +2.40 / 7.06 / −4.66",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "阶段 2 汇总表 Exp2–4（T0/Tmax/z_hot/dT_max/T1/X_N2/X_direct/偏差/S_CH4/B/C%/跨度）",
      "reference": "Exp2 635.56/639.49/0.15/+3.93/627.60/69.1/63.9/+5.2/98.9/100.5/+17.2/11.89；Exp3 677.51/681.74/0.12/+4.23/666.29/73.1/69.3/+3.8/102.6/95.6/+10.4/15.45；Exp4 635.21/642.77/0.21/+7.56/629.31/60.1/56.0/+4.2/98.5/100.9/+11.1/13.46",
      "recomputed": "全部逐值相等（verify_reference.py steady() 输出）",
      "status": "matched",
      "source": "pack/stages/2/public/data/Exp2_Steady_State.csv, Exp3_Steady_State.csv, Exp4_Steady_State.csv"
    },
    {
      "claim": "Exp3 Δr_CO −0.00119、r_CO 0.00211→0.00092、入口 y_CO 0.001588 为四次最高、S_CO2 98.1%",
      "reference": "−0.00119; 0.00211→0.00092; 0.001588; 98.1%",
      "recomputed": "−0.00119; 0.00211→0.00092; 0.001588（Exp1/2/4 为 0.000091/0.000159/0.000721）; S_CO2=98.1%",
      "status": "matched",
      "source": "pack/stages/2/public/data/Exp3_Steady_State.csv"
    },
    {
      "claim": "Exp2 vs Exp4：X_N2 69.1→60.1、Tmax +3.28 K、z_hot 0.15→0.21、dT +3.93→+7.56",
      "reference": "−9.0 pp; +3.28 K; 0.15→0.21; +3.93→+7.56",
      "recomputed": "60.1−69.1=−9.0 pp; 642.77−639.49=+3.28 K; 0.15→0.21; +3.93→+7.56",
      "status": "matched",
      "source": "pack/stages/2/public/data/Exp2_Steady_State.csv, Exp4_Steady_State.csv"
    },
    {
      "claim": "标称设定值 vs 实测 T(0)：+0.40/+2.56/+4.51/+2.21 K",
      "reference": "+0.40 / +2.56 / +4.51 / +2.21",
      "recomputed": "593.40−593=0.40; 635.56−633=2.56; 677.51−673=4.51; 635.21−633=2.21",
      "status": "matched",
      "source": "pack/stages/2/public/data/experiment_conditions.csv"
    },
    {
      "claim": "动态 T_peak/Cycle/z/准稳态基线/过冲",
      "reference": "Exp1 599.05/7/0.18/595.82/+3.23; Exp2 641.68/5/0.18/639.68/+2.00; Exp3 683.48/5/0.12/681.28/+2.20; Exp4 644.15/6/0.18/643.68/+0.47",
      "recomputed": "全部逐值相等",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp1_Dynamic.csv, Exp2_Dynamic.csv, Exp3_Dynamic.csv, Exp4_Dynamic.csv"
    },
    {
      "claim": "Cycle 1 T 最大点：Exp1 590.08@z0.00、Exp2 628.98@0.65、Exp3 668.38@0.41、Exp4 628.58@0.12",
      "reference": "590.08@0.00 / 628.98@0.65 / 668.38@0.41 / 628.58@0.12",
      "recomputed": "590.08@0.0 / 628.98@0.65 / 668.38@0.41 / 628.58@0.12",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp1_Dynamic.csv, Exp2_Dynamic.csv, Exp3_Dynamic.csv, Exp4_Dynamic.csv"
    },
    {
      "claim": "出口 y_CH4 Cycle1 与最大@Cycle",
      "reference": "0.0006/0.0275@51; 0.0006/0.0396@53; 0.0003/0.0408@55; 0.0005/0.0325@55",
      "recomputed": "全部逐值相等",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp1_Dynamic.csv, Exp2_Dynamic.csv, Exp3_Dynamic.csv, Exp4_Dynamic.csv"
    },
    {
      "claim": "末 Cycle 出口 vs 稳态出口：Exp1 −15.5/−12.4/−15.5%，Exp3 0.0%，Exp4 +0.5/+0.7/+0.9%",
      "reference": "同上",
      "recomputed": "Exp1 0.1012/0.0242/0.0231 vs 0.1198/0.0276/0.0274 → −15.5/−12.4/−15.5%；Exp3 0.0/0.0/−0.0%；Exp4 +0.5/+0.7/+0.9%",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp1_Dynamic.csv, Exp3_Dynamic.csv, Exp4_Dynamic.csv 与对应稳态文件 z=1.00 行"
    },
    {
      "claim": "Exp2_Dynamic 659 行、13 列、无 T_dev、缺 cycle55 z=1.00；动态无 y_N2；动态 12 点 vs 稳态 23 点",
      "reference": "659 行/13 列/无 T_dev/缺 cycle55 z=1.00",
      "recomputed": "rows 659, ncols 13, has_Tdev False, has_cycle55_exit False, has_y_N2 False; 12 z 点 vs 稳态 23 行",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp2_Dynamic.csv"
    },
    {
      "claim": "Exp4 峰后 13 处回升、cycle41 回到 643.75 K；Exp1/2/3 峰后回升 ≤0.07 K",
      "reference": "13 处; 643.75 K; ≤0.07 K",
      "recomputed": "13 处; cycle41=643.75; Exp1 max 0.033, Exp2 0.033, Exp3 0.067 K",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp1_Dynamic.csv, Exp2_Dynamic.csv, Exp3_Dynamic.csv, Exp4_Dynamic.csv"
    },
    {
      "claim": "Fig5 T(0)/T(13)/T_max@14 s/T(80) 与 T_max−T(13)",
      "reference": "T0 628.45/628.75/628.85/628.75; T13 628.65/629.15/629.25/628.95; Tmax 635.05/637.45/638.95/640.45 @14; T80 635.05/635.15/634.95/634.95; dT +6.40/+8.30/+9.70/+11.50",
      "recomputed": "全部逐值相等；极差 0.40/0.60/0.20/5.40 K；1 s 阶跃 6.40/8.30/9.70/11.50 K",
      "status": "matched",
      "source": "pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv"
    },
    {
      "claim": "25 s 曲线在 t≥66 s 的平台同为 635.05 K",
      "reference": "t≥66 s 平台 = 635.05 K",
      "recomputed": "t=14 达 635.05，t=20 回落至 634.55，自 t=42 起恒为 635.05 至 t=80（平台值正确，起点应更早）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv"
    },
    {
      "claim": "Datasets.zip SHA256 a584257d… 与源 txt 逐值一致",
      "reference": "SHA256 a584257d4caecb93128a3619d88a27d612bf5e1bfb457353c4de2208259f766c",
      "recomputed": "无法复核（pack 内无源 zip）",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/extra_check.py",
    "audit/fig5_trace.py",
    "audit/fig5_25s.py"
  ],
  "limitations": "① 只读题包不含 source_data/Datasets.zip 与 zenodo_record.json，无法独立核对校验和、CC-BY 元数据字段及 CSV 与源 txt 逐格一致的派生声明；② 无法从 pack 内容验证每 Cycle 12 点是顺序扫描、无时间戳这一操作事实，只能采信 data_notes_stage3.md 的记载（CSV 本身不含时间戳）；③ 无文献或 SI 可访问，无法判断 102.6% 选择性等是源数据真实噪声还是转写错误；④ 重算按浮点原样复算，未做误差传播（数据本身无误差棒）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-5ca24c9e7308f0b7fcbcbafd62a0c8efd8bb43fbe309f8a13c4512479550452c`
- 科研协作设计专家：`local-0ec70d09ebf2f2fce87ede85f2d21876c94c06d7139e995b4ca8d3f883b26eba`
- 证据审计专家：`local-cd233ab6ca3882e71fbd2be9f5176660bf903bf0737853a189237bdf6a80dedf`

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
