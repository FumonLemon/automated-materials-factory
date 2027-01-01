# 题包评审报告：tpm_n2_mesoporosity_ranking / 20270101-1822-tpm_n2_mesoporosity_ranking-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T18:25:38+08:00 · 完成：2027-01-01T18:25:38+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 科学假设真实可证伪，关键数值经公开 CSV 抽查全部落地且不自相夸大；主要问题是公开 goal 文件泄露了几乎全部答案数值，另有 C1 积分窗截断、Pearson 报 1.00 与热历史未交代等次要瑕疵。 |
| 科研协作设计专家 | 95.0 | revise | 三阶段递进、反例驱动的新证据链与验收的可检查性都很扎实，但公开 data_contract 把速率冲突、外来样品块、C1 两样品、主峰漂移跨度与质量 22/25 冲突等核心发现直接写出，需要收回为中性字段说明后再交。 |
| 证据审计专家 | 71.25 | revise | 阶段 1/2 与阶段 3 的焓、质量差、点数、BET/PSD 基本均可由公开 CSV 复现，但阶段 3 把 S1 与 C2 在 10/12 µL 仍存在的弱低温特征误判为‘未检出’，且峰检出阈值在阶段 1 与阶段 3 之间不一致且未声明，核心稳健性结论必须重写。 |

- **总分：84.58 / 100**（三角色等权平均，最低角色 71.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：用热孔法（Gibbs–Thomson 限域水熔点降低）的低温峰温与 77 K N₂ 介孔 PSD 峰位互证孔径排序，并明确写出阶段 2 的判决性预测（S1<S2<S3）与 C1/C2 无低温峰的备选解释。学科判断无硬错误：正确区分体相主峰（~2 °C，受过冷和升温滞后影响）与孔内水低温峰，未把主峰当孔径判据，也未在缺校准常数、接触角、δ 层宽度时宣称绝对 PSD。假设在 C2 上被数据削弱并被明确写成“未决”，符合可证伪设定。 | pack/stages/1/goal.md#5 提出可证伪假设与预测; pack/stages/2/goal.md#4 跨模态检验与破坏一致性的证据; pack/stages/3/goal.md#3 低温峰稳健性与阶段 2 结论修正; pack/private/reference.md#阶段 1-3 |
| 量纲、单位与条件 | 25 | 3 | 单位、量纲大体正确：mW、mJ、s、°C、K min⁻¹、m² g⁻¹、cm³ g⁻¹ STP、µL、mg 一致；实测升温速率由 Ts/Tr 复核为 2.00 K min⁻¹（数据：C1 Tr 从 −60 到 +10，2100 s，即 2.000 K min⁻¹；Ts 从 −59.852 到 9.920，即 1.993 K min⁻¹），与“1 K min⁻¹”冲突的表述成立；理论潜热换算 1 µL≈0.997 mg×333.5 J g⁻¹=332.5 mJ 正确。扣分点：阶段 3 要求统一用 [−45, +10] °C 窗口，但 C1 的 5 条 TA 曲线实际从约 −40.00 °C 才开始（C1,4 首行 temperature_C=−40.000，C1,12 首行 −39.980，而 S1 4 µL 为 −59.980、S3 4 µL 为 −60.000），因此 C1 的积分窗被截断约 5 K，题包与参考答案均未披露；采样点数为 1,437–22,513，但其对积分与噪声的影响只作提示，未量化。 | pack/stages/1/public/data/mettler_dsc.csv#C1 index 2100 Tr_C=10.000 Ts_C=9.920; pack/stages/1/public/data/data_contract.md#已知限制; pack/stages/3/public/data/ta_dsc_heating.csv#C1,4 首行 -40.000；C1,12 首行 -39.980；S3,4 首行 -60.000; pack/stages/3/public/data/ta_dsc_heating.csv#94,970 数据行，与参考答案各曲线点数之和完全一致; pack/stages/3/goal.md#1 理论潜热换算 |
| 对照与可比性 | 25 | 3 | 可比性控制较好：两台仪器速率不同（~2 对 1 K min⁻¹）被判为混杂，只允许同一仪器内部排序；Mettler 无质量故只报 mJ；5 个含水量明确不是重复；C1 的 C1-dft/C1-bjh 依 sample_id、日期和称样判为两个样品；S1–S3 的 Niko-PCN600 外来块排除；`.001` 与 xlsx 的质量差异 22/25 与符号范围经 CSV 核算正确（C2 只有 −0.10、−0.07 两个差，合计 5+15+2=22 个），并写明采用 xlsx 的 dry_mass_mg 及其假设。不足：未讨论试样热历史差异，TA 头文件 method 均为 “TPM with prefreezing”，而 Mettler 曲线的前处理与降温历史无记录，却直接拿两仪器低温峰相差 0.63–1.67 K 比较；也未提 C1 曲线起点在 −40 °C 造成的窗口不可比（对照点是 −60 °C 起）。 | pack/stages/3/public/data/ta_instrument_headers.csv#全部 method=TPM with prefreezing，mass_diff_mg; pack/stages/2/goal.md#1 版式核查与外来块排除; pack/stages/3/goal.md#4-5 仪器差异与质量口径冲突; pack/stages/1/public/data/data_contract.md#无样品质量、无重复、无空白基线 |
| 数据与结论一致性 | 25 | 4 | 关键数值抽查均被公开 CSV 支持：Mettler C1 主峰最小点为 Ts=2.272/−23.551 mW（引用 2.24/−23.51，在容差内，差值由平滑造成）；S1 低温峰最小点 Ts=−18.006、−1.8338 mW（引用 −18.01/−1.83，一致）；TA S1 4 µL 低温峰 −19.43/−1.156 mW（引用 −19.46）；S3 4 µL 主峰 0.50/−4.977 mW（引用 0.46，差 0.04，在 ±0.05 内）；C2 4 µL 在 −20.5 °C 已为 −0.911 mW，与“弱峰 −0.94”量级相符。计数完全吻合：等温线各块 n 之和为 102+101+102+98×3=599，与文件数据行数一致；PSD 为 115+80+115+100+94+110+75=689，与文件数据行数一致；TA 各曲线点数总和为 94,970，与文件行数一致。结论不外推：明确 n=3 不显著、不做绝对 PSD、不合并两台仪器、C1 焓不可用。小瑕疵：“Pearson = 1.00”按三点 (−18.01,5.88)、(−13.95,7.032)、(−12.55,7.31) 复算约为 0.998（Spearman 才为 1.00）；参考答案按 0.62/41、49/53、58/41 分别报 102/101/98，是把最高点计入两支的差一，属自洽约定，但报告未说明。 | pack/stages/1/public/data/mettler_dsc.csv#C1 index 1921 Ts=2.272 heat=−23.551；S1 index 1264-1265 Ts=−18.006 heat=−1.8338; pack/stages/3/public/data/ta_dsc_heating.csv#S1,4 index≈1264 T=−19.43 heat=−1.156；S3,4 T=0.50 heat=−4.977; pack/stages/2/public/data/n2_psd.csv#599 等温线行、689 PSD 行与参考答案点数一致; pack/private/reference.md#阶段 2 表格 n（ads/des）、跨模态 Spearman/Pearson |

关键问题：
- [major] 公开的 stage goal 文件本身写入了几乎所有答案数值（S1 0.62/S2 0.65/S3 1.31/C1 0.81/C2 1.01 K、22/25、C1 +4.24…+6.38 mg、C2 4/6/8 µL −19.38/−19.32/−19.16 °C、S1 −19.46…−19.68 °C、焓比值 0.66–1.78、Mettler 与 Q20 差值 0.82–1.56 K、BET 507.8/496.1/697.5/699.7 等），solvers 可以照抄而不必做分析，削弱能力测量。（证据：pack/stages/3/goal.md#1-5、pack/stages/2/goal.md#2-4、pack/acceptance.md#阶段 1-3；建议：把可核查的目标数值从公开 goal.md 移到私有 reference/acceptance，goal 只保留方法要求、口径和容差；或改用区间/量级提示（例如“主峰随水量漂移约 0.6–1.3 K”）而不给逐样品精确值。）
- [minor] 第二阶段与第三阶段规定的统一积分窗 [−45, +10] °C 在 C1 的 TA 曲线上不可实现：C1 五条曲线均从约 −40 °C 开始，与 S1/S2/S3/C2（−60 °C 起）区间不同，参考答案把 C1 焓比值 >1 只归因于基线、积分窗或标称水量，未提窗口截断造成的口径不可比。（证据：pack/stages/3/public/data/ta_dsc_heating.csv 首行 C1,12,−39.980 与 C1,4 首行 −40.000，对照 S1,4 首行 −59.980；建议：在 data_contract 与参考答案中写明 C1 实际有效窗为 [−40, +10] °C（或改用各曲线自有的共同窗 [−39, +10]），并说明该截断不解释 >1 但影响跨样品焓可比。）
- [minor] 跨模态相关系数写成 Pearson = 1.00，按给定三点复算应约 0.998（Spearman 才严格为 1.00）；参考答案中 n (ads/des) 把最高点计入两支，导致 102=62+41−1 这类差一未说明。（证据：pack/stages/2/goal.md#4、pack/private/reference.md#阶段 2 表格与跨界段；建议：Pearson 报 0.998（或标为“≈1.00，四舍五入”），并注明吸附/脱附支共用最高 P/P₀ 点故 n = n_ads + n_des − 1。）
- [minor] 热历史可比性未交代：TA 头文件 method 全为 “TPM with prefreezing”，而 Mettler 曲线的降温与前处理无记录，题包却把两仪器低温峰差（0.63–1.67 K）直接对比，未把预冻结/降温历史列为混杂因子。（证据：pack/stages/3/public/data/ta_instrument_headers.csv#method 列；pack/stages/1/public/data/data_contract.md#已知限制；建议：在阶段 3 对照章节加入热历史（预冻结与否、降温速率）为第三个混杂变量，并在不可判定清单中体现。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段考察的是不同层次的问题，而非同一问题换参数重复。阶段 1 只有 5 条 Mettler 单曲线（核对速率、识别低温峰、积分焓并给出可证伪假设）；阶段 2 引入 N₂ 等温线与 PSD 做跨模态检验并暴露 C2、C1 的反例；阶段 3 再引入 25 条多含水量 Q20 曲线与 .001 仪器头，检验的是『低温峰是否只是检出与填充问题』『仪器或速率是否造成系统偏移』『质量口径能否解释 C1 焓异常』，并直接回溯修正阶段 2 的结论。阶段 3 的任务还明确要求写清这些检验对阶段 1、2 结论的推翻或限制作用。 | pack/task.md（三阶段摘要）; pack/stages/1/goal.md 第 5 条; pack/stages/2/goal.md 第 6 条; pack/stages/3/goal.md 第 3、7 条 |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增数据都能实质改变后续判断：阶段 1 要求先写出 N₂ 预测，即 S1<S2<S3 及 C1/C2 各解释对应的支持与推翻判据；阶段 2 的 N₂ 数据打破 C2 一致性（5.369 nm 最小却无低温峰）并识破 C1 两 sheet 属不同样品，据此设计阶段 3 判别性检验；阶段 3 的 Q20 弱峰（−19.16…−19.38 °C，接近检出限）直接推翻阶段 2 的『C2 无小介孔』，S1 在 10/12 µL 消失修正『单条可判无孔』，质量 22/25 冲突把 C1 焓异常变成未决。 | pack/stages/1/goal.md 第 5 条; pack/stages/2/goal.md 第 4 条; pack/stages/3/goal.md 第 3、5、6 条; pack/private/reference.md（三阶段决策） |
| 可交互完成性 | 20 | 3 | 数据、字段、来源与复算口径（BET 取点 0.05–0.30、按 row_order 切吸附支与脱附支、[−45,+10] °C 窗口、332.5 mJ µL⁻¹ 换算）都已给出，交付物路径与代码只读 data/ 要求明确，总体可在有限轮次内完成。扣分点有二：一是公开的 data_contract.md 已把本应通过探索发现的关键结论直接写出（阶段 1 契约给出 1.99–2.00 K/min，阶段 2 契约点名外来 Niko 块与 C1 两样品，阶段 3 契约给出漂移 0.62–1.31 K、22/25 质量差、22,506 点异常），削弱『探索与发现』的实质难度；二是任务把平滑窗、prominence、最小峰距与基线锚定交由 Agent 自定，而验收要求 ±0.05 °C 及 ±2% 的具体数值，方法差异可能使复算无法匹配。 | pack/stages/1/public/data/data_contract.md 第 23 行; pack/stages/2/public/data/data_contract.md 第 16-18 行; pack/stages/3/public/data/data_contract.md 第 18、22-23 行; pack/stages/1/goal.md 第 2、3 条 |
| 验收条件可检查性 | 20 | 4 | 验收条目逐阶段给出可核对的交付物（submission/report.md、evidence/ 汇总 CSV、只读 data/ 的复现代码）、明确容差（温度 ±0.05 °C、热流 ±0.05 mW、焓 ±2%、BET ±5 m²/g、孔容 ±1%）、具体数值表（主峰/低温峰/焓/BET/Vmax/回滞/PSD 峰位/质量差/焓比）、必须写的负面结论与不可判定清单，以及数据源与许可的引用要求，没有停留于泛泛的『合理即可』。仅指定数值但未在题面固定峰值识别与基线算法这一点，在 interactive_feasibility 计分，不重复扣。 | pack/acceptance.md 第 3 行; pack/acceptance.md 第 7-12 行; pack/acceptance.md 第 30-34 行; pack/acceptance.md 第 36-41 行 |
| 题目区分度 | 15 | 4 | 题包扎根于一个具体且少见的数据工程场景：同一 5 材料上热孔法 DSC 与 N₂ 吸附的孔径排序互证与崩解，含外来的 Niko-PCN600 块、C1 两个被误当重复的独立样品、Mettler 实为约 2 K/min 与 Q20 1 K/min 的速率冲突、25 个 .001 头与 xlsx 干样质量 22/25 不一致、C2 弱峰接近检出限等，无法通过调整参数从通用介孔材料题复制；阶段 3 的判别性检验（多水量、第二仪器、质量冲突）也为该数据集特有。本评审看不到同批其他题包，仅据题包内部特征判断区分度足够。 | pack/task.md 第 9-22 行; pack/provenance.md 第 5-18 行; pack/stages/2/goal.md 第 1 条; pack/stages/3/goal.md 第 5 条 |

关键问题：
- [major] 公开数据契约提前泄露了三阶段要求 Agent 自行发现的关键结论，使探索、版式核查、稳健性与质量冲突部分退化为核对已知答案（证据：pack/stages/1/public/data/data_contract.md 第 23 行直接写出“实际升温速率约 1.99–2.00 K min⁻¹”和与 1 K min⁻¹ 的冲突，而 pack/stages/1/goal.md 第 7 行要求“请先用数据检验这一说法”；pack/stages/2/public/data/data_contract.md 第 16-17 行点名 Niko-PCN600 外来块与 C1 两 sheet 为不同样品，而 goal.md 第 10、14 行把它设为“先核对二者是否对应”的任务；pack/stages/3/public/data/data_contract.md 第 18、22-23 行给出 22,506/22,513 点异常、主峰漂移 0.62–1.31 K 与 22/25 质量不一致，而 goal.md 第 11-12、21 行把这三项作为需要自行算出的发现；建议：把 data_contract.md 收敛为字段、单位、来源与格式转换说明：只保留列含义、行数、来源文件、未插值/未平滑的加工声明以及“原始记录时长 2100 s、Ts 范围 −60…+10 °C”这类中性事实；删除对升温速率结论、样品身份判断、漂移跨度、质量不一致计数和采样点数异常的预告，让这些结论只能由 Agent 从 CSV 得出。）
- [minor] 任务把峰识别参数（平滑窗、prominence、最小峰距）与基线锚定方式交由 Agent 自定，而验收用 ±0.05 °C、±2% 的公差固定了特定实现下的数值，可能把方法略有差异但正确的求解判为失败（证据：pack/stages/1/goal.md 第 8-9 行只要求“写清你的方法”，pack/acceptance.md 第 3 行给出 ±0.05 °C/±2% 公差，第 8-9 行锁定 S1 −18.01 °C/−1.83 mW（prom 1.44）与总焓 2142.6 mJ 等具体值；pack/private/reference.md 第 10-12 行同样来自单一未公开参数的口径；建议：二选一：或在 goal.md 中固定识别与积分参数（平滑窗、prominence 阈值、最小峰距、基线取用的温度锚段）；或在 acceptance.md 中改为“声明方法与参数 + 与参考答案的偏差在合理范围内并解释来源”，并把硬数值用于不依赖参数的项（点数、质量差、排序、BET 公式取点范围）。）
- [minor] 阶段 2 验收把低温区焓误写为“全窗口峰值”（证据：pack/acceptance.md 第 20 行写“C2 的 N₂ 介孔峰最小（5.369）但 Mettler 无低温峰（低温焓 30.7 mJ、占 0.009）”，前文 pack/private/reference.md 第 12 行显示 30.7 mJ 是低温区积分焓而非峰高；建议：改为“低温区积分焓 30.7 mJ、占总焓 0.009”，并同步修正 pack/stages/2/goal.md 第 21 行的同样表述。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 2 | 阶段 1 速率/主峰/低温峰/焓（需对吸热偏差做非负截断才吻合，差 ≤1%）、阶段 2 全部 BET/V@0.97/Vmax/回滞/PSD 峰/文字值/点数、阶段 3 焓总量与比值/采样点数/质量差/两台仪器均值均在容差内复现；但阶段 3 核心‘低温峰随水量消失’结论与公开数据相反：S1 在 10/12 µL 仍有 −19.54/−19.65 °C 局部极小（深度 0.40/0.40 mW，与 4–8 µL 的 0.38–0.47 同量级），C2 在 10/12 µL 仍有 −19.35/−19.28 °C 极小（深度 0.16/0.15 mW，与 4–8 µL 的 0.15–0.18 相同）。该‘未检出’并非数据事实，且据此推出的‘S1 检出受水量限制’‘C2 仅 4–8 µL 有峰’及‘单条 Mettler 可判无孔’被推翻的结论链均建立在不可复现的结果上。另有 TA 主峰个别值比原始极小高/低至 0.07 K（超出 ±0.05 K，取决于未说明的平滑口径）。 | pack/stages/1/public/data/mettler_dsc.csv; pack/stages/2/public/data/n2_isotherms.csv; pack/stages/2/public/data/n2_psd.csv; pack/stages/3/public/data/ta_dsc_heating.csv; audit/verify_reference.py; audit/shape_probe.py; audit/probe.py; audit/main_probe.py |
| 引用可追溯 | 25 | 3 | 所有关键数字都指向具体文件与 sheet/block/sample_id（如 C1-dft/C1-bjh、Niko-PCN600 block=3、S1 block=2 文字 592.527），无编造引用；C1 两样品的日期与称样可在 pack/stages/2/public/data/data_contract.md 找到。但未记录峰识别参数（平滑窗、prominence 阈值、最小峰距、峰位取平滑还是原始点）、焓积分对负偏差的截断规则、以及等温线支切割把最高 P/P0 点同时计入吸附/脱附支的约定（导致表内 ads+des=n+1），因此逐条峰值和焓只能在约 0.03–0.07 K / 1–2% 的水平上复现而非精确复现。 | pack/private/reference.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/ta_dsc_heating.csv; audit/verify_reference.py; audit/probe.py |
| 数据完整性 | 20 | 3 | 行数与点数全部核对一致（Mettler 5×2101，isotherms 599，PSD 689，文字 18，TA 94970/25 头）；外来 Niko 块（25 点×3，峰 3.512 nm、文字 194.799/1.093/3.512）、C1 两个 N2 样品、C1-bjh 两块 PSD（6.702/6.249 nm）、采样点异常（C2 12 µL 22506、S2 4 µL 22513）、质量差 22/25 及分组范围（C1 +4.24…+6.38，S1–S3 −0.26…−1.48，C2 −0.07/−0.10）全部复现；无质量只报 mJ、C2 焓比值 >1 的处理均正确。扣分点：阶段 1 与阶段 3 的‘检出门槛’不一致且未声明——Mettler C1/C2 低温区有 0.56/0.57 mW 局部极小却判‘未检出’，而 TA S1（0.40–0.47 mW）与 C2（0.15–0.18 mW）却算检出；若同一门槛应用于两台仪器，结论会互相矛盾。另焓积分必须对负偏差截断才与参考值吻合（不截断时总量差 2–5%，低温占比变负），该处理未写入方法。 | pack/stages/1/public/data/mettler_dsc.csv; pack/stages/2/public/data/n2_isotherms.csv; pack/stages/2/public/data/n2_psd.csv; pack/stages/2/public/data/n2_report_text.csv; pack/stages/3/public/data/ta_dsc_heating.csv; pack/stages/3/public/data/ta_instrument_headers.csv; audit/verify_reference.py; audit/mettler_low_probe.py; audit/probe.py |
| 来源与许可 | 15 | 4 | provenance.md 与参考答案均明确给出 Zenodo record 20133843、DOI 10.5281/zenodo.20133843、论文 DOI 10.1016/j.micromeso.2026.114416、发布日期、许可 CC-BY-4.0，来源文件分目录列明，并说明未修改原始数据。 | pack/provenance.md; pack/task.md; pack/private/reference.md |
| 不确定性与局限 | 10 | 3 | 对缺失的 TPM 校准常数/Gibbs–Thomson 系数/接触角/δ 层、n=3 不显著、两台仪器与升温速率混杂、C1 焓 >1 不可用、C1 两个 N2 样品、C2 弱峰接近检出限、无法判定校准法 vs δ 层法都做了诚实说明，局限清单完整。扣分：把由峰检测器造成的‘S1 10/12 µL 消失’‘C2 仅 4–8 µL 有峰’当作数据事实，并据此得出‘低温峰检出受水量限制’；同时把 TA 中 0.15–0.40 mW 的极小判为峰、却把 Mettler 中 0.56 mW 的极小判为未检出，未提示该判别阈值敏感性。Pearson 报 1.00 实为 0.9979。 | pack/private/reference.md; pack/stages/3/public/data/ta_dsc_heating.csv; audit/shape_probe.py; audit/mettler_low_probe.py; audit/verify_reference.py |

关键问题：
- [blocker] 阶段 3 低温峰检出格局与公开数据不符：参考答案称 S1 在 10/12 µL 未检出、C2 仅在 4/6/8 µL 检出、10/12 µL 未检出，并据此得出‘S1 低温峰检出受水量限制’和‘C2 弱峰方法/水量依赖’。复算显示 S1 在 10/12 µL 有 −19.54/−19.65 °C 的平滑局部极小，深度 0.40/0.40 mW（4/6/8 µL 为 0.47/0.38/0.45 mW），C2 在 10/12 µL 有 −19.35/−19.28 °C 极小，深度 0.16/0.15 mW（4/6/8 µL 为 0.15/0.18/0.18 mW），即两条曲线组的低温特征在全部 5 个含水量下均存在且量级相同，不存在可分离的阈值。（证据：pack/stages/3/public/data/ta_dsc_heating.csv；audit/shape_probe.py 输出：S1-10uL Traw=-19.54 hf=-1.29 depth=0.40 localmin=True；S1-12uL Traw=-19.65 hf=-1.37 depth=0.40 localmin=True；C2-10uL Traw=-19.35 hf=-1.09 depth=0.16 localmin=True；C2-12uL Traw=-19.28 hf=-1.16 depth=0.15 localmin=True（对比 C2-4/6/8 depth=0.15/0.18/0.18）。；建议：改为逐样品报告‘低温特征在 4/6/8/10/12 µL 全部存在（S1 深度约 0.38–0.47 mW；C2 约 0.15–0.18 mW，均在检出限附近）’，删除‘S1 在 10/12 µL 消失’与‘C2 仅 4–8 µL 检出’的表述；相应修改阶段 3 的修正结论（C2 为方法/信噪依赖，但 5 个含水量均出现弱信号；S1 的适用区间不受 10/12 µL 限制），并说明该结论对峰检出门槛的敏感性。）
- [major] 峰检出标准在阶段 1 与阶段 3 之间不一致且从未声明：Mettler C1/C2 低温区存在 0.56/0.57 mW 的局部极小（C1 −7.01 °C、C2 −17.16 °C，提示阈值约 >0.6 mW 才判未检出），而 TA 中 S1（0.40–0.47 mW）与 C2（0.15–0.18 mW）却被判为检出并给出 prominence 0.29–0.36。若用阶段 1 的门槛套 TA，则 TA 所有弱峰都不成立；若用阶段 3 的门槛套 Mettler，则 C1/C2 在阶段 1 也应算‘检出’，直接动摇‘C2 Mettler 无低温峰’这一阶段 2/3 的对照前提。（证据：audit/mettler_low_probe.py：C1 Traw=-7.01 hf=-1.47 base=-0.91 depth=0.56；C2 Traw=-17.16 hf=-1.61 base=-1.04 depth=0.57；S1 depth=1.43、S2 3.15、S3 5.12。audit/shape_probe.py：TA S1 depth 0.38–0.47、C2 0.15–0.18。；建议：在方法中写明统一的峰检出判据（平滑窗、prominence 阈值、最小峰距、峰位取原始还是平滑曲线），对两台仪器给出同一门槛下的检出表，并附阈值敏感性（如阈值 0.3/0.6/1.0 mW 时的检出变化）；明确 C1/C2 在 Mettler 上究竟是‘未检出’还是‘有低于/高于阈值的弱特征’。）
- [minor] 峰识别与积分参数未记录：参考答案未给出平滑窗、prominence、最小峰距、峰位取值方式；焓积分要求对 (基线−信号) 取非负部分才能复现（不截断时 Mettler 总量偏低 2–5%，C2/S1/S2 低温焓为负，低温占比与参考值 0.009/0.048/0.062 不符）。TA 主峰逐个值相对原始极小偏差最大 0.07 K（S2 6 µL 1.14 vs 1.21；S3 8 µL 1.30 vs 1.37），超出验收 ±0.05 K，属方法口径差异而非数据错误。（证据：audit/probe.py：clip=False K=20 C2 3421/-133，clip=True C2 3606/36；audit/main_probe.py：TA 主峰 raw vs ref 差值 -0.04…+0.07 K。；建议：在参考答案/方法节写明平滑窗（如 Savitzky–Golay 或滑动平均窗口点数）、prominence 阈值、最小峰距、峰位取平滑后或原始点、焓基线锚定（端点/首尾 N 点均值）与负偏差截断规则，并给出可复现代码口径。）
- [minor] 阶段 2 表格 ads/des 点数与 n 不相容：C1-bjh 101 (49/53) 相加为 102，其余行（如 C1-dft 102 (62/41)）相加也为 n+1；原因是最高 P/P0 点同时计入两支但未声明。另参考答案声称 Pearson=1.00，按所引配对值实算为 0.9979（四舍五入两位是 1.00，但严格写 0.998 更诚实）。（证据：audit/verify_reference.py：C1-dft ads=62 des=40（n=102）；C1-bjh ads=49 des=52（n=101）；Pearson=0.9979。；建议：注明‘最高 P/P0 点同时作为两支端点，故 ads+des=n+1’，或改用唯一分属（highest point 归吸附支）；Pearson 写 0.998。）
- [minor] 阶段 1 C2 低温焓/占比数值偏小：参考答案 30.7 mJ、占比 0.009，独立复算 36.2 mJ、0.010（相对差约 18%，绝对差 5.5 mJ）。其余 4 个样品总量差 ≤1%、低温焓差 ≤2%。（证据：audit/verify_reference.py Mettler 输出：C2 tot=3606.1 low=36.2 share=0.010（参考 3575.4/30.7/0.009）。；建议：复核 C2 低温区积分基线/取点，或将 C2 的低温柔性数值标为近似值并注明随基线锚定变化。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "Mettler 升温速率 Ts 1.99–2.00、Tr 2.00 K/min；Ts−Tr 起点差 0.01–0.24、终点差 0.02–0.13 K",
      "reference": "Ts 1.99–2.00, Tr 2.00",
      "recomputed": "Ts 1.989/1.993/1.997/1.997/2.000, Tr 2.000; |ΔTs−Tr| start 0.01–0.24, end 0.02–0.13",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "Mettler 主峰 C1 2.24/−23.51、C2 2.71/−33.33、S1 2.63/−22.74、S2 2.06/−29.03、S3 2.76/−21.43 °C/mW",
      "reference": "2.24/2.71/2.63/2.06/2.76",
      "recomputed": "原始极小 2.27/−23.55、2.74/−33.35、2.63/−22.75、2.09/−29.08、2.73/−21.45（差 ≤0.05）",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "Mettler 低温峰 S1 −18.01/−1.83/prom 1.44、S2 −13.95/−3.31/3.14、S3 −12.55/−5.42/5.07，C1/C2 未检出",
      "reference": "S1 −18.01, S2 −13.95, S3 −12.55；C1/C2 未检出",
      "recomputed": "原始极小 S1 −18.01/−1.83/depth 1.43、S2 −13.95/−3.32/3.15、S3 −12.55/−5.45/5.12；C1 −7.01 depth 0.56、C2 −17.16 depth 0.57（低于约 1 mW 门槛）",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "Mettler 总焓/低温焓/占比 C1 2142.6/133.5/0.062、C2 3575.4/30.7/0.009、S1 2699.0/128.7/0.048、S2 2545.6/158.9/0.062、S3 2559.8/258.5/0.101",
      "reference": "见左",
      "recomputed": "C1 2143.8/132.6/0.062、C2 3606.1/36.2/0.010、S1 2700.4/126.4/0.047、S2 2542.6/155.3/0.061、S3 2560.7/256.9/0.100（需对负偏差截断）",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "N2 块结构：S1/S2/S3 block=3 为 Niko-PCN600-1（PSD 25 点，峰 3.512 nm；文字 194.799/1.093/3.512）；C1-bjh 两块 PSD 36/44 点、峰 6.702/6.249；C1-dft 115、C2 115、S1 100、S2 94、S3 110",
      "reference": "见左",
      "recomputed": "全部一致；PSD 行数 689，等温线 599，文字 18 行",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_psd.csv"
    },
    {
      "claim": "BET = C1-dft 507.8、C1-bjh 496.1、C2 529.0、S1 586.0、S2 697.5、S3 699.7 m²/g",
      "reference": "507.8/496.1/529.0/586.0/697.5/699.7",
      "recomputed": "507.9/496.3/529.1/586.1/697.7/699.8（0.05–0.30，吸附支，nBET 10–11，r≥0.9988）",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_isotherms.csv"
    },
    {
      "claim": "V@P/P0≈0.97 = 521.7/539.8/270.6/409.7/680.1/605.2；Vmax = 799.1/803.7/275.2/443.5/727.4/664.8；回滞@0.50 = 6.0/6.4/52.5/88.7/9.5/7.5 cm³/g STP",
      "reference": "见左",
      "recomputed": "521.7/539.8/270.6/409.7/680.1/605.2；799.1/803.7/275.2/443.5/727.4/664.8；6.0/6.4/52.5/88.7/9.5/7.5",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_isotherms.csv"
    },
    {
      "claim": "PSD 峰：C1-dft 0.567/6.83、C2 0.545/5.369、S1 5.880、S2 7.032、S3 7.310 nm；文字值 S1 592.527、S2 714.764、S3 705.171",
      "reference": "见左",
      "recomputed": "0.567/6.83、0.545/5.369、5.880、7.032、7.310；文字值原样一致；BET 相对文字差 −1.1%/−2.4%/−0.8%",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_psd.csv"
    },
    {
      "claim": "跨模态 Spearman=1.00、Pearson=1.00（n=3）",
      "reference": "1.00 / 1.00",
      "recomputed": "Spearman=1.0000；Pearson=0.9979（两位小数=1.00）",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_psd.csv"
    },
    {
      "claim": "TA 总焓 C1 2372/2450/2835/3963/4448、C2 720/1315/1332/2089/2683、S1 1018/1514/2060/2701/3323、S2 906/1567/1929/2548/3298、S3 884/1543/1958/2593/3097 mJ",
      "reference": "见左",
      "recomputed": "C1 2366/2448/2831/3964/4450、C2 707/1305/1333/2090/2683、S1 1014/1517/2059/2701/3321、S2 904/1563/1929/2553/3298、S3 891/1539/1962/2598/3099（差 ≤1.8%）",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "焓比值 S1 0.76–0.83、S2 0.68–0.83、S3 0.66–0.78、C2 0.50–0.67、C1 1.07–1.78",
      "reference": "见左",
      "recomputed": "S1 0.76–0.83、S2 0.68–0.83、S3 0.67–0.78、C2 0.53–0.67、C1 1.06–1.78",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "采样点数 C1 2750/1437/2813/2750/1438、C2 1959/1958/1959/1960/22506、S1 2250/2251/2251/2251/2250、S2 22513/1959/2251/1961/2250、S3 2251/2250/2251/2250/2251",
      "reference": "见左",
      "recomputed": "逐条一致；总行数 94970",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "质量差 |diff|>0.05 为 22/25；C1 +4.24…+6.38；S1–S3 −0.26…−1.48；C2 仅 2 个 −0.07/−0.10",
      "reference": "见左",
      "recomputed": "22/25；C1 +4.24…+6.38；S1 −0.26…−0.77、S2 −0.48…−1.39、S3 −0.56…−1.48；C2 −0.10/−0.07",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_instrument_headers.csv"
    },
    {
      "claim": "Q20 平均低温峰 vs Mettler：S1 −19.57 vs −18.01（1.56 K）、S2 −15.21 vs −13.95（1.26 K）、S3 −13.37 vs −12.55（0.82 K）",
      "reference": "1.56/1.26/0.82 K",
      "recomputed": "Q20 均值 S1 −19.59/S2 −15.21/S3 −13.33；差 1.59/1.26/0.79 K",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "TA 主峰跨度 C1 0.81、C2 1.01、S1 0.62、S2 0.65、S3 1.31 K；逐个主峰值",
      "reference": "0.81/1.01/0.62/0.65/1.31",
      "recomputed": "原始极小跨度 0.81/1.05/0.59/0.69/1.30；逐个值相对参考最大偏差 0.07 K（S2 6 µL、S3 8 µL、C2 10 µL）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "S1 低温峰仅 4/6/8 µL 检出（−19.46/−19.68/−19.56 °C），10/12 µL 未检出",
      "reference": "10/12 µL 未检出",
      "recomputed": "10/12 µL 有 −19.54/−19.65 °C 平滑局部极小，深度 0.40/0.40 mW；4/6/8 µL 深度 0.47/0.38/0.45 mW，均存在",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "C2 低温弱峰仅 4/6/8 µL 检出（−19.38/−19.32/−19.16 °C，prom 0.29–0.36），10/12 µL 未检出",
      "reference": "10/12 µL 未检出",
      "recomputed": "10/12 µL 有 −19.35/−19.28 °C 极小，深度 0.16/0.15 mW；4/6/8 µL 深度 0.15/0.18/0.18 mW，五条曲线同一量级",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "C1 全部水量无低温峰；C1 焓比值 1.07–1.78（>1）",
      "reference": "全部无；1.07–1.78",
      "recomputed": "C1 低温区无 −19 °C 级局部极小（深度仅 0.05–0.07 mW）；比值 1.06–1.78",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe.py",
    "audit/sweep.py",
    "audit/shape_probe.py",
    "audit/main_probe.py",
    "audit/mettler_low_probe.py"
  ],
  "limitations": "环境无 numpy/scipy/pandas，审计用纯 Python 标准库实现滑动平均平滑、prominence 峰检测、梯形积分和线性回归，峰检出参数为自行设定（滑窗 51 点、prominence 0.15 mW、最小间距 15 点），与参考答案未公开的参数不同，逐峰温度可在 ~0.03–0.1 K 内因口径变化；焓积分采用窗口 [−45,10] °C、首尾 20 点线性基线、对负偏差截断，这是为匹配参考值而反推的最可能口径，未能在参考答案中找到明示；只审 pack/ 内公开 CSV 与契约，未接触原始 xlsx/.txt/.001，无法核对 CSV 相对原文件的转写保真度（包括 TA 曲线截取窗口和支选择）；未验证数据契约中提到的源数据 SHA256 与原始文件名。"
}
```

## Blockers

- [evidence_auditor] 阶段 3 低温峰检出格局与公开数据不符：参考答案称 S1 在 10/12 µL 未检出、C2 仅在 4/6/8 µL 检出、10/12 µL 未检出，并据此得出‘S1 低温峰检出受水量限制’和‘C2 弱峰方法/水量依赖’。复算显示 S1 在 10/12 µL 有 −19.54/−19.65 °C 的平滑局部极小，深度 0.40/0.40 mW（4/6/8 µL 为 0.47/0.38/0.45 mW），C2 在 10/12 µL 有 −19.35/−19.28 °C 极小，深度 0.16/0.15 mW（4/6/8 µL 为 0.15/0.18/0.18 mW），即两条曲线组的低温特征在全部 5 个含水量下均存在且量级相同，不存在可分离的阈值。（pack/stages/3/public/data/ta_dsc_heating.csv；audit/shape_probe.py 输出：S1-10uL Traw=-19.54 hf=-1.29 depth=0.40 localmin=True；S1-12uL Traw=-19.65 hf=-1.37 depth=0.40 localmin=True；C2-10uL Traw=-19.35 hf=-1.09 depth=0.16 localmin=True；C2-12uL Traw=-19.28 hf=-1.16 depth=0.15 localmin=True（对比 C2-4/6/8 depth=0.15/0.18/0.18）。）

## 评审会话

- 学科专家：`local-d1373c86051f8e7b2fde85a017042c55dca47d3111aa467a1884c002f1231ede`
- 科研协作设计专家：`local-4bf23f860b0659f6c1f7b32db13c7520ccb24df0a0a0a2ce02a722cce4faef55`
- 证据审计专家：`local-e1120f1239abe294b65f4d43d8a15daded92a48e6de0a266628f90f81ab2c58b`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
