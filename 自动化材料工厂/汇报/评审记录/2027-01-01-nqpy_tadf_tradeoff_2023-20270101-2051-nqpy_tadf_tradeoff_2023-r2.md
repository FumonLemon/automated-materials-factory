# 题包评审报告：nqpy_tadf_tradeoff_2023 / 20270101-2051-nqpy_tadf_tradeoff_2023-r2

- 轮次：r2 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:53:02+08:00 · 完成：2027-01-01T20:53:02+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包的科学问题真实可证伪，数值经独立复算全部与公开 CSV 一致，对长寿命组非 TADF、派生量冗余、共线性、跨介质不可比与外推范围均作了严格限定，仅存在 ki 量纲或定义、器件与主口径 host 主次、PLQY 区间表述三处轻微瑕疵，不构成阻塞。 |
| 科研协作设计专家 | 100.0 | pass | 三阶段递进自然，新数据实质改变后续假设与结论；验收条件高度具体且可复算，数据量小、可在有限轮次内完成；只有 README 缺少拟合常数、阶段目标未明确要求写入位移统计两处小瑕疵。 |
| 证据审计专家 | 100.0 | pass | 用审计脚本从 5 个公开 CSV 重算了参考答案的 51 项关键数值/趋势/序列（阶段 1–3 的 Pearson 相关、斜率、比值、单位换算、缺测与上界分布、TD-DFT 残差与 T2/S1 排序），全部一致、0 处不符；引用可逐格定位，数据完整性与 provenance 自洽，局限说明充分，仅两处轻微缺口（r(kRISC, SO%) 未注明 host；部 |

- **总分：97.92 / 100**（三角色等权平均，最低角色 93.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 所检验的假设（降低 ΔEST、加快 RISC 能否同时提升 OLED 发光与单线态氧敏化）是该领域真实且可证伪的问题：TADF 发光需要小 ΔEST 和快 kRISC，而 ¹O₂ 敏化依赖足够长的三线态寿命，两者本来就存在竞争关系。题包还主动排除了几类常见学科误判：指出长寿命组（DPA/CBZ/DDA/IMD，ΔEST 0.49–0.62 eV、ms 级发射、kRISC 仅上界或缺失）更接近 RTP 特性而非 TADF，不能当作同一条“三线态寿命”机制轴；指出 B3LYP/TDA 系统性低估紧凑 TADF 类的 ΔEST，只能半定量排序；指出 SO% 与 ki/αi 存在代数绑定；指出 ΔEST、λem、SO%、EQE 高度共线，n=8 时无法分辨驱动因素。T2−S1 的正负判断（PTZ +0.441、PXZ +0.446、DMAC +0.189、DPAC +0.414、DDA +0.076、IMD +0.123；DPA −0.295、CBZ −0.139）与 CSV 完全一致，热激子候选的限定（需振子强度或非绝热耦合）也符合学科常识。未发现实质性科学错误。 | pack/task.md#任务目标; pack/private/reference.md#阶段 1（第 21、24 行）; pack/private/reference.md#阶段 2 热激子判定（第 64 行）; pack/stages/2/public/data/td_dft.csv |
| 量纲、单位与条件 | 25 | 3 | 主要量纲正确且完整：ΔEST、S1、T1 用 eV；PF 用 ns，DF 用 µs（`(74±5)×103` 正确换算为 74,000 µs）；kRISC 用 s⁻¹；EQE 用 %，亮度用 cd m⁻²，启亮电压用 V，电流效率用 cd A⁻¹，FWHM 和 λ 用 nm；溶液测量条件（0.016 mM 发光体、0.13 mM TPCPD、445 nm、20 mW、约 0.5 cm²，以及 ΦΔ 公式和 phenalenone 参比）齐全。题包还主动注明温度缺失、TD-DFT 基组在 6-31G 与 6-31G** 之间不一致、启亮定义和各层厚度缺失。扣分点：singlet_oxygen.csv 的 ki 被描述为“TPCPD 510 nm 吸光度随时间变化斜率，×10⁹ M⁻¹s⁻¹”，但读出的数值最大为 121.4×10⁹ M⁻¹s⁻¹（约 1.2×10¹¹），明显高于 DCM 中双分子过程的扩散控制上限（约 10¹⁰ M⁻¹s⁻¹）。因此 ki 实际是有效或相对速率，而非真实的双分子速率常数；题包和参考答案均未提示这一量纲或定义问题（参考答案只用 ki/αi 比值，故结论不受影响）。另外，αi=1−10^(−A) 与溶液表里的 ε、浓度可以做量级自洽核对（如 DPA 0.51 对 A≈0.31），这一点没有问题。 | pack/stages/2/public/data/README.md#singlet_oxygen.csv; pack/stages/2/public/data/singlet_oxygen.csv; pack/stages/1/public/data/README.md#测量方法; pack/stages/3/public/data/README.md#器件条件 |
| 对照与可比性 | 25 | 4 | 题包对可比性限制的处理非常明确：指出 host 化学与掺杂浓度同时变化（1 wt% Zeonex 对 10 wt% CBP），因此 host 效应无法归因于单一变量；指出 SO% 在 DCM 溶液测得，ΔEST/τ_DF 在固体膜测得，EQE 在 CBP:10 wt% 器件层测得，溶剂、相态、浓度和 host 各不相同，因此相关只能作跨环境筛选；指出 TD-DFT 用甲苯 PCM，无 Zeonex/CBP 环境极性；指出无独立重复样品、无误差传播、单器件单值，以及像素面积 4、8、16 mm² 未逐器件说明。对照条件明确：同化合物在两种 host 下成对比较（r(ΔEST_Z, ΔEST_CBP)=0.959、r(log10 DF_Z, log10 DF_CBP)=0.974，我复算一致），并用 phenalenone 作 PMT/TPCPD 法的标准参比，以 CBP 口径做器件相关性敏感性（r(EQE, ΔEST_CBP)=−0.584、r(EQE, log10 DF_CBP)=−0.536，方向一致）。另有小瑕疵：器件发光层是 CBP:10 wt%，而主相关口径选 Zeonex；虽然已附 CBP 敏感性，选择理由也不充分，但不影响结论方向。 | pack/stages/1/goal.md#任务要求 3; pack/stages/2/public/data/README.md#已知局限; pack/stages/3/public/data/README.md#oled_devices.csv; pack/private/reference.md#全局局限（第 114–116 行） |
| 数据与结论一致性 | 25 | 4 | 逐条复核后，参考答案的数值全部可由 5 个公开 CSV 复算，未发现编造或夸大。已复算：r(ΔEST_Z, ΔEST_CBP)=0.959；r(log10 DF_Z, log10 DF_CBP)=0.974；r(log10 DF_Z, SO%)=0.838；r(ΔEST_Z, SO%)=0.816；r(log10 DF_Z, log10 SO%)=0.927（斜率 0.398）；组内 TADF r(ΔEST, log SO)=0.982、斜率 +6.32/eV，长寿命组 r=−0.020；r(ΔEST_TD, ΔEST_exp,Z)=0.792、r(S1_TD, S1_exp,Z)=0.542；8 个残差的符号与大小（DPAC −0.275、IMD −0.260、DPA +0.316 等）；r(EQE, SO%)=−0.490、r(EQE, ΔEST_Z)=−0.465、r(EQE, log10 DF_Z)=−0.526、r(EQE, λem)=+0.508；派生量常数 0.1046（中位）、最大偏差 +10.7% @PTZ、r(ki/αi, SO%)=0.9999；比值 EQE(DMAC)/EQE(CBZ)=6.65×、SO%(CBZ)/SO%(DMAC)=15.45×、SO%(CBZ)/SO%(PTZ)=239.5×；DF 跨度 116,000/3≈3.9×10⁴；λem(TOL)−λem(DCM) 从 −23 到 −70 nm（n=6）且双发射体逐带列出（PTZ 甲苯 656 nm、DDA 545/624 nm）；DMAC λem(TOL)=58 nm 被判为异常并剔除；CBZ(Zeonex) 的 ΔEST 表值为 0.55，而 S1−T1=0.54，差 0.01 eV，已明确注明。外推范围受到严格限制：明确写明“不可兼得”只能限定在本组 8 个分子和本套条件下，不能外推到其他 D–A 体系；用溶液 PLQY 排除“EQE 即溶液发光效率”的解释（DMAC DCM <1% 却 EQE 15.3%，DPA 甲苯 99.6% 却 EQE 1.7%）。仅见一处极小的表述疏漏：PLQY(Tol) 范围写成“1.7–99.6%”，未把 PTZ 的 `<1` 上界列入区间说明。 | pack/private/reference.md#阶段 2 派生量陷阱（第 52–56 行）; pack/private/reference.md#阶段 3（第 81–98 行）; pack/stages/3/public/data/solution_photophysics.csv; pack/stages/1/public/data/solid_state_photophysics.csv; pack/stages/2/public/data/singlet_oxygen.csv |

关键问题：
- [minor] singlet_oxygen.csv 的 ki 被写成“×10⁹ M⁻¹s⁻¹”的速率量，但数值最大到 121.4（约 1.2×10¹¹ M⁻¹s⁻¹），超过 DCM 中双分子过程的扩散控制上限，物理上不可能作为真实的 ¹O₂/TPCPD 双分子速率常数；实际应变通为有效或相对斜率（只使用 ki/kPN 比值）。题包与参考答案均未提示这一点。（证据：pack/stages/2/public/data/README.md#singlet_oxygen.csv（“ki_1e9_M-1s-1：TPCPD 510 nm 吸光度随时间变化斜率”）与 pack/stages/2/public/data/singlet_oxygen.csv（DPA 121.40、DDA 85.90、CBZ 83.10）；由 ΦΔ 公式反推常数 kPN/αPN≈9.1，kPN≈1×10⁹，可见 ki 不是真实的双分子速率常数；建议：在阶段 2 README 和参考答案中注明：ki 是相对或有效斜率（原表量纲存疑，绝对量级超过扩散极限），只可以用 ki/kPN·αPN/αi 的比值解释，不能当作物理双分子速率常数使用或比较。）
- [minor] 器件发光层是 CBP:10 wt%，但按验收条件，EQE 相关的“主口径”用 Zeonex 数据，而 CBP 只作敏感性对照；主次安排与器件实际 host 不一致，理由未明确说明。（证据：pack/acceptance.md 第 5 行（“ΔEST 与 τ_DF 主口径用 Zeonex”）、pack/stages/3/public/data/README.md#oled_devices.csv（CBP:10 wt% 发光层）、pack/private/reference.md 第 87 行；建议：在阶段 3 报告中把 CBP 口径作为器件相关的首选口径（或明确说明选择理由：两者对 8 个化合物覆盖完整，且结论方向一致），Zeonex 保持为同源可比的辅助口径。）
- [minor] 参考答案把甲苯 PLQY 区间写成“1.7–99.6%”，遗漏了 PTZ 甲苯 PLQY 为 `<1`（阈值上界）这一条；该上界按规定不能当数值，但作为区间下限的说明不应被静默丢弃。（证据：pack/stages/3/public/data/solution_photophysics.csv 第 2 行（PTZ，`<1/<1`）；pack/private/reference.md 第 92 行；建议：改为“甲苯 PLQY 1.7–99.6%（PTZ 为 <1 上界，未计入区间）”，与文中对 `<1` 的处理口径保持一致。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段依次处理不同层次的问题：阶段1从固体瞬态数据中发现两簇发射行为，并提出单线态氧（SO）敏化假设；阶段2用单线态氧生成与TD-DFT数据检验该假设，揭示派生量陷阱（SO%由ki与αi代数导出）和跨环境影响；阶段3加入器件效率与溶液光物理，转入按应用选择受限建议以及竞争解释检验。这不同于同一问题换参数重复三遍。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 4 | 新增证据确实会改变后续判断：阶段2单线态氧生成数据打破“单一τ幂律”：SO% 在长寿命组 20.5–47.9% 饱和；同时揭示 SO% 只是 ki/αi 的重标，TD-DFT 又显示 DPAC 排序颠倒、DPA 高估、仅 DDA/IMD 可列为热激子候选，迫使下一阶段不能把 SO% 当独立证据；阶段3溶液 PLQY 数据（DMAC 的 DCM PLQY <1%，却有 15.3% EQE；DPA 甲苯 PLQY 99.6%，EQE 仅 1.7%）直接排除“OLED 效率只是溶液 PLQY 映射”的竞争解释。 | pack/stages/2/goal.md; pack/acceptance.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 5 个公开 CSV 各仅 8–16 行，全部任务只需用 Pearson 相关、log10 转换、线性拟合、比值与异常值判定即可完成，不依赖外部数据或仪器；每阶段 goal 均写明 report.md 与 evidence/ 的交付物，代码可复算。唯一小摩擦是分析 ΦΔ 公式时 README 未给出 kPN/αPN，需要改用对 SO% 与 ki/αi 做回归来求比例常数，不影响完成。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/2/public/data/README.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 4 | 验收条件逐项可检查：文件路径（report.md、evidence 表、analysis.py 或 scripts/）、表格内容（阶段1 ΔEST–τ_DF、阶段2 派生性检查表与 TD-DFT 对比、阶段3 取舍表）、数值（r≈0.96、0.97、0.82、0.93、0.9999；EQE 15.3%、2.3% 等）以及来源 DOI 均有明确目标，且全部可由公开 CSV 复算；“不出现私有标记”也可机械检查。 | pack/acceptance.md; pack/stages/1/public/data/solid_state_photophysics.csv; pack/stages/2/public/data/singlet_oxygen.csv; pack/stages/3/public/data/oled_devices.csv |
| 题目区分度 | 15 | 4 | 题包绑定 8 个 NQPy D–A 发光体的具体测量条件，并把多个真实陷阱做成主线：ms 级长寿命组更接近 RTP/磷光；SO% 是 ki/αi 的近似重标（r≈0.9999）；TD-DFT 对低 ΔEST 区系统低估；ΔEST/λem/SO% 共线；溶液表还有 λem(TOL)=58 nm 等异常。这类多层机制检查和数据效度检查并非通用 TADF 模板换参数即可复现。本次没有同批其他题包可比对，只能按题包自身设计判断。 | pack/task.md; pack/acceptance.md; pack/private/reference.md; pack/provenance.md |

关键问题：
- [minor] 阶段2要求“对照 README 中的 ΦΔ 公式”复算 SO% 与 ki/αi 的比例常数，但 README 只给出 ΦPN=0.95 和公式 ΦΔ=ΦPN·(ki/kPN)·(αPN/αi)，没有给出 kPN、αPN，因此不能直接代入公式得到 0.1046。（证据：pack/stages/2/goal.md 第2条；pack/stages/2/public/data/README.md 第15–17行；pack/acceptance.md 第9行；建议：在阶段2 README 中补充 kPN 与 αPN 数值；或者把任务措辞改为“拟合 SO% 对 ki/αi 的比例常数”，并把验收目标写成拟合斜率与截距。）
- [minor] 验收条件要求给出 λem(TOL)−λem(DCM) 的蓝移 −23…−70 nm（n=6）以及按第一发射峰配对规则，但阶段3 goal 没有明确要求计算该位移统计；这属于目标未提、验收却查的隐性条目。（证据：pack/stages/3/goal.md 第3条；pack/acceptance.md 第13行；建议：在阶段3 goal 中增加“计算 DCM→甲苯发射位移并按单峰/双峰分别报告”的要求；或者把该条从 acceptance 中移除，只保留异常处理与逐带报告。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用独立脚本 audit/verify_reference.py（仅用标准库，直接读 pack 的 5 个公开 CSV）复核参考答案的全部关键数字：51 项断言全部通过、0 项失败。阶段 1：r(dEST_Z,dEST_C)=0.9587（参考 0.959）、r(logDF_Z,logDF_C)=0.9740、r(logDF_Z,dEST_Z)=0.9765、组内 0.9841/0.0428、dEST 均值差 +0.0163、6/8 Zeonex DF 更长、DF 跨度 3→116000 µs（3.87×10⁴ 倍，4.59 个数量级）、CBZ/PTZ=36333。阶段 2：r(dEST_Z,SO%)=0.816、r(logDF_Z,SO%)=0.8378、r(logDF_Z,logSO%)=0.9275、全局 log-log 斜率 0.3979、logSO%~dEST 斜率 3.73/eV、CBP 0.7773/0.8550、TADF 组 0.9819/0.9814/斜率 6.32、长寿命组 −0.0199/0.2551/斜率 −0.058、r(kRISC_Z,SO%)=−0.5405（n=4）、SO%(CBZ)/SO%(PTZ)=239.5、中位常数 0.1046（最大偏差 +10.7% @PTZ）、r(ki/ai,SO%)=0.9999、r(ki,SO%)=0.7874、r(ai,SO%)=0.3817、r(ki,ai)=0.8444、TD-DFT r=0.7916/0.5417/0.8204 及 8 个残差与 6/8 T2>S1（DPA −0.295、CBZ −0.139）。阶段 3：EQE 中位 2.9、EQE(DMAC)/EQE(CBZ)=6.65、SO%(CBZ)/SO%(DMAC)=15.45，r(EQE,SO%)=−0.490、r(EQE,dEST_Z)=−0.4654、r(EQE,logDF_Z)=−0.5258、r(EQE,λem)=0.5078、r(EQE,FWHM)=0.1408、r(EQE,CE)=0.9893、r(EQE,亮度)=0.8333、CBP 口径 −0.5838/−0.5364、r(dEST_Z,λem)=−0.9255、r(SO%,λem)=−0.7835，全部与参考一致。 | audit/verify_reference.py; audit/verify_reference_output.txt; pack/stages/1/public/data/solid_state_photophysics.csv; pack/stages/2/public/data/singlet_oxygen.csv; pack/stages/2/public/data/td_dft.csv; pack/stages/3/public/data/oled_devices.csv; pack/stages/3/public/data/solution_photophysics.csv; pack/private/reference.md |
| 引用可追溯 | 25 | 4 | 参考答案的每条数值都以化合物+host 定位到唯一 CSV 行，并直接引用真实列名（dest_ev、df_us、df_us_raw、df_pf、krisc_raw、ki_1e9_M-1s-1、alpha_i、so_percent、s1_minus_t1_ev、eqe_max_percent 等），缺测/上界按 host 逐行区分且与 CSV 逐格一致（krisc_raw='<100' 共 3 格：DPA 两 host + CBZ(CBP)；df_pf/krisc_raw 为 '-' 共 5 格：CBZ(Z)、DDA 两 host、IMD 两 host；数值 kRISC 恰 4 个化合物 8 格），CBZ(CBP) df_pf=0.46、CBZ(Z) S1−T1=0.54 vs 表列 0.55 的四舍五入不一致均被点出。唯一小缺口：r(kRISC, SO%)=−0.541（n=4）未注明取的是 Zeonex 行（实测 Zeonex −0.5405、CBP −0.6249、两 host 合并 8 行 −0.5667），读者需自猜 host；另参考未在正文内写死 CSV 文件名/行号，但在 5 个文件的 pack 里由 stage+compound+host 可唯一映射，不影响核实。 | pack/stages/1/public/data/solid_state_photophysics.csv; pack/stages/1/public/data/README.md; pack/stages/2/public/data/singlet_oxygen.csv; pack/stages/3/public/data/oled_devices.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数与去重均与 provenance 一致：stage1 16 行（8 化合物×2 host，无重复 compound+host）、singlet_oxygen 8 行、td_dft 8 行、oled 8 行、solution 8 行，各表主键无重复；无意外空白（krisc_s-1 的 8 格空白恰对应 '<100' 与 '-' 的行，原值保留在 krisc_raw）。单位换算逐行重算通过：df_us_raw '(74±5)×103'→74000、(4.4±0.2)×103→4400 等 16/16 一致；krisc_raw '8x105'→800000 等 8/8 一致；pf_ns 取 ± 前中心值。td_dft 的 s1_minus_t1_ev 与 s1_ev−t1_ev 全部自洽（误差<0.0025）。sol CSV 的 '<1'、'-'、'58 nm' 异常、双峰字符串被参考正确识别为不可数值化/需剔除，DMAC '58' 已判定异常并排除出 n=6 位移统计后得 −23…−70 nm，与参考一致。 | audit/verify_reference.py; pack/stages/1/public/data/solid_state_photophysics.csv; pack/stages/2/public/data/td_dft.csv; pack/stages/3/public/data/solution_photophysics.csv; pack/provenance.md |
| 来源与许可 | 15 | 4 | 来源与许可明确：task.md 给出 Zenodo record 15690787、DOI 10.5281/zenodo.15690787、CC-BY-4.0 与论文 DOI 10.1039/d3tc02860g；provenance.md 记录 license.id=cc-by-4.0 与 LICENSE.txt、版本（2025-06-18，53/53 SHA256 校验）、related_identifiers isSupplementTo、每个公开 CSV 的源文件路径与解析规则（分号/BOM/乱码列名、去重重复 Table 6 文件、不公开文件清单），acceptance.md 要求报告注明来源与许可。provenance 中所有派生说明与我核对到的列语义一致，无自相矛盾。注：Zenodo 元数据、SHA256 校验与 LICENSE.txt 本体不在 pack 内，无法由审计独立复核。 | pack/task.md; pack/provenance.md; pack/acceptance.md |
| 不确定性与局限 | 10 | 4 | 局限性说明充分且具体：明示跨 host/跨介质不可比（SO% 在 DCM 溶液、dEST/τ_DF 在 Zeonex/CBP 固体膜、EQE 在 CBP:10 wt% 器件）、长寿命组（ΔEST 0.49–0.62 eV、kRISC <100 或缺失、ms 级）更接近 RTP/磷光因而跨组 r=0.976 只是两簇反差、SO% 是 ki/αi 的代数重标（r=+0.9999、常数 0.1046、最大偏差 +10.7%）故不可作独立证据、αi 是吸光因子非效率、n=8 无重复/无误差棒、EQE–CE 定义性冗余、ΔEST/λem/SO%/EQE 共线无法分辨驱动因素、测量温度缺失、器件层级厚度/turn-on 未定义、TD-DFT 基组 6-31G vs 6-31G** 不一致、源表 CBZ 四舍五入不一致、data_dictionary.json 冲突且不公开；并明确给出不能下的结论与不可外推范围。 | pack/private/reference.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md |

关键问题：
- [minor] 阶段 2 的 r(kRISC, SO%) = −0.541（n=4）未注明所用的 host 行；4 个化合物各有 Zeonex/CBP 两行，取不同 host 或合并 8 行会得到不同值。（证据：recomputed: Zeonex 4 行 r=−0.5405（与参考一致）、CBP 4 行 r=−0.6249、两 host 合并 8 行 r=−0.5667；参考仅写 'r(kRISC, SO%) = −0.541（n=4，描述性）'；建议：改为 'r(kRISC_Zeonex, SO%) = −0.541（n=4）'，并在括号内附 CBP 敏感性（−0.625）与合并 8 行（−0.567），与同段其它项目的主口径声明保持一致。）
- [minor] provenance/参考引用的部分外部事实（Zenodo license.id、SHA256 53/53、Table 6 两份文件逐字节相同、data_dictionary.json 的 EQE 冲突、论文表值）无法在 pack 内独立核验。（证据：pack 内无 zenodo_record.json / LICENSE.txt / SHA256SUMS.txt / data_dictionary.json 副本；这些仅出现在 pack/provenance.md 的文字叙述与参考的第 120–122 行；建议：如允许，provenance 可附上这些元数据文件的关键字段快照或哈希，或明确标注“仅由上游复核、评审无法核验”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1 r(dEST_Z, dEST_CBP) = 0.959",
      "reference": "0.959",
      "recomputed": "0.9587",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "阶段 1 r(log10 DF_Z, log10 DF_CBP) = 0.974",
      "reference": "0.974",
      "recomputed": "0.9740",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "阶段 1 dEST_Z−dEST_CBP 均值 +0.016 eV，范围 −0.08…+0.10",
      "reference": "+0.016 (−0.08…+0.10)",
      "recomputed": "+0.0163 (−0.08…+0.10)",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "6/8 化合物 Zeonex DF 更长（PTZ 相等、DPA CBP 更长）",
      "reference": "6/8",
      "recomputed": "6/8，相等:PTZ，例外:DPA",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "DF 跨度 3 µs→116,000 µs，约 3.9×10⁴ 倍（4.6 个数量级）",
      "reference": "3.9×10⁴ / 4.6",
      "recomputed": "38667× / 4.59",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "CBZ/PTZ DF = 36,333×",
      "reference": "36333",
      "recomputed": "36333.3",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "r(log10 DF_Z, dEST_Z) 全 8 点 = 0.976；组内 0.984 / 0.043",
      "reference": "0.976 / 0.984 / 0.043",
      "recomputed": "0.9765 / 0.9841 / 0.0428",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "上界/缺失按 host：'<100' 3 格（DPA 两 host + CBZ(CBP)）；'-' 5 行（CBZ(Z), DDA×2, IMD×2）；数值 kRISC 4 化合物 8 格；CBZ(CBP) df_pf=0.46",
      "reference": "3 格上界 / 5 行缺失 / 8 数值格 / 0.46",
      "recomputed": "逐格一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "df_us 单位换算（如 (74±5)×103→74000，(4.4±0.2)×103→4400）",
      "reference": "16 行统一 µs",
      "recomputed": "16/16 一致；krisc_raw→krisc_s-1 8/8 一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "阶段 2 r(dEST_Z, SO%) = 0.816",
      "reference": "0.816",
      "recomputed": "0.8160",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "r(log10 DF_Z, SO%) = 0.838；r(log10 DF_Z, log10 SO%) = 0.927",
      "reference": "0.838 / 0.927",
      "recomputed": "0.8378 / 0.9275",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "全局 log-log 斜率 0.398；log10 SO% 对 dEST 斜率 +3.73 /eV",
      "reference": "0.398 / 3.73",
      "recomputed": "0.3979 / 3.7267",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "CBP 敏感性 r(dEST_CBP, SO%) = 0.777；r(log10 DF_CBP, SO%) = 0.855",
      "reference": "0.777 / 0.855",
      "recomputed": "0.7773 / 0.8550",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "TADF 组 r(dEST, logSO)=0.982、r(logDF, logSO)=0.981、斜率 +6.32 /eV",
      "reference": "0.982 / 0.981 / 6.32",
      "recomputed": "0.9819 / 0.9814 / 6.32",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "长寿命组 r(dEST, logSO)=−0.020、r(logDF, logSO)=+0.255、斜率 −0.06 /eV",
      "reference": "−0.020 / 0.255 / −0.06",
      "recomputed": "−0.0199 / 0.2551 / −0.0583",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "r(kRISC, SO%) = −0.541 (n=4)",
      "reference": "−0.541",
      "recomputed": "Zeonex −0.5405；CBP −0.6249；合并 8 行 −0.5667",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv + pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "SO%(CBZ)/SO%(PTZ) = 239.5×",
      "reference": "239.5",
      "recomputed": "239.5",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "SO% ≈ 0.1046 × (ki/αi)，中位常数 0.1046，最大偏差 +10.7% @PTZ，r(ki/αi, SO%) = 0.9999",
      "reference": "0.1046 / +10.7% / 0.9999",
      "recomputed": "0.1046 / +10.7% @PTZ / 0.9999",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "r(ki, SO%)=+0.787；r(αi, SO%)=+0.382；r(ki, αi)=+0.844",
      "reference": "0.787 / 0.382 / 0.844",
      "recomputed": "0.7874 / 0.3817 / 0.8444",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "SO 表 ΔEST 与 Zeonex 表 7/8 一致，仅 DMAC 不同（0.23 vs 0.25）",
      "reference": "7/8，DMAC 0.23 vs 0.25",
      "recomputed": "7/8，DMAC 0.23 vs 0.25",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "TD-DFT ΔEST 8 个值与 r(dEST_TD,dEST_Z)=0.792、r(S1_TD,S1_Z)=0.542、r(dEST_TD,SO%)=0.820",
      "reference": "0.792 / 0.542 / 0.820",
      "recomputed": "0.7916 / 0.5417 / 0.8204；8 个 ΔEST 值全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/td_dft.csv"
    },
    {
      "claim": "TD−exp 残差：DPAC −0.275、IMD −0.260、DMAC −0.154、PXZ −0.093、PTZ −0.044、DDA −0.033、CBZ +0.069、DPA +0.316",
      "reference": "8 个残差",
      "recomputed": "逐项一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/td_dft.csv"
    },
    {
      "claim": "6/8 T2 高于 S1（+0.441/+0.446/+0.189/+0.414/+0.076/+0.123）；DPA −0.295、CBZ −0.139 且 T2>T1",
      "reference": "6/8；DPA −0.295；CBZ −0.139",
      "recomputed": "6/8（PTZ,PXZ,DMAC,DPAC,DDA,IMD）；DPA −0.295、CBZ −0.139，T2 均高于 T1",
      "status": "matched",
      "source": "pack/stages/2/public/data/td_dft.csv"
    },
    {
      "claim": "阶段 3 器件表 8 行全部参数（EQE/亮度/启亮/CE/FWHM/λem）",
      "reference": "8 行表值",
      "recomputed": "8 行逐格一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv"
    },
    {
      "claim": "EQE 0.7–15.3%，中位 2.9%；λem 484–605 nm；FWHM 55–125 nm",
      "reference": "0.7–15.3 / 2.9 / 484–605 / 55–125",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv"
    },
    {
      "claim": "EQE(DMAC)/EQE(CBZ)=6.65×；SO%(CBZ)/SO%(DMAC)=15.45×",
      "reference": "6.65 / 15.45",
      "recomputed": "6.65 / 15.45",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv + pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "r(EQE,SO%)=−0.490、r(EQE,dEST_Z)=−0.465、r(EQE,logDF_Z)=−0.526、r(EQE,λem)=+0.508、r(EQE,FWHM)=+0.141、r(EQE,CE)=+0.989、r(EQE,亮度)=+0.833",
      "reference": "−0.490/−0.465/−0.526/+0.508/+0.141/+0.989/+0.833",
      "recomputed": "−0.4900/−0.4654/−0.5258/+0.5078/+0.1408/+0.9893/+0.8333",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv + pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "CBP 口径 r(EQE,dEST_CBP)=−0.584；r(EQE,logDF_CBP)=−0.536",
      "reference": "−0.584 / −0.536",
      "recomputed": "−0.5838 / −0.5364",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv + pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "共线性 r(dEST_Z, λem)=−0.925；r(SO%, λem)=−0.783",
      "reference": "−0.925 / −0.783",
      "recomputed": "−0.9255 / −0.7835",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv + pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "λem(TOL)−λem(DCM) 蓝移 −23…−70 nm（n=6，取短波峰，排除 DMAC 58 nm 异常）",
      "reference": "−23…−70 nm, n=6",
      "recomputed": "剔除 DMAC 后 n=6，范围 −70…−23；PTZ 656−518=+138；DDA 双峰 500/624 vs 473/545",
      "status": "matched",
      "source": "pack/stages/3/public/data/solution_photophysics.csv"
    },
    {
      "claim": "PLQY(Tol) 1.7–99.6%（DPA 最高）；DCM PLQY PTZ/DMAC '<1'、PXZ '-'；CBZ DCM 81.9%、DPA DCM 77.5%",
      "reference": "1.7–99.6 / '<1','-' / 81.9 / 77.5",
      "recomputed": "一致（PXZ 1.7，DPA 99.6，CBZ 81.9，DPA 77.5）",
      "status": "matched",
      "source": "pack/stages/3/public/data/solution_photophysics.csv"
    },
    {
      "claim": "CBZ(Zeonex) 表列 ΔEST 0.55 与 S1−T1=0.54 不一致",
      "reference": "0.55 vs 0.54",
      "recomputed": "3.08−2.54=0.54；16 行中唯一不一致处",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "provenance 外部事实：Zenodo license.id=cc-by-4.0、SHA256 53/53 通过、Table 6 重复文件逐字节相同、data_dictionary.json 的 oled_eqe 冲突",
      "reference": "CC-BY-4.0 / 53/53 / 相同 / 冲突",
      "recomputed": "无法在 pack 内复算（pack 无对应文件）",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_reference_output.txt"
  ],
  "limitations": "审计只使用 pack 内的 5 个公开 CSV 与 3 个 README/provenance/task/acceptance 文本，未访问 Zenodo 原始包或论文，因此：(1) 无法独立核实公开 CSV 是否与 Zenodo 源文件数值一致（仅能验证 CSV 内部自洽、单位换算与列语义与 provenance 描述一致）；(2) provenance 中的外部事实（license.id、SHA256 53/53、重复文件去重、data_dictionary.json 的 EQE 冲突、论文 Table 6/7 数值）不可核验，已单列为 unchecked；(3) 无法验证“原始数据未注明瞬态测量温度”等缺失性陈述（只能确认 pack 的 README 亦未给出）；(4) 参考中以论文为口径的“分组（论文）”仅按数据的 1 ms 阈值复算，未比对论文原文。上述均不影响已列 51 项数值核验的结论。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-375ef367aa85236bca9cc906b0391cc0d04cbad8283a52e3e4d273cdd44ee534`
- 科研协作设计专家：`local-09d553ac41ad84ea92d9538afb2e91e90864f114315fe5fce4beeb3a276592b1`
- 证据审计专家：`local-a63592cc731d7fa676762da7b6ebdc3e44e28c02747e7b1a25035344829d80eb`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
