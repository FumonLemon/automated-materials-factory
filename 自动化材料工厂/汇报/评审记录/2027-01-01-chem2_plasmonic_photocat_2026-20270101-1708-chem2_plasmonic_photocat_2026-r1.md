# 题包评审报告：chem2_plasmonic_photocat_2026 / 20270101-1708-chem2_plasmonic_photocat_2026-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T17:09:40+08:00 · 完成：2027-01-01T17:09:40+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包科学问题真实、量纲与实验条件完整自洽，参考答案关键数值（TOF 比、ΔTIR、同 TIR 光/热比、Ea、功率指数、TON/pulse 倍数与斜率）经 CSV 复算全部吻合且外推受限表述充分，仅存在两处数据覆盖范围标注和 TIR 实验/模拟来源说明的次要缺口。 |
| 科研协作设计专家 | 100.0 | pass | 三阶段从固定功率 rep 效应到同 TIR 光/热判别，再到功率标度与固定脉冲能量对照，证据链自然递进，新数据能实质纠偏，验收条件几乎逐项可核对（抽样复算与 CSV 一致），仅有 data_contract 一处 TIR 符号表述错误。 |
| 证据审计专家 | 100.0 | pass | 参考答案的全部关键数值、分组行数、趋势与图间一致性均可用独立脚本从公开 CSV 复现，引用可逐行追溯，许可/来源与不确定性声明完整；仅余三处数值区间表述的小幅不精确（外点未逐 rep 列出、78 MHz std 区间、±8% 余量）。 |

- **总分：97.92 / 100**（三角色等权平均，最低角色 93.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题真实且可证伪：在固定平均功率下改变重复频率后，若速率的 rep 依赖能被光热模型给出的表面温度差解释，则可为纯光热；否则需引入非热路径。判据包括 ΔTIR 与速率增益对比、同 TIR 的 photo/thermo 比值、Ea 差异、功率标度指数是否 rep 依赖。这些都在阶段 1–3 的 goal 与参考答案中明确写出（task.md、stages/1/goal.md 第 3 条、stages/2/goal.md 第 4 条、stages/3/goal.md 第 4 条）。任务还正确限定反应体系为 NH3 分解，并禁止外推到水分解或 CO2 还原（task.md 末段）。唯一的方法学注意点是：固定平均功率下改变重复频率时，单脉冲能量也会相应改变，两者互为倒数，因此存在混叠风险；不过任务已把多脉冲、非热过程列为竞争机制，并在阶段 3 用固定脉冲能量网格进行交叉检验，处理合理，不构成科学错误。 | pack/task.md#第1-9行; pack/stages/1/goal.md#任务3; pack/stages/2/goal.md#任务4; pack/stages/3/goal.md#任务3-4; pack/provenance.md#论文绑定 |
| 量纲、单位与条件 | 25 | 4 | 单位与量纲均自洽且可核验：TIR_K 与 TIR_C 换算一致（533.025 K = 259.875 °C，550.483 K = 277.333 °C，649.817 K = 376.667 °C）；PulseSeparation_ns = 1000/RepetitionRate_MHz 与两套网格一致（78 MHz→12.82 ns、13 MHz→76.92 ns）；Fig5_B 的 P = E_pulse × rep 成立（1.28 nJ×78.125 MHz=100 mW，2.56 nJ×39.0625 MHz≈100 mW，3.84 nJ×26.0417 MHz≈100 mW），PowerDensity_W_cm2 与 Power_mW 一一对应（50 mW↔17.40 W/cm²，100 mW↔34.80 W/cm²）；Ea 使用 R=8.314 J/mol/K，复算热催化 525–650 K 六点得 118.0 kJ/mol、78 MHz 五点得 57.3 kJ/mol，与参考答案的 118.1/57.3 一致。条件描述完整：台面温度与模拟表面温度分列、固定平均功率设定、6×5 与 6×6 网格、热催化无脉冲条件（rep 列为 NaN）均已注明。 | pack/stages/1/goal.md#公开数据; pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv#L2-L37; pack/stages/3/public/data/fig3_d_tir.csv#L2-L37; pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv#L2-L31; pack/stages/3/public/data/data_contract.md#约定与已知特征 |
| 对照与可比性 | 25 | 3 | 对照设计总体清晰：强制只用 Dataset=experiment 行，模拟与线性回归行单列（Goal 与 acceptance 均明确）；同 TIR 对比仅用热催化 6 点折线内插、不外推；台面温度与 TIR 严格分离；Fig2_B 的 EQE 与 TOF 比值在固定功率下互验（254 °C：4.6557/0.9223=5.048，与 TOF 比值 5.048 一致），可用作内部交叉验证。扣分点有三。第一，参考答案未逐点标出越出热催化覆盖范围的光催化点：13 MHz 最低 TIR 519.43 K（<525 K）、39 MHz 最高 TIR 651.48 K（>650 K），而参考写“TIR 范围约 519–650 K”，并在 13 MHz 比值范围 5.3–21.1× 中隐式排除了该点，与 acceptance 第 4、10 条“单独标注”的要求不完全对齐。第二，Fig2_D、Fig3_D 中标为 experiment 的 TIR 随 rep 变化，而 simulation 行在不同 rep 下完全相同（如 Fig2_D 254 °C 的 simulation 恒为 255.03 °C），其来源与可比性没有说明：experiment 行 TIR 同样是模型或反演结果，却作为同 TIR 比较的基准。第三，同 TIR 内插在呈指数变化的 TOF 上做线性内插，在 533 K 处与 log-linear 内插相差约 20%，而 acceptance 仅放宽到 10%（虽由 goal 固定为“折线内插”，仍属可比性上的方法学风险）。 | pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv#L27（519.43 K）与L11（651.48 K）; pack/stages/1/public/data/fig2_d_tir.csv#L2-L61; pack/private/reference.md#L25-L36; pack/acceptance.md#第4、9、10条; pack/stages/2/goal.md#任务2 |
| 数据与结论一致性 | 25 | 4 | 抽查复算的关键数值全部与 CSV 一致：阶段 1 的 TOF 比值 5.048/4.437/3.470/2.831/1.923、EQE 比值一致，ΔTIR 7.375/4.833/4.000/4.167/0.833 K；阶段 2 线性内插 533.025 K 得 6.975e-4（比值 104.7）、550.483 K→1.399e-3（83.2）、577.15 K→4.571e-3（43.5）、610.483 K→1.662e-2（22.8）、649.817 K→7.999e-2（9.6）；13 MHz 在覆盖区内 5.29–21.06×；Ea 复算为 118.0/78.3/57.3 kJ/mol；阶段 3 的 k 复算：13 MHz 为 3.278、78 MHz 为 5.476，EQE 指数 m（19.5 MHz）为 2.867，Fig5_B 的倍数 22.73/14.73/12.17 与斜率 4.508，固定 100 mW 三值 9.366e-10/8.875e-10/1.036e-9（相对均值 -1.8%/-7.0%/+8.7%）。结论表述克制：明确 Ea 是表观斜率、TIR 为模拟量、Fig5_B 无误差棒且仅 3 档脉冲能量、不外推到其他反应；还给出可证伪的复现条件（独立表面测温结果矛盾）。仅两处措辞不够精确：阶段 1 结论称“阶段 2 给出该温度差对应热催化的定量上限”，但阶段 2 实际给出的是同 TIR 光/热比值，而不是 ΔT 敏感度上界；直接按热催化 Ea=118 kJ/mol、ΔT=7.4 K 估算仅 ≈1.44×，可以补上。“相对差 ~±8%”实际为 -7%~+9%。均不影响结论方向。 | pack/stages/1/public/data/fig2_a_tof.csv#L2-L31; pack/stages/1/public/data/fig2_b_eqe.csv#L2-L55; pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv#L2-L37; pack/stages/3/public/data/fig3_a_tof.csv#L2-L37; pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv#L2-L31; pack/private/reference.md#L20-L74 |

关键问题：
- [minor] 参考答案把光催化 TIR 覆盖写成“约 519–650 K”，未逐点标注两个越出热催化 525–650 K 内插范围的光催化点（13 MHz 519.43 K、39 MHz 651.48 K），与 acceptance 第 4 条“超出覆盖范围的点单独标注”不完全一致。（证据：pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv L27（519.4278 K）、L11（651.4833 K）；pack/private/reference.md L25（'光催化 TIR 范围约 519–650 K'、'只用热催化序列内插（不外推）'）；建议：在参考答案阶段 2 显式列出这两个超界点并注明不参与同 TIR 比值，比值区间按实际覆盖范围说明（13 MHz 5.3–21.1× 已经排除 519.4 K 点）。）
- [minor] Stage 1 结论里“阶段 2 给出该温度差对应热催化的定量上限”用错了证据，引用的同 TIR 光/热比值并非 ΔT 敏感度上界；应直接按热催化表观斜率给出 7.4 K→约 1.44× 的换算。（证据：pack/private/reference.md L20；pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv L32-L37（525–650 K 热催化 TOF）；建议：补一句定量换算：以热催化 118 kJ/mol 斜率，533→540.4 K 仅带来 exp(118100/8.314×(1/533.025−1/540.375))≈1.44×，远小于 5.05×；阶段 1 处不再引用同 TIR 比值作为该上界。）
- [minor] Fig2_D、Fig3_D 中标为 experiment 的 TIR 随 rep 系统性变化，而 simulation 行在不同 rep 下取同一恒定值，二者的来源差异（experiment 行亦为模型/反演输出）未在任何文档或参考答案中说明，影响“同 TIR 比较”基准的可信度。（证据：pack/stages/1/public/data/fig2_d_tir.csv L2-L7（254 °C 下 78 MHz 259.875 °C vs 13 MHz 246.28 °C）与 L32-L37（simulation 各 rep 均为 255.027 °C）；建议：在 stages/1、stages/3 的 data_contract.md 中注明 experiment 组 TIR 同样来自光热模型对实验数据的反演（非直接测温），并说明 simulation 行为 rep 无关的稳态/单脉冲情形。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段各自有独立问题，且后一阶段依赖前一阶段的结论：阶段 1 在固定平均功率下量化 rep 增益，并用 ΔTIR 做初步用量级估计来排除；阶段 2 引入热催化参考曲线，把“同样温度对比”变成可判定的同 TIR 比较和 Arrhenius 斜率比较；阶段 3 加入功率×rep 网格与固定脉冲能量，检验由变量控制关系推出的结论，并完成机制综合和后续判别实验。三阶段数据集的字段和数据行设计也不同（台面温度序列、TIR 匹配序列、功率与脉冲能量），并非同一分析换参数重复。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增资料都能实质改变结论方向：阶段 2 的热催化 6 点曲线让阶段 1 的“几 K 差不足以解释 5×”从定性说法变成可量化上限（533 K 处热催化 0.00070 vs 光催化 0.0730 s^-1），同时 Ea 随 rep 单调下降（78.4→57.3）迫使研究者修正“单一势垒”的设想；阶段 3 的 Fig5_B 显示固定平均功率下 TON/pulse 对脉冲能量几乎不敏感，且 TIR 随功率变化不单调（13 MHz 反而下降 7.3 K），直接排除了把超线性归因于简单光热升温的便利解释，并要求在最终综合中重新整理机制图景。数据契约还指出跨表重复点需按键连接，构成真实的纠偏压力。 | pack/stages/2/goal.md; pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv; pack/stages/3/goal.md; pack/stages/3/public/data/fig3_d_tir.csv; pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 所需运算均在单个脚本能力范围内：按分组计数、线性内插、log-log 最小二乘、比值表；数据规模 36–132 行，无外部依赖，不需要未公开数据。任务已明确排除外推点（525–650 K 之外，如 13 MHz 的 519.43 K 与 39 MHz 的 651.48 K）和 NaN std（Fig5_B 实验行），代理能在有限轮次内产出 report.md、evidence 表和代码。风险点（跨表重复点、simulation 行混入）在 data_contract.md 中已预先提示，反而降低出错概率。 | pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv |
| 验收条件可检查性 | 20 | 4 | 19 条验收条件绝大部分能直接核对：给出具体数值并附容差（如 78/19.5 比 5.05/4.44/3.47/2.83/1.92 ±0.05、ΔTIR 7.4/4.8/4.0/4.2/0.8 ±0.2 K、Ea ±3 kJ/mol、k/m ±0.15、TON/pulse 斜率 4.51/3.88/3.74），以及验收条件明确要求提交的行数审计、禁止外推区间、TIR 与台面温度的术语区分、必须标注的 DOI/许可、可复现代码不得硬编码。逐条抽样复算（78 MHz 同 TIR 比值 104.7/83.2/43.5/22.8/9.6；13 MHz Ea 78.35 kJ/mol、R²=0.9993；Fig5_B 1.28 nJ 拟合斜率 4.51；100 mW 处 TON/pulse 相对差 +8.7%/−6.8%）与 CSV 一致，未发现参考答案与题面矛盾。仅少数条目（8/12/16 的可证伪判据与机制表述）属定性，评分弹性较大。 | pack/acceptance.md; pack/private/reference.md; pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv; pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv |
| 题目区分度 | 15 | 4 | 题目不是“换个温度或换个材料再算一遍”的重复题：核心对象是入射光子时间分布（重复频率与脉冲间隔）在固定平均功率下对反应速率的作用，判别路径（同功率温度序列→同 TIR 光/热对照与 Ea→功率标度指数与固定脉冲能量对照）以及交付物（机制图景与三类非热解释的分工、后续判别实验）都相当特定。数据来自单一公开记录，并与该体系专用，无法用其他题包的行数据复用。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md |

关键问题：
- [minor] 阶段 1 的 data_contract.md 断言表面温度“比台面高约 1–8 °C 量级”，与数据不符：Fig2_D 实验行在低 rep 处 TIR 低于台面温度（254 °C 下 13 MHz 为 246.28 °C，273 °C 下 13 MHz 为 264.33 °C），实际偏差约为 −7.7 到 +5.9 °C。这条错误的表述会误导代理对 ΔTIR 符号与量级的预期。（证据：pack/stages/1/public/data/data_contract.md 第 17 行；pack/stages/1/public/data/fig2_d_tir.csv 第 5–7、12–13 行；建议：将描述改为“TIR 与台面温度的偏差随 rep 变化，约 −8 到 +6 °C，高 rep 略高于台面、低 rep 反而低于台面”，或删除量级断言，只保留“两者不可混用”。）
- [minor] 验收第 9 条对 78 MHz 同 TIR 比值（104.7×…9.6×）只给“约”，未给容差，而同条对 13 MHz 明确给 10% 内插方法差异；内插方式（线性 vs 对数线性）在 533 K 这类点上可能带来 >10% 偏差，判分标准不一致。（证据：pack/acceptance.md 第 21 行；pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv 第 2、32–37 行；建议：为 78 MHz 各比值补充容差（如 10% 或各自 ±1 位有效数字的相对容差），或在验收中指明可接受的内插方法（对数内插或线性内插）。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用只读 stdlib 脚本独立重算，阶段 1 的 TOF/EQE 比（5.05/4.44/3.47/2.83/1.92）、ΔTIR（7.38/4.83/4.00/4.17/0.83 K）、阶段 2 热催化 6 点与 78 MHz 内插比值（104.7/83.2/43.5/22.8/9.6×）、Ea（118.0 vs 118.1；78.4/76.5/76.0/69.4/64.5/57.3 全一致）、阶段 3 的 k/m 指数（3.28→5.48、2.28→4.48）、100 mW TOF 比 7.31×、TIR 50→100 mW 变化（-7.3 至 +2.7 K）、Fig5_B 倍数（22.7/14.7/12.2×）与斜率（4.51/3.88/3.74）全部与参考答案在给定容差内一致；±8% 实测偏差为 -1.8%/-6.9%/+8.7%。 | audit/verify_reference.py; pack/stages/1/public/data/fig2_a_tof.csv; pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv; pack/stages/2/public/data/fig2_f_arrhenius.csv; pack/stages/3/public/data/fig3_a_tof.csv; pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv |
| 引用可追溯 | 25 | 4 | 每个关键数值均可定位到具体文件与 (Dataset, 台面温度/功率, rep) 条件行；Fig2_A/B/D 与 Fig3_A/B/D、Fig5_B 的解分组行数（30+80、30+30、30+30、36+96、36+36、36+36、18+18）与重算一致；Fig2_E 30+6、Fig2_F 30/30/6/6 亦一致；Fig2_E 与 Fig2_F 光催化实验行 TOF 集合完全相同（跨表同源），Fig2_A 与 Fig3_A 在 100 mW/78 MHz/254 °C 的 TOF 相对差仅 0.06%。 | audit/verify_reference.py; audit/check_integrity.py; pack/provenance.md |
| 数据完整性 | 20 | 4 | 行数、缺失值分布与契约一致：Fig5_B 实验 18 行 TON_per_pulse_std 全 NaN（唯一 NaN 的 TON_per_pulse 在 simulation 1.28 nJ/100 mW 行）；Fig2_A/B/D、Fig3_A/B/D 每组 std NaN 数符合模拟/回归分组；PulseSeparation=1000/rep 无例外；Fig5_B P=E_pulse×rep 误差 <1e-12；Fig2_F 1000/T 与 TIR_K 自洽（<1e-14）；Fig2_B 实验行 EQE/TOF 恒为 63.77，支持“EQE∝TOF at fixed power”的表述。 | audit/check_integrity.py; pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv; pack/stages/1/public/data/fig2_b_eqe.csv |
| 来源与许可 | 15 | 4 | 题包 provenance.md 与 task.md 明确给出 Zenodo record 21826883 / DOI 10.5281/zenodo.21826883、许可 CC-BY-4.0、论文 DOI 10.1021/acscatal.6c00415 与 SHA256 校验说明，以及 9 个公开文件到原始 tab 分隔 txt 的逐值映射；空目录 Fig4 与重复 zip 副本已声明。 | pack/provenance.md; pack/task.md |
| 不确定性与局限 | 10 | 4 | 参考答案明确声明：TIR 为模拟表面温度而非实测、图级汇总无原始轨迹、热催化仅 6 点单曲线、Fig5_B std 全 NaN 且 TON/pulse 有 25–35% 散布不得赋予小差显著性、Fig4 未公开、仅 NH3 分解不得外推、且仅允许内插不外推；并给出“实测表面温度抹平 9.6–104.7×”“同实测温度下光/热重合”等可证伪判据及三项后续实验。仅有两处小幅表述不精确（见 minor issues），不影响结论完整性。 | pack/private/reference.md; pack/acceptance.md |

关键问题：
- [minor] 参考答案阶段 2 称“光催化各 rep 的 TIR 覆盖约 519–650 K”，实际最大值为 39 MHz 的 651.483 K，超出热催化覆盖上限 650 K；参考答案未逐 rep 列出哪些点落在 525–650 K 之外（13 MHz 519.4 K、15.6 MHz 524.8 K、39 MHz 651.5 K 各 1 点，共 3 点不可内插）。（证据：audit/verify_reference.py 输出：photo TIR range 519.428–651.483 K；13/15.6/39 MHz 各打印 OUT OF RANGE；rep=13 比值范围 5.3–21.1× 基于 4 个内插点。；建议：改为“约 519.4–651.5 K”，并明确每个 rep 在 525–650 K 内的有效点数（13/15.6/39 MHz 各 4 点，其余各 5 点），外点单独标注。）
- [minor] 阶段 3 对 78 MHz 的 TIR std 表述为“约 1.8–5.8 K”，这只是该 rep 各功率点 std 的部分区间（实际 1.8–7.4 K）；端点 50/100 mW 的 std 分别为 5.1 与 5.8 K。（证据：audit/verify_reference.py：78 MHz TIR std 1.8–7.4 K；check_reference 输出 rep=78 50 mW 257.7±5.1、100 mW 259.9±5.8。；建议：改为“各功率点 std 1.8–7.4 K（50 mW ±5.1，100 mW ±5.8 K）”。）
- [minor] 100 mW 处三种脉冲能量 TON/pulse 的“相对差 ~±8%”实为 -1.8%、-6.9%、+8.7%（相对均值 9.535e-10），最大值略超 8%。（证据：audit/verify_reference.py 输出：mean 9.5352e-10；deviations -1.8%/-6.9%/+8.7%。；建议：表述为“相对均值约 -2% 至 +9%（±8% 量级）”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "Fig2_A/B/D 分组：exp 30 + sim/linreg 80/30/30",
      "reference": "30+80, 30+30, 30+30",
      "recomputed": "30+80, 30+30, 30+30",
      "status": "matched",
      "source": "pack/stages/1/public/data/fig2_a_tof.csv, fig2_b_eqe.csv, fig2_d_tir.csv"
    },
    {
      "claim": "78/19.5 MHz TOF 比 5.05/4.44/3.47/2.83/1.92",
      "reference": "5.05, 4.44, 3.47, 2.83, 1.92",
      "recomputed": "5.048, 4.436, 3.471, 2.831, 1.923",
      "status": "matched",
      "source": "pack/stages/1/public/data/fig2_a_tof.csv"
    },
    {
      "claim": "EQE 比与 TOF 比一致（EQE∝TOF）",
      "reference": "与 TOF 比一致",
      "recomputed": "比相同（5.048…1.923）；EQE/TOF 恒 63.77",
      "status": "matched",
      "source": "pack/stages/1/public/data/fig2_b_eqe.csv"
    },
    {
      "claim": "ΔTIR = 7.4/4.8/4.0/4.2/0.8 K",
      "reference": "7.4, 4.8, 4.0, 4.2, 0.8",
      "recomputed": "7.375, 4.833, 4.000, 4.167, 0.833",
      "status": "matched",
      "source": "pack/stages/1/public/data/fig2_d_tir.csv"
    },
    {
      "claim": "热催化 6 点 TOF（525–650 K）",
      "reference": "0.000391…0.080387",
      "recomputed": "0.000391, 0.001345, 0.004121, 0.009358, 0.026679, 0.080387",
      "status": "matched",
      "source": "pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv"
    },
    {
      "claim": "Fig2_E/F 分组行数",
      "reference": "30+6；30/30/6/6",
      "recomputed": "30+6；30/30/6/6",
      "status": "matched",
      "source": "pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv, fig2_f_arrhenius.csv"
    },
    {
      "claim": "78 MHz 同 TIR 比值 104.7/83.2/43.5/22.8/9.6×",
      "reference": "104.7, 83.2, 43.5, 22.8, 9.6",
      "recomputed": "104.7, 83.2, 43.5, 22.8, 9.6",
      "status": "matched",
      "source": "pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv"
    },
    {
      "claim": "13 MHz 比值范围 5.3–21.1×",
      "reference": "5.3–21.1×",
      "recomputed": "5.3–21.1×（4 个内插点，1 点 519.4 K 超界未外推）",
      "status": "matched",
      "source": "pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv"
    },
    {
      "claim": "Ea 热催化 118.1 (R²=0.997)",
      "reference": "118.1, 0.997",
      "recomputed": "118.0, 0.9967",
      "status": "matched",
      "source": "pack/stages/2/public/data/fig2_f_arrhenius.csv"
    },
    {
      "claim": "光催化 Ea 78.4/76.5/76.0/69.4/64.5/57.3",
      "reference": "78.4, 76.5, 76.0, 69.4, 64.5, 57.3",
      "recomputed": "78.4, 76.5, 76.0, 69.4, 64.5, 57.3（R² 0.9989–0.9999）",
      "status": "matched",
      "source": "pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv"
    },
    {
      "claim": "Fig3 分组行数 36+96 / 36+36 / 36+36；Fig5_B 18+18",
      "reference": "36+96, 36+36, 36+36, 18+18",
      "recomputed": "36+96, 36+36, 36+36, 18+18",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig3_a_tof.csv, fig3_b_eqe.csv, fig3_d_tir.csv, fig5_b_fixed_pulse_energy.csv"
    },
    {
      "claim": "k_TOF = 3.28/3.53/3.87/4.25/4.61/5.48",
      "reference": "3.28, 3.53, 3.87, 4.25, 4.61, 5.48",
      "recomputed": "3.278, 3.529, 3.867, 4.250, 4.610, 5.476",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig3_a_tof.csv"
    },
    {
      "claim": "m_EQE = 2.28/2.53/2.87/3.25/3.61/4.48",
      "reference": "2.28, 2.53, 2.87, 3.25, 3.61, 4.48",
      "recomputed": "2.278, 2.529, 2.867, 3.250, 3.610, 4.476",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig3_b_eqe.csv"
    },
    {
      "claim": "TOF(100/50) = 9.0/11.5/12.3/19.7/21.5/42.9×",
      "reference": "9.0, 11.5, 12.3, 19.7, 21.5, 42.9",
      "recomputed": "9.0, 11.5, 12.3, 19.7, 21.5, 42.9",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig3_a_tof.csv"
    },
    {
      "claim": "EQE 50→100 mW 值表",
      "reference": "0.141→0.637 … 0.217→4.659",
      "recomputed": "0.141→0.637, 0.146→0.839, 0.150→0.923, 0.174→1.719, 0.205→2.207, 0.217→4.659",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig3_b_eqe.csv"
    },
    {
      "claim": "100 mW 处 TOF(78)/TOF(13)≈7.3×",
      "reference": "7.3×",
      "recomputed": "7.31×",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig3_a_tof.csv"
    },
    {
      "claim": "TIR 50→100 mW 变化 -7.3 至 +2.7 K，不单调；78 MHz +2.2 K；13 MHz -7.3 K",
      "reference": "-7.3…+2.7 K；+2.2；-7.3",
      "recomputed": "13:-7.3, 15.6:-2.3, 19.5:-1.3, 26:-0.9, 39:+2.7, 78:+2.2 K",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig3_d_tir.csv"
    },
    {
      "claim": "78 MHz TIR std 约 1.8–5.8 K",
      "reference": "1.8–5.8 K",
      "recomputed": "1.8–7.4 K（50 mW ±5.1，100 mW ±5.8）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/fig3_d_tir.csv"
    },
    {
      "claim": "Fig5_B 实验行 std 全 NaN；sim 唯一 NaN 在 1.28 nJ/100 mW",
      "reference": "std 全 NaN",
      "recomputed": "18/18 NaN；sim NaN 位置 (1.28 nJ, 100 mW)",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv"
    },
    {
      "claim": "Fig5_B 倍数 22.7/14.7/12.2×，斜率 4.51/3.88/3.74",
      "reference": "22.7, 14.7, 12.2; 4.51, 3.88, 3.74",
      "recomputed": "22.7, 14.7, 12.2; 4.51, 3.88, 3.74（R² 1.000/1.000/0.988）",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv"
    },
    {
      "claim": "Fig5_B 100 mW 三值 9.37e-10/8.88e-10/1.04e-9，差 ~±8%",
      "reference": "9.366e-10, 8.875e-10, 1.036e-9; ±8%",
      "recomputed": "9.366e-10, 8.875e-10, 1.036e-9；偏差 -1.8%/-6.9%/+8.7%",
      "status": "matched",
      "source": "pack/stages/3/public/data/fig5_b_fixed_pulse_energy.csv"
    },
    {
      "claim": "光催化 TIR 范围约 519–650 K",
      "reference": "519–650 K",
      "recomputed": "519.428–651.483 K",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/fig2_e_photo_vs_thermo.csv"
    },
    {
      "claim": "PulseSeparation = 1000/rep",
      "reference": "契约声明",
      "recomputed": "0 处不符",
      "status": "matched",
      "source": "pack/stages/1/public/data/fig2_a_tof.csv, stages/3/public/data/fig3_a_tof.csv, fig5_b_fixed_pulse_energy.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_integrity.py"
  ],
  "limitations": "仅核对题包内公开 CSV 与参考答案文字，无法访问 Zenodo 原始记录或论文全文，因此 provenance.md 中 DOI/许可/SHA256 声明未做外部复核；TIR 为模拟输出，无法验证其物理正确性；两处 mismatch 为表述精度问题（数值本身或自拟区间边界），不改变任何结论；Ea 拟合采用 OLS（ln TOF vs 1000/T），与参考答案同法，未做加权。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-bf712b0489c79e553b467db33cf7788c4be589081141148ebd0f42ccf4889a30`
- 科研协作设计专家：`local-8c28076717a83f5e28f20025bf95485482cd7893323eb989adb7b4c24003dada`
- 证据审计专家：`local-15ab674e09abb1114e00c755b2501e912f0401023ff77cd9c1836ceb10f2449d`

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
