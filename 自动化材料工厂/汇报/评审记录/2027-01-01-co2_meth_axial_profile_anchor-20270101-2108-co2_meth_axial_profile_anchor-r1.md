# 题包评审报告：co2_meth_axial_profile_anchor / 20270101-2108-co2_meth_axial_profile_anchor-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T21:11:22+08:00 · 完成：2027-01-01T21:11:22+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 62.5 | revise | 数据复算基本可靠、研究问题可证伪，但干基与 H2O 条件、动态扫描的时序混叠和 Fig5 机制归因存在关键科学缺口，需修订后再通过。 |
| 科研协作设计专家 | 96.25 | pass | 三阶段由稳态自洽→多条件与条件元数据→动态阶跃与吹扫时长自然递进，新证据在每阶段都直接检验上一阶段的预测并推翻结论（尤其启动过冲与 Fig5 端点重合），所有验收数值经 CSV 抽查可复算且与参考答案一致，仅有三处措辞/对齐层面的小瑕疵。 |
| 证据审计专家 | 100.0 | pass | 参考答案的全部关键数值、行数、缺口与趋势均可由公开 CSV 用独立标准库脚本复现（唯一瑕疵是 Exp4 峰后“单调回落”措辞不严），引用可定位、数据完整性与来源许可（Zenodo 17358086 / DOI 10.5281/zenodo.17358086 / CC-BY-4.0 / 论文 DOI 10.1002/cctc.202501636）均明确，局限与 |

- **总分：86.25 / 100**（三角色等权平均，最低角色 62.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 研究问题真实且可证伪：直接 y 口径与 N2 内标口径、热点、稳态与启动过冲、吹扫时长均有明确比较对象和可推翻判据；但总问题“出口能否代表床内”表述偏宽，部分机制性结论（表面预吸附、排除测温伪影）超出数据可判定范围。 | pack/task.md#核心问题; pack/stages/1/goal.md#要回答的问题; pack/stages/3/goal.md#要回答的问题 |
| 量纲、单位与条件 | 25 | 2 | K、摩尔分数、L/h、s、无量纲 z 基本标注完整，设定温度与实测温度区分清楚，也明确标注了装量、粒径、压力、流量基准等缺失；但 CO2 甲烷化生成 H2O，所有数据仅有五组分且未声明干基或水冷凝脱除，因而“∑y 闭合”和“总摩尔数下降”缺少关键浓度基准，浓度条件不完整。 | pack/stages/1/public/data/data_notes.md#文件; pack/stages/2/public/data/data_notes_stage2.md#关于 experiment_conditions.csv; pack/stages/1/public/data/Exp1_Steady_State.csv; pack/acceptance.md#阶段1 |
| 对照与可比性 | 25 | 2 | 四次稳态同为 Ni-Al2O3、同 23 点网格，Exp2/Exp4 同设定温度对照设计合理，并注明 n=1、无误差棒、动态/稳态网格不同、Fig5 条件缺失；但未记录催化剂预处理/还原历史、装量、粒径、床层几何和压力，且动态每 Cycle 的 12 个 z 点是顺序扫描而非同时测量，同 Cycle 内时间混叠直接影响热点与过冲的可比性。 | pack/stages/2/public/data/experiment_conditions.csv; pack/stages/3/public/data/data_notes_stage3.md#动态文件的列; pack/stages/3/public/data/Exp1_Dynamic.csv; pack/provenance.md#源数据未包含 |
| 数据与结论一致性 | 25 | 3 | 主要数值（X_direct/X_N2、T_max/z、过冲、Fig5 T_max 等）可由 CSV 复算，量级与符号基本一致，报告也多次标注 n=1、不可判定和数据缺口；但存在把 ∑y 偏差与 N2 富集混同、将 S>100% 单归因于 Δr_CO<0、用端点重合排除动态测温伪影、把顺序扫描的 Cycle 内最大值当成真实时空峰值等外推。 | pack/private/reference.md#阶段1; pack/private/reference.md#阶段2; pack/private/reference.md#阶段3; pack/stages/2/public/data/Exp3_Steady_State.csv; pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv |

关键问题：
- [major] 未声明干基或水是否脱除：CO2 甲烷化生成 H2O，但所有 CSV 只有 H2/CO2/CH4/CO/N2，题包却把五组分 y 之和当作总摩尔分数，并用“总摩尔数下降、N2 富集”解释 ∑y 与碳摩尔分数变化。N2 富集只解释 C 升高，不解释 ∑y=0.9947/1.0017 偏离 1；该偏离更直接是归一化或标定闭合误差。（证据：pack/stages/1/public/data/data_notes.md#文件；pack/stages/1/public/data/Exp1_Steady_State.csv z=0/1；pack/acceptance.md#阶段1；pack/private/reference.md#阶段1；建议：明确干基（水冷凝或未测）及 ∑y 应闭合到 1；把 C 升高归因于干基总摩尔数下降和 N2 富集，把 ∑y 偏差单列为质谱闭合或标定误差；若无法确认干基，补充 y_H2O 或改用包含水的总摩尔基。）
- [major] 动态每个 Cycle 的 12 个 z 点是顺序扫描，不是同一时刻；在反应前沿快速推进时，Cycle 内 T_max/z 会混入时间漂移。题包用 Cycle 内最大值定义 T_peak、热点 z 和过冲，却只注明 Cycle 不是时间、无扫描耗时，未说明同 Cycle 内时间混叠会偏置峰值和热点；I_He 惰性示踪剂也未用于核对前沿到达或扫描时序。（证据：pack/stages/3/public/data/data_notes_stage3.md#动态文件的列；pack/stages/3/public/data/Exp1_Dynamic.csv Cycle 1/5/7；pack/acceptance.md#阶段3；pack/private/reference.md#阶段3；建议：把 T_peak/热点 z 标为扫描网格表观峰值，增加同 Cycle 内时间混叠的误差讨论；用 I_He 信号或进料切换时刻估计扫描耗时和前沿到达，给出热点位置与过冲的不确定度；不要据此声称唯一空间热点或唯一机理。）
- [major] Fig5 只用起点/终点温度重合排除“测温伪影”，但四条曲线在 t=13→14 s 出现 6–12 K 的 1 s 阶跃，且 Fig5 无实验号、测点、进料记录；端点重合只约束静态偏移，不能排除进料切换瞬间的动态测温或气体组成伪影。T(0) 取 t=0 也不是切换前一刻（切换约在 14 s）。（证据：pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv t=13/14/80 s；pack/stages/3/public/data/data_notes_stage3.md#Figure5；pack/acceptance.md#阶段3；pack/private/reference.md#阶段3；建议：改为“起始温度或静态标定不能单独解释”，保留动态响应和切换伪影为未排除；用 t=13 s 的切换前温度重算；增加空白切换（非反应进料）和同测点重复实验，以量化阶跃伪影。）
- [minor] Exp3 的 S_CH4=102.6% 被单归因于 Δr_CO<0，但该选择性分母只含 CH4+CO，不含 4.4% 的碳闭合缺口；按消耗 CO2 定义 S=Δr_CH4/Δr_CO2≈98.1%，不超过 100%。>100% 是“检出产物归一”定义与 B=95.6% 共同造成，不能把 102.6% 直接当作 CO 误差的独立证据（Δr_CO≈-1.19e-3 本身才支持 CO 噪声较大）。（证据：pack/stages/2/public/data/Exp3_Steady_State.csv z=0/1；pack/acceptance.md#阶段2；pack/private/reference.md#阶段2；建议：明确 S 的分母定义，并同时报告基于 CO2 消耗的 S≈98.1% 与 B=95.6%；把 >100% 解释为产物归一、闭合缺口与 Δr_CO<0 的合成结果，CO 定量误差结论只用 Δr_CO 量级支持。）
- [minor] 缺少催化剂预处理/还原历史和装量、粒径、床层几何、压力；四实验仅记录 Ni-Al2O3、设定温度和流量，无法确认四次实验及稳态/动态是否为同一装填和活化状态。题面列了多数缺失量，但未把还原/预处理历史列入，Exp2 与 Exp4 的流量对照仍可能混入装填或活化差异。（证据：pack/stages/1/public/data/data_notes.md#该次实验的标称条件；pack/stages/2/public/data/experiment_conditions.csv；pack/provenance.md#源数据未包含；pack/task.md#约束；建议：把预处理/还原历史、time-on-stream 与装填同一性列为缺失条件；在解释流量和温度效应前明确这些混杂，或补充实验记录。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段是逐层递进，而不是同一件事反复做：阶段 1 只看 Exp1 这一条剖面，做自检和两种转化率口径的对比，并要求给出“可证伪预测”；阶段 2 加入 Exp2–4 与标称条件表，用同温不同流量（Exp2 与 Exp4）的对照去检验阶段 1 的预测，并引入新的分析轴：设定值与实测入口温度的差异、内标口径的前提与一致性证据、S_CH4=102.6% 的成因；阶段 3 换成动态阶跃数据与 Fig5 吹扫时长，直接检验阶段 2 提出的“稳态剖面即启动终态”这一预测，并上升到机理归属问题。阶段 2 第 1 问确实把阶段 1 的指标在 4 次实验上重算了一遍，但这是检验阶段 1 预测的必要步骤，并且阶段 2 另有别的发现，所以不算重复。 | pack/stages/1/goal.md:第5问要求写2条可证伪预测; pack/stages/2/goal.md:第2问 Exp2 vs Exp4 对照、第6问把预测指向阶段 3; pack/stages/3/goal.md:第1-2问动态过冲、第4问吹扫时长机制判别 |
| 新证据能改变下一步 | 25 | 4 | 每阶段的新数据都会迫使研究者修正结论，而且修正的路径被题面显式挂钩：阶段 1 对“偏差是否系统、热点位置如何随温度移动”的预测，在阶段 2 被 4/4 同号（+3.8…+5.2 pp）与 z 0.18→0.15→0.12 证实；同时 experiment_conditions.csv 的设定值与实测 T(0) 相差 +0.4…+4.5 K，迫使研究者放弃“直接把设定值当入口温度”的做法；Exp3 的 Δr_CO<0 迫使研究者对“选择性≈100%”的结论加限定。阶段 3 则直接推翻阶段 2 的核心预测：4 次实验全为正过冲（+0.47…+3.23 K），稳态剖面只是终态而不是最高点；此外 Exp1 末 Cycle 出口与稳态出口相差 −15.5%，迫使研究者解释不一致；Fig5 的 T_max 极差 5.4 K 而端点差仅 0.4/0.2 K，迫使研究者排除热状态与测温伪影，并列出混杂与后续实验。新证据确实改变了下一步研究，而不只是新增数据点。 | pack/stages/2/goal.md:第3问设定值 vs 实测、第5问选择性超100%; pack/acceptance.md:阶段3“三阶段结论表…被推翻或修正：‘稳态剖面就是启动过程最高温度’”; pack/private/reference.md:阶段 2“阶段 3 预测示例…实测 +0.47…+3.23 K，被推翻” |
| 可交互完成性 | 20 | 4 | 所有交付物都能只用标准库读 CSV 复算：公式在题面里给出（X_direct、X_N2、S_CH4、B），1 需要汇总量（准稳态基线）的定义写在阶段 3 goal 第 1 问里，缺失量（装量/粒径/压力/扫描耗时/误差棒）已在 data_notes 三份文件里逐条声明，不会卡在拿不到的数据上。我抽查了 Exp1/Exp2/Exp3/Exp4 稳态与动态的关键行，acceptance 中列出的数值都能由公开 CSV 直接算出（如 Exp1 T_peak 599.05@cycle7/z0.18、Exp4 644.15@cycle6/z0.18 都在文件里）。工作量偏重（阶段 3 六问约十余个数值加三张汇总表），但一轮脚本加一份报告就能覆盖，有限轮次可完成。唯一摩擦点是 acceptance 要求写出“床层先被惰性气置换”，而题面只问了“首批反应信号出现在哪个 Cycle/z”，虽然动态文件确实有 I_He(A) 示踪列可用，但题面没有指向它，正确报告可能不点明这层因果。 | pack/stages/3/goal.md:第1问给出准稳态基线定义; pack/stages/3/public/data/data_notes_stage3.md:列定义、缺失 y_N2、Exp2 659 行; pack/stages/3/public/data/Exp1_Dynamic.csv:1 行表头含 I_He(A) 与 *_dev; pack/acceptance.md:阶段3“必须写成‘床层先被惰性气置换、反应前沿到达后才升温’” |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎逐项可以程序化检查：给出了带容差的数值表（温度 ±0.1 K、摩尔分数 ±0.0005、转化率 ±0.2 pp）、必须列出的缺测项清单、报告的固定要素（三阶段结论表、≥5 条局限、Zenodo/DOI/CC-BY-4.0 引用）、交付物路径（submission/report.md + evidence/ 汇总 CSV + 只读 data/ 的复现代码）。我用 CSV 复核了 acceptance 中的关键值（∑y 1.0017/0.9947、X_direct 46.7%、X_N2 51.2%、Exp3 S=102.6%、Fig5 T_max 635.05/637.45/638.95/640.45 与 T(0)/T(80 s) 极差 0.4/0.2 K），与 private/reference.md 一致，没有发现题面、验收与参考答案之间的矛盾。扣分点只有两处措辞可检查性略弱：第 88-91 行的“实测量热随启动过冲 +0.5…+3.2 K”表述费解，并且与表中 +0.47…+3.23 的舍入不一致；Fig5 的 25 s 曲线在 t≥66 s 平台也等于 T_max，而“四次都在 t=14 s”没有说明取首次出现，可能造成判分歧义。 | pack/acceptance.md:开头容差段与阶段 2 汇总数值表; pack/acceptance.md:阶段3“T_max = 635.05 / 637.45 / 638.95 / 640.45 K（四次都在 t = 14 s）”; pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv:68-82 行 T_25s 平台为 635.05; pack/acceptance.md:阶段3结论表“实测量热随启动过冲 +0.5…+3.2 K” |
| 题目区分度 | 15 | 3 | 就题包自身看，区分度强：数据来自一个特定的 Zenodo 记录（17358086）与特定论文；核心问题是“出口浓度测量能否代表床层内部”，这件事由该数据集的特殊缺陷（∑y 不闭合、内标富集、Exp3 Δr_CO<0、Exp2 缺 cycle 55 出口行、动态无 y_N2、Fig5 条件未记录）所决定，换一批参数无法复现这些判定要求，在同类题中不容易被参数化替代。扣分在于：本工作区只有当前 pack/，无法比对同批其他题包，因此不能独立验证它在批次层面的重复度；此外三阶段都以同一份稳态/动态 CSV 的口径核对为主线，若同批存在其他“轴向剖面+热点”题，仍可能显得主题相近。 | pack/provenance.md:Zenodo record 17358086 与“质量已知问题”段; pack/task.md:核心问题“出口浓度测量能否代表床层内部？”; pack/acceptance.md:阶段1 ∑y/内标偏差、阶段2 Exp3 102.6%、阶段3 Exp2 缺行 |

关键问题：
- [minor] acceptance 要求报告写明“床层先被惰性气置换、反应前沿到达后才升温”，但阶段 3 goal 第1问只要求指出首批反应信号出现的 Cycle/z（只用出口 y_CH4 与 T 的轴向分布），从未提示使用动态文件里的 I_He(A) 示踪列，题面与验收在这一点上不对齐。（证据：pack/acceptance.md:阶段3“首批反应信号…必须写成‘床层先被惰性气置换、反应前沿到达后才升温’”；pack/stages/3/goal.md:第1问；建议：在阶段 3 goal 第1问补一句“动态文件含 I_He(A) 示踪信号，可用它判断床层置换阶段”，或者把 acceptance 的强制措辞降为“须给出置换/前沿到达到升温的依据（可用 y_CH4 或 I_He）”。）
- [minor] Fig5 的 25 s 曲线在 t≥66 s 的平台上同样等于 T_max（635.05 K），acceptance 直接断言“四次都在 t = 14 s”但没有说明取首次出现，可能让正确报告（例如报出平台也取到 635.05）被判错，或与“峰值后单调回落”的叙述冲突。（证据：pack/acceptance.md:阶段3“T_max = 635.05 / 637.45 / 638.95 / 640.45 K（四次都在 t = 14 s）”；pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv:68-82 行 T_25s 恒为 635.05；建议：改为“T_max 的首次出现时刻为 t = 14 s（25 s 曲线在 t≥66 s 回落并停在同一数值 635.05 K，可视为平台）”。）
- [minor] acceptance 结论表中“实测量热随启动过冲 +0.5…+3.2 K”表述不清（应为“实测温度随启动过冲”），并且与同一文档表内的 +0.47…+3.23 K 舍入范围不一致，判分时容易产生歧义。（证据：pack/acceptance.md:阶段3“实测量热随启动过冲 +0.5…+3.2 K”与阶段 3 动态汇总表“+3.23 / +2.00 / +2.20 / +0.47”；建议：统一为“实测温度启动过冲 +0.47…+3.23 K（4/4 为正）”，并修正笔误。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本重算从公开 CSV 复现了参考答案的全部关键数值，且在验收容差内：阶段 1/2/3 的 ∑y、y_N2、C 相对变化、X_direct/X_N2/偏差 pp、S_CH4、碳闭合、T(0)/T_max/z_hot/T(1)/跨度、设定值 vs 实测 T(0)、动态 T_peak/Cycle/z/准稳态基线/过冲、Cycle 1 峰值点与出口 y_CH4、末 Cycle 出口相对稳态出口偏差（Exp1 −15.5/−12.4/−15.5%，Exp3 0.0%，Exp4 +0.5/+0.7/+0.9%）、Fig5 四条曲线的 T0/T_max@14 s/T80/ΔT 全部逐位吻合。唯一用词瑕疵是“随后单调回落”：Exp4 峰值后并非严格单调（如 643.32@17→643.75@41），但按验收明确给出的“最后 3 个 Cycle 最大值中的最大者”定义，基线 643.68 与过冲 +0.47 K 仍复现。 | pack/stages/1/public/data/Exp1_Steady_State.csv; pack/stages/2/public/data/Exp2_Steady_State.csv; pack/stages/2/public/data/Exp3_Steady_State.csv; pack/stages/2/public/data/Exp4_Steady_State.csv; pack/stages/3/public/data/Exp1_Dynamic.csv; pack/stages/3/public/data/Exp2_Dynamic.csv; pack/stages/3/public/data/Exp3_Dynamic.csv; pack/stages/3/public/data/Exp4_Dynamic.csv; pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv; audit/verify_reference.py; audit/check_post_peak.py |
| 引用可追溯 | 25 | 4 | 每个关键数值都锚定到具体文件 + 稳态 z=0/z=1 行或动态 Cycle+z 点，可独立定位：如 Exp3 的 r_CO 0.00211→0.00092、入口 y_CO=0.001588、Exp2 缺 cycle 55 z=1.00 行、Fig5 峰值 t=14 s 等均能一击命中。小瑕疵：参考文件引用的 evidence/reference_recompute.py、analyze.py 未出现在本题包 pack/ 中，读者只能靠 public CSV 自行复算（我已用 audit/verify_reference.py 完成），不影响数值可核性。 | pack/private/reference.md; audit/verify_reference.py; audit/check_integrity.py |
| 数据完整性 | 20 | 4 | 行数/列数/网格/缺口与 provenance 和数据说明一致并由代码确认：稳态 23 行、z 首末 0.00/1.00、无重复 z；动态 12 点网格、Exp1/3/4 各 660 行 14 列含 T_dev、Exp2 659 行 13 列无 T_dev 且无 cycle 55 出口行（其余 55 个 Cycle 齐全）、四文件均无 y_N2、无重复 (Cycle,z)；Fig5 81 行 t=0..80 步长 1。缺失量（装量/粒径/床层几何/压力/扫描耗时/误差棒）在 reference 与 data_notes 中一致标为缺失，无编造；∑y 0.9799–1.0052 的不闭合被显式披露而不是修补。 | pack/stages/1/public/data/data_notes.md; pack/stages/2/public/data/data_notes_stage2.md; pack/stages/3/public/data/data_notes_stage3.md; audit/check_integrity.py |
| 来源与许可 | 15 | 4 | 题包给出 Zenodo record 17358086（concept 17358085、revision 4、发布日期与文件大小）、DOI 10.5281/zenodo.17358086、记录页 URL、CC-BY-4.0（注明取自 zenodo_record.json 的 license.id，并有核对日期）、论文 DOI 10.1002/cctc.202501636、作者与 ORCID、Datasets.zip 的 SHA256 与 md5、以及派生脚本只做制表符→逗号的逐格转写说明；experiment_conditions.csv 明确标为元数据转录而非原始列。 | pack/provenance.md; pack/task.md; pack/stages/2/public/data/experiment_conditions.csv |
| 不确定性与局限 | 10 | 4 | 参考答案把推断与表内事实分开写，并给出可证伪判据；主动标注不可判定项（绝对动力学参数缺装量/粒径/空速、平衡判断缺热力学/绝热温升、过冲机理纯度、Fig5 条件归属），列出 9 条局限，明确 n=1 不能宣称统计显著，指出 Exp1 末 Cycle 出口与稳态出口 −12…−16% 不一致且列出多种成因不得忽略，Fig5 机制论证先排除“起始热状态/测温伪影”再声明不能排除的混杂并给出可执行后续实验（≥3 重复、换吹扫气 He vs N2 含支持/推翻判据），Exp4 同温不同流量的两种互斥解释也明确写成“不可区分”。 | pack/private/reference.md; pack/acceptance.md; audit/verify_reference.py |

关键问题：
- [minor] 阶段 3 称峰值后“随后单调回落”，但 Exp4 峰后并不严格单调（cycle 17 为 643.32 K，回升到 cycle 41 的 643.75 K，共 13 处小幅上升），且该 643.75 K 略高于用来算过冲的准稳态基线 643.68 K。（证据：audit/check_post_peak.py: Exp4 violations after peak total 13, (17,643.32)->(18,643.35)...(40,643.72)->(41,643.75)；Exp1 3 处（≤0.07 K）、Exp2/Exp3 各 1–3 处。；建议：把“随后单调回落”改为“峰值后基本回落并趋平（存在 ≤0.5 K 的晚期小幅回升）”，并注明过冲值依赖基线定义（按最后 3 个 Cycle 最大值为 +0.47 K；若取峰后全局最大值则为 +0.40 K）。）
- [minor] 参考答案自称“复算脚本见 evidence/reference_recompute.py”，但该脚本不在题包 pack/ 内，做题者/评审无法直接运行该路径。（证据：pack/private/reference.md 第 6 行；pack/ 目录清单无 evidence/ 目录。；建议：删除对题包外脚本路径的依赖表述，或将该复算脚本随题包附上；本审计已用 audit/verify_reference.py 独立复现全部数值。）
- [minor] 碳闭合 B 的算式在文中写成 (Δr_CH4+Δr_CO)/Δr_CO2 = 97.7%，但按 z=1−z=0 的符号约定 Δr_CO2 为负（−0.03545），需用绝对值才得正值；符号约定未显式说明。（证据：audit/verify_reference.py 输出：Exp1 dCO2=-0.03545，|dCO2|=0.03545 → B=97.69%；四实验均同号。；建议：在公式处注明 Δr 取 z=1 减 z=0 或取消耗量绝对值，避免复算者得到 −97.7%。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "Exp1 ∑y z=0 1.0017、z=1 0.9947",
      "reference": "1.0017 / 0.9947",
      "recomputed": "1.00175 / 0.99465",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 y_N2 0.749501→0.818795",
      "reference": "0.749501→0.818795",
      "recomputed": "0.749501→0.818795",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 碳摩尔分数 C 0.051964→0.056094（+7.9%）",
      "reference": "+7.9%",
      "recomputed": "0.051964→0.056094 (+7.9%)",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 X_direct 46.7%、X_N2 51.2%、差 +4.5 pp",
      "reference": "46.7 / 51.2 / +4.5",
      "recomputed": "46.7 / 51.2 / +4.5",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 S_CH4 96.6%、B 97.7%",
      "reference": "96.6 / 97.7",
      "recomputed": "96.57 / 97.69",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "Exp1 T(0)=593.40、T_max=595.80@z=0.18、T(1)=588.74、跨度 7.06",
      "reference": "593.40 / 595.80 / 0.18 / 588.74 / 7.06",
      "recomputed": "593.40 / 595.80 / 0.18 / 588.74 / 7.06",
      "status": "matched",
      "source": "pack/stages/1/public/data/Exp1_Steady_State.csv"
    },
    {
      "claim": "阶段 2 四实验表（T0/Tmax/z/ΔT/T1/X_N2/X_direct/偏差/S/B/C 变化/跨度）",
      "reference": "见 reference.md 表",
      "recomputed": "Exp2 635.56/639.49/0.15/627.60/69.1/63.9/+5.2/98.9/100.5/+17.2/11.89；Exp3 677.51/681.74/0.12/666.29/73.1/69.3/+3.8/102.6/95.6/+10.4/15.45；Exp4 635.21/642.77/0.21/629.31/60.1/56.0/+4.2/98.5/100.9/+11.1/13.46",
      "status": "matched",
      "source": "pack/stages/2/public/data/Exp2-4_Steady_State.csv"
    },
    {
      "claim": "四实验 ∑y 入/出 1.0017/0.9947、0.9799/0.9939、1.0040/0.9877、1.0052/0.9941",
      "reference": "同上",
      "recomputed": "1.00175/0.99465、0.97990/0.99391、1.00399/0.98767、1.00521/0.99406",
      "status": "matched",
      "source": "pack/stages/1-2/public/data/Exp{1-4}_Steady_State.csv"
    },
    {
      "claim": "设定值 vs 实测 T(0) +0.40/+2.56/+4.51/+2.21 K",
      "reference": "+0.40/+2.56/+4.51/+2.21",
      "recomputed": "+0.40/+2.56/+4.51/+2.21",
      "status": "matched",
      "source": "pack/stages/2/public/data/experiment_conditions.csv"
    },
    {
      "claim": "Exp3 r_CO 0.00211→0.00092、入口 y_CO=0.001588、S=102.6%",
      "reference": "0.00211→0.00092 / 0.001588 / 102.6",
      "recomputed": "0.00211→0.00092 / 0.001588 / 102.57",
      "status": "matched",
      "source": "pack/stages/2/public/data/Exp3_Steady_State.csv"
    },
    {
      "claim": "动态 T_peak/Cycle/z/准稳态基线/过冲 四实验",
      "reference": "599.05@7@0.18/595.82/+3.23；641.68@5@0.18/639.68/+2.00；683.48@5@0.12/681.28/+2.20；644.15@6@0.18/643.68/+0.47",
      "recomputed": "599.05@7@0.18/595.82/+3.23；641.68@5@0.18/639.68/+2.00；683.48@5@0.12/681.28/+2.20；644.15@6@0.18/643.68/+0.47",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp{1-4}_Dynamic.csv"
    },
    {
      "claim": "Cycle 1 T 最大点与出口 y_CH4",
      "reference": "590.08@z=0 / 628.98@0.65 / 668.38@0.41 / 628.58@0.12；出口 0.0003–0.0006",
      "recomputed": "590.08@0.0 / 628.98@0.65 / 668.38@0.41 / 628.58@0.12；0.0006/0.0006/0.0003/0.0005",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp{1-4}_Dynamic.csv"
    },
    {
      "claim": "出口 y_CH4 最大与 Cycle",
      "reference": "0.0275@51、0.0396@53、0.0408@55、0.0325@55",
      "recomputed": "0.0275@51、0.0396@53、0.0408@55、0.0325@55",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp{1-4}_Dynamic.csv"
    },
    {
      "claim": "动态基线与稳态 T_max 差",
      "reference": "595.82/595.80、639.68/639.49、681.28/681.74、643.68/642.77",
      "recomputed": "+0.02 / +0.19 / −0.46 / +0.91 K",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp{1-4}_Dynamic.csv + stages/1-2 Steady"
    },
    {
      "claim": "末 Cycle 出口 vs 稳态出口",
      "reference": "Exp1 −15.5/−12.4/−15.5%；Exp3 0.0%；Exp4 +0.5/+0.7/+0.9%；Exp2 缺 cycle55 z=1.00",
      "recomputed": "Exp1 −15.5/−12.4/−15.5%（0.1012/0.0242/0.0231）；Exp3 0.0%；Exp4 +0.5/+0.7/+0.9%；Exp2 cycle55 无 z=1.00 行",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp{1-4}_Dynamic.csv"
    },
    {
      "claim": "Exp2_Dynamic 659 行 13 列无 T_dev",
      "reference": "659 行、13 列、无 T_dev",
      "recomputed": "rows=659, cols=13, has_Tdev=False",
      "status": "matched",
      "source": "pack/stages/3/public/data/Exp2_Dynamic.csv"
    },
    {
      "claim": "Fig5 T(0)/T_max@14 s/T(80 s)/ΔT 与单调性",
      "reference": "628.45/628.75/628.85/628.75；635.05/637.45/638.95/640.45@14 s；635.05/635.15/634.95/634.95；ΔT +6.60/+8.70/+10.10/+11.70；极差 5.40 K 严格单调",
      "recomputed": "同上，峰值均为 t=14 s，极差 5.40 K",
      "status": "matched",
      "source": "pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv"
    },
    {
      "claim": "Fig5 起始温度极差 0.40 K、末端极差 0.20 K",
      "reference": "0.40 / 0.20",
      "recomputed": "0.40 / 0.20",
      "status": "matched",
      "source": "pack/stages/3/public/data/Figure5_Effect_Flushing_Time.csv"
    },
    {
      "claim": "峰值后“随后单调回落”",
      "reference": "单调回落",
      "recomputed": "Exp1/2/3 基本成立（≤0.07 K 抖动）；Exp4 非单调，16 处回升，峰后最大 643.75 K@cyc41 > 基线 643.68 K",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/Exp4_Dynamic.csv"
    },
    {
      "claim": "碱基数据行数：稳态各 23 行、动态 660/659/660/660、Fig5 81 行，无重复键",
      "reference": "同上",
      "recomputed": "23/23/23/23；660/659/660/660；81；无重复 (Cycle,z) 与重复 z",
      "status": "matched",
      "source": "pack/stages/1-3/public/data/*.csv"
    },
    {
      "claim": "许可与 DOI",
      "reference": "Zenodo 17358086, DOI 10.5281/zenodo.17358086, CC-BY-4.0, 论文 DOI 10.1002/cctc.202501636",
      "recomputed": "由 pack/provenance.md 与 task.md 声明（记录含 SHA256 a584257d...）",
      "status": "matched",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_post_peak.py",
    "audit/check_integrity.py"
  ],
  "limitations": "仅基于 pack/ 内 public CSV 做标准库复算，未也无法访问 Zenodo 原始 zip 或论文 SI 核对 SHA256 与期票/元数据转录；无法验证 Zenodo 实际在线状态或许可条款，也无法验证参考文件提到的 author 脚本。动态峰值/过冲依赖“准稳态基线”定义，本审计按验收定义计算；除 Fig5 峰值单调性外未发现数值不符。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-9095ba569a077d6a20fbc473516003d72d15f676e4e4bf3c1bb2fb23b4c5557b`
- 科研协作设计专家：`local-0904e83edb75992b3371f72f695325b632f1deeb0096f66af192b6a1b1e491f8`
- 证据审计专家：`local-bbf0005ad93bbdafb2c6f4c0e1aedda4fa2134a9dfdffc381beee79b2555ee70`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
