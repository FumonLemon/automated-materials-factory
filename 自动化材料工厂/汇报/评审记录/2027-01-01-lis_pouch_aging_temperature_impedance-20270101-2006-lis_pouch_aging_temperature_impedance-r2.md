# 题包评审报告：lis_pouch_aging_temperature_impedance / 20270101-2006-lis_pouch_aging_temperature_impedance-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:07:54+08:00 · 完成：2027-01-01T20:07:54+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包研究问题真实可证伪、量纲与条件标注规范、可比性与删失/重复块/异常点处理严谨，参考答案所有关键数值经复算与公开 CSV 一致且外推克制，仅有两处措辞可再收紧（“shuttle 否定”的机制含义与 50 °C Cell2 峰高的“异常”定性），判定通过。 |
| 科研协作设计专家 | 91.25 | pass | 三阶段递进扎实（shuttle 否证→阻抗分区→电芯级 dV 与决策表），新证据能反复推翻上一轮朴素结论，验收条件可逐条机械核对；仅 data_contract 中 HV+LV=capacity 的误注与阶段3“峰数”要求未进验收两处小瑕疵。 |
| 证据审计专家 | 100.0 | pass | 参考参考答案与独立复算高度一致：8 个公开 CSV 行数、全部关键容量/寿命/HV/CE/shuttle/电阻/EIS/dV 数值与 Cell 间分歧统计逐项吻合，重复块、异常点与局限处理诚实；仅有两处 minor（shuttle 表省略重复块行、0001 内部核对声明不可由公开数据复核）。 |

- **总分：95.0 / 100**（三角色等权平均，最低角色 91.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：10–50 °C 循环寿命非单调、shuttle current 能否排序寿命、低温早衰是阻抗主导还是 shuttle 主导，都是 Li–S 老化领域的核心争议，且每个假设都给出了可被判定的预测（shuttle 最大值排序 vs 50 % 寿命排序；10 °C DOD70 分区增量）。机制标签与领域常识一致（Re≈欧姆/电解液、Rint≈界面、Rct≈电荷转移、Rdiff≈扩散；HV(≈2.3 V)平台对应高阶多硫化物/S8→Li2S4 转化，LV(≈2.1 V)对应 Li2S4→Li2S），没有明显科学错误。参考答案还正确否定了“越热越差”的朴素直觉（10 °C 154.2 圈 vs 30 °C 380.3 圈），并把低温机理限定为“有限支持、需 post-mortem/DRT”，未把相关性写成机制。 | pack/task.md#研究背景/三阶段; pack/stages/1/goal.md#7; pack/private/reference.md#阶段 1 与最终决策表 |
| 量纲、单位与条件 | 25 | 4 | 量纲使用正确：温度 °C、充放倍率 0.1C/0.2C 等 C-rate、DOD 百分比、电压 V、EIS 示例谱 mΩ 均标注规范；归一化容量与 CE 明确标为无量纲；dQ/dV 表头 [V/Ah] 被指出量纲可疑（应为 Ah/V），未偷偷换算。源数据缺失的单位（shuttle current、resistance、EIS 表、DV height/width）全部标注“未公开”并拒绝编造，这符合验收要求。仅存的量纲缺口是源数据本身未给出（errorbar 定义、CE 定义、归一化基线），题包已作为“未公开”显式列出而非填补。 | pack/stages/1/public/data/data_contract.md#shuttle_current.csv; pack/stages/2/public/data/data_contract.md#单位未公开; pack/stages/3/public/data/data_contract.md#dv_dq_example.csv 与 eis_example_spectrum.csv; pack/private/reference.md#局限清单 |
| 对照与可比性 | 25 | 4 | 对试样状态与可比性的处理到位：识别出 30oC 与 0.1C/0.2C 两个块逐值完全相同（容量/shuttle/电阻/EIS/dV 全同，故唯一条件 9 个而非 10 个）；指出 0007 的“10 %/70 % DOD”与 0008/0009 的“DOD15/DOD70”列名不同、不可当同一测量条件；指出 0008/0009 无电芯标签、0005 每条件仅 2 电芯且无统计重复；显式警告跨圈窗比较问题（10 °C EIS 止于 80 圈、40 °C 止于 60 圈，而 30/50 °C 到 100 圈）；列出 Cell1/Cell2 序列长度不平衡（20 °C 240/200、30 °C 400/380、40 °C 100/120、0.1C/0.5C 80/160）；并把 40 °C 容量作右删失处理、拒绝外推寿命。热历史/化成/静置/E:S 比与堆叠压力未公开也写入局限。 | pack/stages/1/public/data/capacity_plateau.csv（30oC 与 0.1C/0.2C 块逐行相同）; pack/stages/2/public/data/eis_resistance_temperature.csv 与 eis_resistance_current.csv（30oC 块 == 0.1C/0.2C 块）; pack/private/reference.md#阶段 2 跨圈窗警告、阶段 3 序列不平衡、局限清单; pack/stages/3/public/data/dv_peaks.csv |
| 数据与结论一致性 | 25 | 3 | 我复算了关键数值，全部与公开 CSV 吻合：10 °C 容量 0.8496→0.803→0.7815、末圈 0.4127、50 % 寿命 154.2 圈（140–160 线性插值）；30 °C 380.3、50 °C 207.8、0.2C/0.2C 57.2、0.3C/0.2C 25.0；HV 占比 10 °C −5.3 %、40 °C +4.0 %；CE 出现 1.077/1.043 >1；shuttle 峰值 30 °C 0.1810、50 °C 0.1607、40 °C 0.1964（仅 3 点）；EIS DOD70 全部分量倍数（10 °C Re ×5.3、Rint ×4.1、Rct ×2.3、Rdiff ×2.8；20 °C Rdiff ×11.3；30 °C Rct ×1.06、Rdiff ×0.95、Rint 起点 0.324；40 °C ×1.2/×10.2/×1.9/×2.1；50 °C Re ×0.86、Rdiff ×6.84）；倍率 EIS（0.2C/0.2C Re ×5.0、0.3C/0.2C Re ×10.2）；0007 的 R10/R70 首末值（如 40 °C R10 50.45→30.9 降、R70 47.75→68.35 升）；示例谱 51 点 Re 19.757–91.381 mΩ；示例曲线 1,120 点 V 2.1284–2.4496、dq/dv 最大 3.1772。结论均带“支持/否定/未决”边界，未外推 40 °C 寿命、未把异常点当物理跃迁。扣分点：一是把“shuttle 排序寿命→否定”写得较斩钉截铁，而该表本身定义未公开、温度依赖性天然存在、采样点数不等（10 °C 5 点 vs 30 °C 11 点），更严谨的表述应是“所报数值不支持该排序”，而非机制层面的 shuttle 否定（题包虽在末行把跨条件绝对比较列为未决，但未在否定条目中提示温度共变）；二是把 50 °C Cell2 末圈 height 0.681 归为“异常/单电芯事件”，但该序列从 0 圈 0.3076 单调升到 200 圈 0.7302，属渐进性电芯分歧而非单点伪影。 | pack/stages/1/public/data/capacity_plateau.csv; pack/stages/1/public/data/shuttle_current.csv（10oC 5 点 0–160；30oC 11 点 0–400）; pack/stages/2/public/data/eis_resistance_temperature.csv、eis_resistance_current.csv、resistance_10_70dod.csv; pack/stages/3/public/data/dv_peaks.csv（50oC Cell2 height 0.3076→0.7302→0.6814）; pack/private/reference.md#阶段 3 与最终决策表 |

关键问题：
- [minor] “shuttle current 排序寿命→否定”的表述偏强：shuttle current 在该数据集中无定义、无单位、无测量电位/SOC 条件，且其数值本身随温度活化、采样点数不等（10 °C 仅 5 点 0–160 圈，30 °C 11 点 0–400 圈）。作为给定数值的序数排序检验，否定成立；但这不能读作对 shuttle 机制的否定，参考答案未在否定条目旁提示温度共变这一混淆。（证据：pack/private/reference.md 第 49 行与最终决策表第 133 行；pack/stages/1/public/data/shuttle_current.csv；pack/stages/1/public/data/data_contract.md（单位未公开）；建议：把该条改为“所报 shuttle 数值不能排序寿命（序数意义，对未知单位不敏感）”，并补充一句：shuttle 电流随温度活化、测量定义未公开，故不能据此对 shuttle 机制本身下否定结论，仍需同温度/同 SOC/同电位条件下的 shuttle 定量比较。）
- [minor] 将 50 °C Cell2 末圈 peak height 0.681 归为“异常/单电芯事件”略有偏差：该 (condition, cell) 序列从 0 圈 0.3076 单调升到 200 圈 0.7302 再回落到 0.6814，是渐进放大的电芯间分歧，而非孤立单点伪影；不应暗示可在统计或均值计算中当作离群点剔除。（证据：pack/stages/3/public/data/dv_peaks.csv 第 110–121 行；pack/private/reference.md 第 122、125、150 行；建议：改为“50 °C Cell2 的峰高从 0.308 单调升到 0.730（200 圈），末圈 0.681 相对 Cell1 0.415 偏高，属渐进性电芯分歧（仅 2 电芯，不能判断是群体行为还是个体差异）”，保留原值，不做剔除。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段承担不同的认知任务，并非把同一问题换参数重复三遍。阶段1只做探索：容量和半寿命、HV/LV 平台占比、CE、shuttle，明确否证“shuttle 排序寿命”，并留下“温度老化非单调”的谜题和两条待检验机制假设；阶段2新增两类数据（DOD 电阻和 EIS 四分量），恰好是能分区检验阶段1假设的新信息，任务就是按 Re、Rint、Rct、Rdiff 分摊增量并交叉验证；阶段3转向 Cell1/Cell2 的 dV 峰轨迹和决策表，检验的是电芯级分歧与 HV 平台是否构成早衰信号，收束成“支持/否定/未决”。三阶段的问题对象、证据类型和结论层级各不相同，递进自然。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新数据都足以迫使研究者修正上一轮结论，甚至推翻直观解释。阶段2出现 20 °C Rdiff ×11.3、Rct ×4.8 而寿命 >240 圈，直接打掉“相对阻抗增量可排序寿命”的朴素推论；30 °C Rint70 首值 0.324 使 ×46.3 不可信；50 °C 60 圈 Rdiff70=798.0 相对 50 圈 180.2 突变；40 °C EIS 止于 60 圈使跨条件比较不成立；0007 的“10 %/70 % DOD”与 0008 的“DOD15/DOD70”列名不同；阶段1 的 shuttle 否证结论因此被强化而非照搬。阶段3再给出 40 °C 成为唯一峰位下移（−0.0220/−0.0104 V）而 HV 占比 +4.0 % 的对立观察、50 °C Cell2 末圈 height 0.681 对 Cell1 0.415 的单电芯分歧，以及序列长度不平衡，这些都要求改写 40 °C 排名为“未决”，并重估“细胞分歧作快充早衰信号”。 | pack/stages/2/goal.md; pack/stages/2/public/data/eis_resistance_temperature.csv; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 数据量很小（阶段1 两个 CSV 共 165 行，阶段2 三个共 149 行，阶段3 含 1,120 行示例曲线），全部字段和派生方式在 data_contract 中交代，无需外部工具或私有数据，一个只读 CSV 的脚本即可复算全部数值；goal 也逐条列出了要算的量。扣分点是有两处可能造成返工的模糊或错误：阶段1 data_contract 写“HV+LV = capacity”，但 CSV 中 100 圈时 hv+lv=1.000 而 capacity=0.781，实际是占比，阶段1 任务1要求“归一化占比”却未说明用哪一口径，用错口径会全盘算错；此外验收要求的每股精确数值（跨 3 阶段数十个）需要一次性把脚本算全，轮次压力偏大，需自行发现异常点和重复块后再回补。 | pack/stages/1/public/data/data_contract.md; pack/stages/1/goal.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎逐条可机械核验：指定报告路径 submission/report.md、证据表 CSV、可复现代码只读 data/；要求注明 Zenodo 16527416、论文 DOI 与 CC-BY-4.0；给出具体目标数值和排序（50 % 寿命 154.2/380.3/207.8 圈、100 圈容量排序、HV 变化 −5.3 %/+4.0 %、×46.3 不可信、798.0 疑似拟合失败、Cell 间 /Δpeak position/ 均值 0.0016–0.0242 V、示例谱 51 点与 Re 19.757–91.381 mΩ、示例曲线 1,120 点）、决策表必须覆盖的九条说法与必列局限清单，并禁止出现 private/reference 标记。剩余不足是阶段3 goal 要求报告示例曲线“峰数”，验收条件未对应检查；反作弊与复算口径仍以描述性句子为主。 | pack/acceptance.md; pack/stages/3/goal.md; pack/provenance.md |
| 题目区分度 | 15 | 3 | 就题包自身看，区分度很高：绑定单一真实数据集（Zenodo 16527416 / CEJ 2025 锂硫软包电芯）并围绕该数据集独有的异常设计推理链（30 °C 与 0.1C/0.2C 重复块、HV/LV errorbar 互为相反数、CE>1、DOD15 与 10 % DOD 列名不一致、50 °C 60 圈疑似拟合失败点、无标签示例谱与示例曲线），不是换温度、换倍率就可以照搬的模板题。但我只能读到本工作区题包，无法核对同批其余题包，故不给满分。 | pack/task.md; pack/provenance.md; pack/acceptance.md |

关键问题：
- [minor] 阶段1 data_contract 中 `capacity | ... | 无量纲；HV+LV = capacity` 与实际数据矛盾：CSV 中 hv_capacity+lv_capacity 始终为 1（如 10 °C 100 圈 hv=0.680027、lv=0.319973、capacity=0.781456），HV/LV 列本身已是占比。阶段1 任务1要求“HV/LV 平台在 0 圈和 100 圈的归一化占比”，未说明是直接取列还是除以 capacity，按错误注释计算会得到 0.870 而非验收要求的 0.680。（证据：pack/stages/1/public/data/data_contract.md（第11行）；pack/stages/1/public/data/capacity_plateau.csv（10oC 100 圈行）；pack/acceptance.md（第13行）；建议：把 data_contract 该行改为“HV/LV 为占同圈总容量的归一化占比，HV+LV=1（0 圈 capacity=1）”，并在阶段1 goal 任务1写明“HV 占比直接取 hv_capacity 列，不再除以 capacity”。）
- [minor] 阶段3 goal 第5条要求报告示例曲线的“峰数”，但 acceptance.md 的阶段3验收项只核对点数、电压范围与 dQ/dV 范围，未包含峰数，交付物与验收口径不完全对齐。（证据：pack/stages/3/goal.md（任务5）；pack/acceptance.md（第33行）；建议：要么在 acceptance.md 第33行补上“报告峰数（及数峰方法）”，要么从阶段3 goal 任务5 中删去“峰数”，保持两处一致。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本从公开 CSV 复算了参考答案全部关键数值：8 个文件行数（105/60/102/28/19/203/51/1120）全部一致；50 % 寿命 10 °C 154.2、30 °C 380.3、50 °C 207.8、20 °C/40 °C 未达；100 圈容量排序 20 °C 0.811 > 30 °C 0.783 ≈ 10 °C 0.781 > 40 °C 0.761 > 50 °C 0.699；HV@0→100 变化 −5.305 %/+1.067 %/+4.044 %/+1.299 %/−2.405 %；shuttle 最大值与所在圈号（0.0490@160、0.0639@160、0.1810@120、0.1964@80、0.1607@80 等）；0007 R10/R70 首末值与倍数（×5.1/×3.2/×3.7/×1.4/×3.2/×0.9/×1.9/×5.8/×8.2）；EIS 温度组各分量首末值与倍数（如 10 °C Re ×5.3、20 °C Rdiff ×11.3、30 °C Rint ×46.3、40 °C 截止 60 圈、50 °C Rdiff ×6.8）；倍率 EIS 倍数（0.2C/0.2C Re ×5.0、0.3C/0.2C Re ×10.2、0.1C/1C Re ×1.2/Rct ×2.6/Rdiff ×2.8）；dv_peaks 每 (condition,cell) 点数/圈范围/首末值与 9 组 Cell 间 /Δpos/ 均值/最大；示例谱与示例曲线的点数、范围、偏差（19.757–91.381 mΩ、偏差 0.003–0.636、−0.0589–3.1772）均与参考一致。仅少数文字表述（如“10 °C 整体水平最低”）带已声明的限定语，不构成数值错误。 | audit/verify_reference.py; pack/stages/1/public/data/capacity_plateau.csv; pack/stages/1/public/data/shuttle_current.csv; pack/stages/2/public/data/resistance_10_70dod.csv; pack/stages/2/public/data/eis_resistance_temperature.csv; pack/stages/2/public/data/eis_resistance_current.csv; pack/stages/3/public/data/dv_peaks.csv; pack/stages/3/public/data/eis_example_spectrum.csv; pack/stages/3/public/data/dv_dq_example.csv |
| 引用可追溯 | 25 | 4 | 每个关键数值都能对应到具体公开文件 + condition + cycles（或 cells），如 10 °C EIS 的 [0,20,40,80]、50 °C 的 [0,10,40,50,60,70,80,100] 缺失 20/30 圈、30 °C 0 圈 Rint70=0.324、50 °C 60 圈 Rdiff70=798.003、0.1C/1C HV@0=0.767 等均在公开 CSV 中定位到行级条件。唯一缺口是 shuttle 表只列 9 个条件、省略了与 30oC 逐值相同的 0.1C/0.2C 块（正文已声明该块是重复块），属可追溯性瑕疵而非错误。 | audit/verify_reference.py; pack/stages/1/public/data/shuttle_current.csv; pack/stages/2/public/data/eis_resistance_temperature.csv |
| 数据完整性 | 20 | 4 | 行数、条件块数（10 个）、重复块检测（30oC 与 0.1C/0.2C 在 capacity/shuttle/resistance/EIS/dv_peaks 五处逐值一致）、0008 `30oC` 与 0009 `0.1C/0.2C` 逐值一致（脚本比较 6 行 8 列均 True）、HV/LV errorbar 互为相反数（全表验证）、0.1C/0.5C 100–160 圈 4 个点 errorbar 为 0、CE>1 的具体点（10 °C 1.077@20、20 °C 1.032 区间内与 1.043@220）、单位缺失声明（shuttle/resistance/EIS/DV 均未给，仅示例谱轴 mΩ）与 provenance 与 data_contract 一致；异常点处理（保留原值 + 标注疑似，不剔除也不据此算跃升）明确且与原始值一致。 | audit/verify_reference.py; pack/provenance.md; pack/stages/1/public/data/capacity_plateau.csv; pack/stages/2/public/data/eis_resistance_current.csv; pack/stages/3/public/data/dv_peaks.csv |
| 来源与许可 | 15 | 4 | 参考答案同时给出 Zenodo record 16527416、DOI 10.5281/zenodo.16527416、论文 DOI 10.1016/j.cej.2025.170341 与 CC-BY-4.0 许可，与 task.md/provenance.md 完全一致；并声明公开 CSV 由源文件派生、数值逐字保留，未把数据声称为原创。provenance 还列出各公开文件对应的源文件名与派生操作。局限：本审计无法联网核验 Zenodo 记录的当前字段，只能核对题包内一致性。 | pack/task.md; pack/provenance.md; pack/private/reference.md |
| 不确定性与局限 | 10 | 4 | 明确区分支持/否定/未决：40 °C 右删失不得外推、跨圈窗（10 °C EIS 止 80 圈、40 °C 止 60 圈）不可直接比较爬升速率、20 °C Rdiff ×11.3 相对增量大却寿命 >240 圈、30 °C“阻抗平稳”仅限 Rct/Rdiff（Re 仍 ×2.6）、低温机制为“有限支持需 post-mortem/DRT”、无统计重复不做显著性/因果、绝对电阻/shuttle 因单位缺失不可跨条件定量、示例谱/示例曲线无条件标签不可归因、errorbar/CE 定义未公开、异常点只标注不剔除；并给出至少 5 条可证伪后续实验与判据。仅 0001 的“右两列是左两列前 29,656 行精确副本”无法从公开数据复核（该文件未公开），但已在 provenance 中说明原因，属不可复核而非编造。 | pack/private/reference.md; pack/provenance.md; pack/acceptance.md |

关键问题：
- [minor] 阶段 1 shuttle 表只列出 9 个条件，漏掉与 `30oC` 逐值完全相同的 `0.1C/0.2C` 块（该块 11 点、最大 0.1810@120），与正文“10 个条件块 / 60 行”的计数不完全对齐（证据：audit/verify_reference.py 输出：shuttle 10 块合计 5+6+11+3+12+11+3+4+2+3=60 行，参考表仅 9 行；`pack/stages/1/public/data/shuttle_current.csv` 中 `0.1C/0.2C` 与 `30oC` 序列一致；建议：在 shuttle 表补一行 `0.1C/0.2C`（与 30oC 相同并注明重复块），或明确写“表中省略与 30oC 重复的 0.1C/0.2C 块”）
- [minor] provenance 中关于 0001 原始 trace “右两列是左两列前 29,656 行的精确副本”的说法无法由公开 CSV 验证（0001 未公开）（证据：pack/provenance.md 第 29 行；pack/stages 下无对应 0001 派生文件；建议：在该句标注“基于源文件内部核对、公开数据不含 0001，评审/读者无法复核”，或在 evidence 中保留可复算的校验摘要）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "capacity_plateau.csv 105 行、10 块；shuttle_current.csv 60 行",
      "reference": "105 / 10 块 / 60",
      "recomputed": "105 / 10 块 / 60",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "10 °C 50 % 寿命 154.2、30 °C 380.3、50 °C 207.8；20/40 °C 未达",
      "reference": "154.2 / 380.3 / 207.8 / 未达",
      "recomputed": "154.2 / 380.3 / 207.8 / None",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "100 圈容量排序 20 °C 0.811 > 30 °C 0.783 ≈ 10 °C 0.781 > 40 °C 0.761 > 50 °C 0.699",
      "reference": "0.811>0.783>0.781>0.761>0.699",
      "recomputed": "0.811>0.783>0.781>0.761>0.699",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "HV@0→100 相对变化 10 °C −5.3 %、20 °C −2.4 %、30 °C +1.1 %、40 °C +4.0 %、50 °C +1.3 %",
      "reference": "−5.3/−2.4/+1.1/+4.0/+1.3",
      "recomputed": "−5.305/−2.405/+1.067/+4.044/+1.299",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "30oC 与 0.1C/0.2C 除条件名外逐值完全相同（唯一条件 9 个）",
      "reference": "True",
      "recomputed": "True（capacity/shuttle/resistance/EIS/dv_peaks 五处均 True）",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "hv_errbar == -lv_errbar；0.1C/0.5C 100–160 圈 errorbar 为 0",
      "reference": "是 / 4 点",
      "recomputed": "全表 True / 4 点 (100,120,140,160)",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "CE 均值 20–100：10 °C 0.975(0.944–1.077)、20 °C 0.995(0.974–1.032)、30 °C 0.851、40 °C 0.743、50 °C 0.714(0.640–0.844)",
      "reference": "0.975/0.995/0.851/0.743/0.714",
      "recomputed": "0.975/0.995/0.851/0.743/0.714（min–max 同）",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "20 °C CE 全序列最大 1.043@220",
      "reference": "1.043@220",
      "recomputed": "1.043@220",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "0.1C/0.2C、0.1C/0.5C、0.1C/1C 100 圈容量同为 0.783",
      "reference": "0.783×3",
      "recomputed": "0.7827/0.7830/0.7826",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "shuttle 最大值/圈：10 °C 0.0490@160、20 °C 0.0639@160、30 °C 0.1810@120、40 °C 0.1964@80、50 °C 0.1607@80、0.1C/0.5C 0.1813@80、0.1C/1C 0.0647@120、0.2C/0.2C 0.0632@40、0.3C/0.2C 0.0785@20",
      "reference": "同上",
      "recomputed": "全部一致（@0 与 @40 值亦一致）",
      "status": "matched",
      "source": "pack/stages/1/public/data/shuttle_current.csv"
    },
    {
      "claim": "resistance_10_70dod.csv 102 行；R70 倍数 10/20/30/40/50 °C = ×5.1/×3.2/×3.7/×1.4/×3.2，倍率 = ×0.9/×1.9/×5.8/×8.2",
      "reference": "同上",
      "recomputed": "102 行；×5.1/×3.2/×3.7/×1.4/×3.2；×0.9/×1.9/×5.8/×8.2",
      "status": "matched",
      "source": "pack/stages/2/public/data/resistance_10_70dod.csv"
    },
    {
      "claim": "40 °C R10 50.5→30.9 下降、R70 47.8→68.3 上升",
      "reference": "50.5→30.9 / 47.8→68.3",
      "recomputed": "50.5→30.9 / 47.8→68.3",
      "status": "matched",
      "source": "pack/stages/2/public/data/resistance_10_70dod.csv"
    },
    {
      "claim": "eis_resistance_temperature.csv 28 行；10 °C Re 20.0→105.8(×5.3)、Rint ×4.1、Rct ×2.3、Rdiff ×2.8（至 80 圈）",
      "reference": "同上",
      "recomputed": "28 行；20.0→105.8(×5.3)、×4.1、×2.3、×2.8",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_temperature.csv"
    },
    {
      "claim": "20 °C Rdiff ×11.3、Rct ×4.8；30 °C Rct 70.5→75.0(×1.1)、Rdiff 97.9→93.0(×0.9)、Rint ×46.3（起点 0.324）；40 °C 至 60 圈 ×1.2/×10.2/×1.9/×2.1；50 °C Re ×0.9、Rdiff ×6.8",
      "reference": "同上",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_temperature.csv"
    },
    {
      "claim": "50 °C EIS 圈 [0,10,40,50,60,70,80,100]，60 圈 Rdiff70=798.0（约 50 圈 4.4 倍、70 圈 3.4 倍）",
      "reference": "798.0 / 4.4× / 3.4×",
      "recomputed": "圈一致；798.003；180.233→4.43×，235.303→3.39×",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_temperature.csv"
    },
    {
      "claim": "eis_resistance_current.csv 19 行；倍率 DOD70 倍数：0.1C/0.5C 1.1/0.8/1.3/1.6、0.1C/1C 1.2/5.1/2.6/2.8、0.2C/0.2C 5.0/25.7/2.0/3.5、0.3C/0.2C 10.2/39.1/3.2/4.5",
      "reference": "同上",
      "recomputed": "19 行；倍数全部一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_current.csv"
    },
    {
      "claim": "0008 `30oC` 块与 0009 `0.1C/0.2C` 块数值完全相同",
      "reference": "相同",
      "recomputed": "True（6 行 × 8 列逐字符相等）",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_current.csv"
    },
    {
      "claim": "dv_peaks.csv 203 行；各 (condition,cell) 点数/圈范围/峰位高度宽度首末值",
      "reference": "203 行；如 10 °C Cell1 9 点 0–160、2.3450→2.3891、0.274→0.404、0.1200→0.1609",
      "recomputed": "203 行；20 组 (condition,cell) 全部一致；40 °C 为唯一负峰位变化（−0.0220/−0.0104）；50 °C Cell2 height 0.681、width 0.1951",
      "status": "matched",
      "source": "pack/stages/3/public/data/dv_peaks.csv"
    },
    {
      "claim": "Cell 间 |Δpeak position| 均值/最大：10 °C 0.0016/0.0057…0.2C/0.2C 0.0093/0.0302、0.3C/0.2C 0.0242/0.0578",
      "reference": "9 组数值",
      "recomputed": "全部一致（公共圈重算）",
      "status": "matched",
      "source": "pack/stages/3/public/data/dv_peaks.csv"
    },
    {
      "claim": "序列不平衡：20 °C Cell2 200 vs 240、30 °C 380 vs 400、40 °C 100 vs 120、0.1C/0.5C 80 vs 160",
      "reference": "同上",
      "recomputed": "一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/dv_peaks.csv"
    },
    {
      "claim": "示例谱 51 点，exp Re 19.757–91.381 mΩ、fit Re 20.249–90.919 mΩ；exp −Im −0.45–17.99、fit 0.71–17.85；Re 偏差 0.003–0.636",
      "reference": "同上",
      "recomputed": "51 点；19.757–91.381；20.249–90.919；−0.45–17.99；0.71–17.85；0.003–0.636",
      "status": "matched",
      "source": "pack/stages/3/public/data/eis_example_spectrum.csv"
    },
    {
      "claim": "示例曲线 1,120 点，V 2.1284–2.4496，dQ/dV −0.0589–3.1772，归一化容量 0.000883–0.9996",
      "reference": "同上",
      "recomputed": "1120 点；2.1284–2.4496；−0.0589–3.1772；0.000883–0.9996",
      "status": "matched",
      "source": "pack/stages/3/public/data/dv_dq_example.csv"
    },
    {
      "claim": "0001 原始 trace 右两列是左两列前 29,656 行精确副本",
      "reference": "29,656 行",
      "recomputed": "无法复核（0001 未纳入公开数据）",
      "status": "unchecked",
      "source": "pack/provenance.md"
    },
    {
      "claim": "Zenodo 16527416、论文 DOI 10.1016/j.cej.2025.170341、CC-BY-4.0",
      "reference": "与 task/provenance 一致",
      "recomputed": "题包内三处文档一致（未联网核验）",
      "status": "matched",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "审计只读 pack/ 内公开 CSV 与文档，无法访问 source_data/ 或 Zenodo 原件，因此未核验 0001 副本声明、源文件 SHA256、以及 Zenodo 元数据/许可的在线状态；0008/0009 无电芯标签，未做去重后的独立电芯级统计；50 % 寿命仅在公开离散圈点上线性插值，未评估插值误差；CE 定义与 errorbar 定义未公开，无法判断其物理含义，只能核对参考对其“不可当 Faradini 效率/SD”的标注。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-ad44da80bb1ed9202055ae47868bc8b979b522087de1aeee3b61d5879d360239`
- 科研协作设计专家：`local-16ce35523b88753faf3859e1cf43c04974ba5d375bb6da7a5e64a8ffaefc5851`
- 证据审计专家：`local-529cb1bdf1c59956ed6713c9f40d4f5ca5f5ca7f18ad1f86d1d1791e62926661`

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
