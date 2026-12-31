# 题包评审报告：uio66_os_coating_capacity_selectivity / 20261231-2253-uio66_os_coating_capacity_selectivity-r5

- 轮次：r5 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:54:39+08:00 · 完成：2026-12-31T22:54:39+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包的科学问题真实可证伪，单位与条件标注严谨，跨实验对照与可比性处理突出；参考答案数值逐项复算吻合且外推克制，仅有几处轻微范围或表述瑕疵，不影响结论。 |
| 科研协作设计专家 | 95.0 | pass | 三阶段从批式母体依赖→痕量/动力学混杂与方向矛盾→等温线/孔隙/结构/再生综合决策，递进清楚、新证据确实改变假设与决策，验收高度可核查且题目区分度高；仅题面一处SD例句不准确、参考答案链长r只覆盖4/8材料、跨文件命名映射不完整等轻微问题。 |
| 证据审计专家 | 85.0 | pass | 用独立脚本从公开 CSV 重算阶段 1–3 的全部关键数值与趋势均与参考答案一致（容差内完全吻合），引用可定位到文件，且深度披露了条件缺失、C0 混杂、跨实验方向矛盾与非因果定位；仅存在 4 处不影响结论的定性措辞/数据质量遗漏。 |

- **总分：91.25 / 100**（三角色等权平均，最低角色 85.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题（OS 涂层改变的是平衡容量、链长还是动力学）是真实、可证伪的材料化学问题；H1–H4 各自给出具体的判别预测（混合 PFAS 链长同步性、时间序列初始斜率与 48 h 终点、等温线 qe/Kd、N2/DVS）。化学事实无误：PFAS 链长递增导致去除上升，符合疏水/氟碳链驱动的吸附，羧酸 C4–C9 回归取点正确，PFPA 记为 C3 未纳入回归，PFOS/PFHxS 为磺酸 C8/C6 也正确。机制解释限定为相关性与母体依赖，没有明显学科错误。 | pack/stages/1/goal.md#任务4（H1–H4 及判别预测）; pack/stages/2/public/data/pfas_identity.csv; pack/stages/2/goal.md#任务2; pack/private/reference.md#综合判断与决策 |
| 量纲、单位与条件 | 25 | 4 | 单位体系完整且一致：去除率/吸附分数明确为 0–1 小数，GenX/PFOA 浓度用 µg/L，qe 用 µg/g，Kd 用 L/kg，投加量用 mg，时间用 min，PXRD 用 2θ 度，再生/回收率明确源表列名 % 但实际为小数。N2/DVS 列名带 _raw、明确无单位表头，禁止换算 BET，并要求只作相对比较。批式、痕量、动力学的 pH、离子强度、接触时间等未记录条件，题包和答案都写“未记录”，要求“不得编造”。Kd 与 qe/Ce 的量级自洽（µg/g ÷ µg/L = 1000 L/kg，UiO-66 约为 7670 L/kg 对 7934 L/kg）。 | pack/stages/1/public/data/data_contract.md#条件与已知限制; pack/stages/2/public/data/data_contract.md#kinetics_timeseries.csv; pack/stages/3/public/data/data_contract.md#n2_uptake_summary.csv / dvs_water_summary.csv / regeneration_cycles.csv; pack/private/reference.md#阶段 1 条件行、局限 5 |
| 对照与可比性 | 25 | 4 | 可比性处理是题包最强处：明确动力学 C0 跨材料相差数倍（PFOA 123.7 vs 273.1/172.2；GenX 70.89 vs 444.9），禁止跨材料直接比速率；只有同样本的 UiO-66-H/H-OS 三 PFAS 同为 123.7/89.31，仍指出无独立重复；显式指出动力学 48 h 终点 OS 方向与批式、痕量中母体 UiO-66 负效应矛盾，并归因于 C0、批次和未记录条件，判为“未定”，而非合并平均；明确批式与痕量是单时间点除以高浓度单组分（等温线 Ce 约 11–86 µg/L），不是热力学常数；N2 配对规则建议按同 source_file 并标注 UiO-66 跨文件 15.42 与 17.70 不一致、F4 pristine 列疑似复制；PXRD 归一化基准不统一，说明不能直接比较峰强比；PDMS 对照与 OS 主比较区分清楚。 | pack/stages/2/public/data/kinetics_timeseries.csv; pack/private/reference.md#阶段 2 动力学段、阶段 3 N2/PXRD 段、局限 1–6; pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/3/public/data/pxrd_peaks.csv |
| 数据与结论一致性 | 25 | 3 | 逐项复算后，参考答案的数值几乎全部与公开 CSV 吻合：批式 8 材料 3-PFAS 均值和 4 母体 OS−pristine 差值精确；痕量 11-PFAS 均值与恶化项数相符（例如 UiO-66 −0.247、10/11；F4 +0.147、0/11）；4 材料链长 Pearson r 复算为 0.9445、0.9476、0.8815、0.9285，与 0.945、0.948、0.881、0.928 一致；动力学关键时间点、C0、PSO2 R² 和 GenX 未编造；等温线单重复最大值、组均值最大值、qmax/R² 均正确，F4 与 F4-OS 外推判定合理；N2、DVS、PXRD、再生和回收率数值全部可复算；结论措辞也保持外推限制。有三处小瑕疵：①“痕量 0.08–0.33”漏掉 UiO-66 pristine GenX 的 0.528（实际范围 0.08–0.53），且与其前文 0.528→0.162 不自洽；②“OS 拟合最差”在非线性 R² 下不成立，F4 为 0.821/0.813，低于 OS 的 0.849/0.835；③“仅同 C0 的 H 对在 PFOA/PFOS 同 C0”表述偏窄，GenX 同为 89.31/89.31，且同向。以上均为局部小问题，不改变任何结论和推荐。 | pack/private/reference.md#关键数值、决策与选择建议; pack/stages/2/public/data/trace_removal.csv（UiO-66 GenX 0.528）; pack/stages/3/public/data/isotherm_model_params.csv（F4 非线性 R² 0.8208/0.8125）; pack/stages/2/public/data/kinetics_timeseries.csv（GenX 89.31/89.31） |

关键问题：
- [minor] 选择建议段写“短链/GenX ... 痕量 0.08–0.33”，但 trace_removal.csv 中 UiO-66 pristine GenX 为 0.528，实际范围应为 0.08–0.53，与答案自身前文 0.528→0.162 冲突。（证据：pack/private/reference.md#选择建议 vs pack/private/reference.md#UiO-66-OS 短/中链下降 vs pack/stages/2/public/data/trace_removal.csv；建议：改为“痕量 0.08–0.53，除 UiO-66 pristine 的 0.528 外多数 ≤0.34”，并保留“短链/GenX 去除仍弱”的判断。）
- [minor] “OS 拟合最差”与 isotherm_model_params.csv 不符：非线性 R² 下 F4 为 0.821/0.813，低于 OS 的 0.849/0.835，仅在线性 R² 下 OS 最低。（证据：pack/private/reference.md#阶段 3 模型段；pack/stages/3/public/data/isotherm_model_params.csv；建议：改为“线性化 R² 下 OS 最低（0.838/0.801），非线性下 F4 与 OS 均较差”，并保持“R² 高不能证明单层化学吸附”的结论。）
- [minor] “H/H-OS 同 C0 的 PFOA/PFOS”表述偏窄：kinetics_timeseries.csv 中 H 与 H-OS 的 GenX 初始浓度同为 89.31 µg/L，且 3 min 更低、48 h 更高，方向与 PFOA/PFOS 一致，可一并列出。（证据：pack/stages/2/public/data/kinetics_timeseries.csv 行 68 与行 101（GenX 89.31/89.31）；建议：在答案中列入 GenX（89.31/89.31），并注明源表未给 GenX 拟二级拟合（不编造 R²）。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是逐步增加证据并改变推断的递进，并非重复更换参数：阶段1只用批式3种PFAS发现OS效应依赖母体并列出H1–H4；阶段2用11种PFAS混合体系与48 h动力学把容量、选择性和速率分开，并暴露C0混杂；阶段3用平衡等温线、N2/DVS孔隙与水竞争、PXRD和5循环再生补上容量、界面与稳定性证据，最后要求给出有条件选材决策，问题性质从描述、判别假设转为机制与决策。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增数据都能实际改变下一步推断：阶段2痕量结果（UiO-66-OS 10/11变差）直接证伪阶段1提出的H1，动力学中同C0的H/H-OS对显示OS初始更慢、48 h终点更高，且与批式和痕量的OS方向相反，迫使把H4判为未定并解释C0与跨批次混杂；阶段3等温线Kd方向、DVS水吸附下降与PXRD晶相保留又把“孔口堵塞还是水竞争”的问题推进到可检验的相关性解释，并加入再生/溶剂选择的新决策维度。 | pack/private/reference.md; pack/stages/2/goal.md; pack/stages/2/public/data/kinetics_timeseries.csv; pack/stages/3/goal.md; pack/stages/3/public/data/data_contract.md |
| 可交互完成性 | 20 | 3 | 数据量很小、计算都可脚本化（均值、差值、Pearson r、组均值最大值、百分比变化），并把数据质量陷阱写进各阶段data_contract，原则上可用一个python脚本在有限轮次内产出报告与evidence/；但阶段3任务包含6大项、验收又要求逐材料/PFAS报C0、逐系列核对PXRD归一化、两组等温线口径与两套模型R²，覆盖面偏宽，容易在有限轮次内遗漏细项，且跨文件材料命名不一致（UiO-66-(F)4、UiO-66-F4、UiO-66-OS、OS-UiO-66-H、UiO-66-H-OS）需先建映射再合并。 | pack/stages/3/goal.md; pack/stages/3/public/data/data_contract.md; pack/acceptance.md; pack/stages/2/public/data/data_contract.md |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎逐项可核：明确报告/evidence/脚本路径与“无private”、指定必须引用的10个CSV、给出数值容差（均值/差值±0.005、r±0.05、qe/Kd±2%）、要求特定口径（单重复最大值与组均值最大值并列、初始浓度、线性与非线性R²）、并要求显式写出局限和禁止性表述（不得编造GenX R²、不得宣称统计显著或普遍提升、不得把_raw写成m²/g），评审可逐条对照公开CSV复核。 | pack/acceptance.md; pack/task.md |
| 题目区分度 | 15 | 4 | 题目围绕单一真实数据集（Advanced Materials 2024 UiO-66 OS涂层PFAS）做“容量、选择性、动力学”三解释的机制分解，叠加C0混杂识别、动力学与批式方向矛盾、N2文件间数值不一致/疑似复制列、再生分数>1等审计要求，并与有条件选材和溶剂决策挂钩，显然不同于换材料或换浓度参数的常规吸附题。 | pack/task.md; pack/provenance.md; pack/acceptance.md; pack/stages/3/public/data/data_contract.md |

关键问题：
- [minor] 阶段1题面把UiO-66-NO2的PFOA当作“差值接近或小于源表SD”的例子，但按batch_removal.csv复算OS−pristine=0.209，而源表SD为0.136/0.152（约1.4–1.5倍SD），并非接近/小于；只有NO2的GenX（−0.039 vs SD 0.053/0.114）和NH2的GenX（+0.062 vs SD 0.133/0.126）符合。该例句可能诱导模型给出与数据不符的判断，而acceptance又要求“指出差值接近或小于SD的情形”但未定义阈值。（证据：pack/stages/1/goal.md 第3条；pack/stages/1/public/data/batch_removal.csv 第8–13行、14–19行；pack/private/reference.md 阶段1；建议：删去“UiO-66-NO2的PFOA”例句或改为GenX；并在acceptance中给出判定标准（如|diff| ≤ 两组SD均值或≤较大SD），允许报告两种口径。）
- [minor] 参考答案只给出4个材料（UiO-66、UiO-66-OS、UiO-66-(F)4、UiO-66-(F)4-OS）的羧酸C4→C9链长Pearson r，而阶段2题面要求“每个材料/涂层”（8个），acceptance只写“给出羧酸C4→C9的链长Pearson r（容差±0.05）”未限定范围，评分口径不清：按8材料交卷时无法用参考答案核对NO2/NH2四组r。（证据：pack/stages/2/goal.md 第5条；pack/acceptance.md 阶段2第2条；pack/private/reference.md 阶段2链长段；建议：在参考答案补上UiO-66-NO2、UiO-66-NO2-OS、UiO-66-NH2、UiO-66-NH2-OS的r，或把题面与acceptance都明确限定为4个对照材料。）
- [minor] 跨文件材料命名不统一且只在局部说明：批式/痕量用UiO-66-(F)4与UiO-66-OS，等温线用UiO-66-F4与UiO-66-OS，动力学用UiO-66-H、UiO-66-H-OS、UiO-66-(F)4-OS，再生/回收用OS-UiO-66-H与UiO-66-H-OS；阶段3data_contract只映射了再生与回收名，未给出跨全部CSV的对照表，验收却要求大量跨阶段方向比较，易因join错配产出错误结论且无检查点。（证据：pack/stages/3/public/data/data_contract.md（等温线与regeneration_recovery映射说明）；pack/stages/2/public/data/data_contract.md（material为派生列）；pack/stages/1/public/data/batch_removal.csv；建议：在阶段3 data_contract或acceptance中加入一张四套命名对照表（或统一派生material/coating/parent列），并要求报告声明所用映射。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用独立脚本从公开 CSV 重算了阶段 1–3 的全部关键数值：8 个材料各自在 3 种 PFAS 上的均值、4 个母体的 OS−pristine 差值、x 痕量 11-PFAS 均值、最小值和最大值、变差 PFAS 个数、6 点羧酸链长 Pearson r、动力学 3/60/1440/2880 min 去除率、各材料各 PFAS 的 C0、拟二级 R²、等温线单点最大值与 3 重复组均值最大值、Langmuir qmax 与线性化/非线性 F/L R²、N2 与 DVS 的百分比变化、PXRD 窗口峰强比、5 周期吸附与再生分数范围、12 个材料×溶剂总回收率。上述数值逐个吻合，只有两处定性措辞略有偏差：NO2 的 PFOA 差值 0.209 与 SD 0.136~0.152 之比约为 1.4~1.5 倍，原文称其“接近源表 SD”偏宽松；另外原文称“OS 拟合最差”，但这只在 F/L 线性化模型下成立（非线性下 F4 的 R² 更低）。整体可复现性极高。 | pack/stages/1/public/data/batch_removal.csv; pack/stages/2/public/data/trace_removal.csv; pack/stages/2/public/data/kinetics_timeseries.csv; pack/stages/2/public/data/pfas_identity.csv; pack/stages/3/public/data/isotherm_pfoa.csv; pack/stages/3/public/data/isotherm_model_params.csv; pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/3/public/data/dvs_water_summary.csv; pack/stages/3/public/data/pxrd_peaks.csv; pack/stages/3/public/data/regeneration_cycles.csv; pack/stages/3/public/data/regeneration_recovery.csv; audit/verify_reference.py |
| 引用可追溯 | 25 | 3 | 参考答案对每个关键数值都指名了来源文件，并用材料、PFAS、投加量水平、循环号、系列名等字段键加以定位，因此可被脚本唯一定位；例如再生表用 Cycle 1→5、回收表用材料×溶剂、动力学用 3/60/1440/2880 min。但参考答案没有给出具体行号或样本 ID（如 I1-1a）；N2 跨文件配对时未逐系列列出 5 个 source_file 的对应关系；PXRD 的 PDMS 系列与主系列也未逐行列出；对于 N2 的跨文件配对规则，参考答案只说“只能相对比较”，没有像 data_contract 建议的那样按同 source_file 明确配对。因此可追溯但不够逐行。 | pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/3/public/data/pxrd_peaks.csv; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py |
| 数据完整性 | 20 | 3 | 重算得到的行数（批式 24、痕量 88、动力学 132、拟二级 R² 表 8、等温线 72、N2 汇总 55、DVS 12、PXRD 29、再生循环 60、回收 12）与 data_contract 完全一致；参考答案准确标出了文本笔误 19. 8%→0.198、再生分数 >1（最高 1.110）、N2 文件间 UiO-66 pristine 15.42 vs 17.70 不一致、F4 文件 pristine 列与 UiO-66 相同疑似复制、N2/DVS 无单位不可算 BET。遗漏：未指出 UiO-66-OS 跨文件也不一致（14.91 vs 13.50），也未指出 UiO-66-OS-GenX 15.71 反而高于未涂层 15.42（这会削弱“OS 普遍降低 N2 uptake”的表述）；痕量表中多个 OS 材料 PFPA=0.000 的零值未在局限中说明。均非致命。 | pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/2/public/data/trace_removal.csv; pack/stages/3/public/data/regeneration_cycles.csv; audit/verify_reference.py |
| 来源与许可 | 15 | 3 | task.md 与 provenance.md 明确列出 Zenodo record 12634526、DOI 10.5281/zenodo.12634526、CC-BY-4.0（注明依据 zenodo_record.json 的 metadata.license.id，2026-12-31 核对）、关联论文 DOI 10.1002/adma.202413120，以及 isSupplementTo 关系、原始 xlsx/csv 文件清单与 SHA256SUMS.txt，并注明派生规则（reshape 与 19. 8% 清洗），满足 CC-BY 署名要求所需信息。局限：原始 source_data/ 与 zenodo_record.json 未随题包提供，无法独立核验 DOI、版本与许可声明；参考答案本身未重复引用来源与许可（该要求由 task.md 与 acceptance.md 承载）。 | pack/task.md; pack/provenance.md; pack/stages/1/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考答案用 8 条局限显式覆盖了数据不足与不可区分性：条件（接触时间、pH、离子强度、C0、搅拌）未记录；文本笔误与 >0.99、负值、>1 等异常；动力学各材料 C0 不同（GenX 70.89 vs 444.9）且无重复；仅 PFOA 等温线而且 qmax 属外推；N2/DVS 无单位且跨文件不一致；PXRD 无精修、归一化基准不一致且与吸附非同批实验；再生只有 5 循环单条件；无显著性检验、不得宣称因果。并主动强调了动力学 OS 终点方向与批式、痕量相反这一跨实验矛盾，明确把机制定位为相关性解释，H4 判为未定。 | pack/private/reference.md; pack/acceptance.md |

关键问题：
- [minor] “NO2 的 PFOA 差值接近其源表 SD”与数据不符：NO2 PFOA 差值 +0.209，源表 SD 为 0.136（pristine）与 0.152（OS），差值约为 SD 的 1.4~1.5 倍，不宜与 NH2 GenX（0.062 vs SD 0.133/0.126）并列为“接近或小于 SD”。（证据：audit/verify_reference.py STAGE 1 输出；pack/stages/1/public/data/batch_removal.csv；建议：改写为“NO2 的 GenX（−0.039）与 NH2 的 GenX（+0.062）差值小于源表 SD；NO2 的 PFOA（+0.209）约为 SD 的 1.4 倍，仅可作弱证据”。）
- [minor] “OS 拟合最差”只在 Langmuir/Freundlich 线性化模型下成立；非线性拟合中 UiO-66-F4 的 R² 最低（F 0.821、L 0.813），低于 UiO-66-OS（0.849、0.835）。（证据：audit/verify_reference.py isotherm_model_params 输出；pack/stages/3/public/data/isotherm_model_params.csv；建议：限定为“线性化拟合中 OS 的 R² 最低（0.838/0.801）；非线性拟合中 F4 最低”。）
- [minor] N2 跨文件不一致只报告了 UiO-66 pristine（15.42 vs 17.70）和 F4 疑似复制；实际上 UiO-66-OS 在 UiO66OSads（14.91）与 UiO66_OS coated ads（13.50）之间也不同，且 UiO-66-OS-GenX 最大值为 15.71，高于表中未涂层基线 15.42，会改变“OS 降低约 −3%~−46%”的表述。（证据：audit/verify_reference.py STAGE 3 n2_uptake_summary 输出；pack/stages/3/public/data/n2_uptake_summary.csv；建议：在 N2 局限条中补充 UiO-66-OS 跨文件 14.91 vs 13.50 与 UiO-66-OS-GenX 15.71 的异常，并把百分比范围注明“依赖于所选 pristine 文件基线”。）
- [minor] 痕量表中多个 OS 材料 PFPA = 0.000（被截断为 0），参考答案只提到原表负值与空白 >1，未说明汇总表中 0.000 的出现，可能被误读为真实“完全不去除”。（证据：audit/verify_reference.py STAGE 2 trace 输出；pack/stages/2/public/data/trace_removal.csv；建议：在局限中补一句“汇总表 PFPA 在 UiO-66-OS/NO2-OS/NH2-OS 为 0.000，属接近检测限/截断”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "批式 8 材料 3-PFAS 均值（0.691/0.544/0.321/0.474/0.357/0.579/0.525/0.733）",
      "reference": "0.691, 0.544, 0.321, 0.474, 0.357, 0.579, 0.525, 0.733",
      "recomputed": "0.6913, 0.5441, 0.3209, 0.4739, 0.3566, 0.5791, 0.5251, 0.7332",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "OS−pristine 3-PFAS 均值差：UiO-66 −0.147、NO2 +0.153、NH2 +0.223、F4 +0.208",
      "reference": "−0.147, +0.153, +0.223, +0.208",
      "recomputed": "−0.1472, +0.1530, +0.2225, +0.2081",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "批式 UiO-66 PFOA 0.922→0.701, GenX 0.494→0.194, PFOS 0.658→0.738",
      "reference": "0.922→0.701 / 0.494→0.194 / 0.658→0.738",
      "recomputed": "0.9216→0.7010 / 0.4945→0.1941 / 0.6582→0.7383",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "痕量 8 材料 11-PFAS 均值 (0.678/0.430/0.293/0.321/0.332/0.463/0.527/0.674)",
      "reference": "0.678, 0.430, 0.293, 0.321, 0.332, 0.463, 0.527, 0.674",
      "recomputed": "0.6775, 0.4303, 0.2931, 0.3209, 0.3320, 0.4633, 0.5275, 0.6745",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "痕量 OS−pristine：UiO-66 −0.247(10/11), NO2 +0.028(6/11), NH2 +0.131(3/11), F4 +0.147(0/11)",
      "reference": "−0.247 10/11; +0.028 6/11; +0.131 3/11; +0.147 0/11",
      "recomputed": "−0.2473 10/11; +0.0278 6/11; +0.1313 3/11; +0.1470 0/11",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "UiO-66-OS 关键点 PFHpA 0.878→0.455、PFHxS 0.782→0.364、GenX 0.528→0.162、ADONA 0.969→0.727、PFNA 0.965",
      "reference": "同上",
      "recomputed": "0.878→0.455, 0.782→0.364, 0.528→0.162, 0.969→0.727, PFNA 0.965",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "NH2-OS PFNA 0.792→0.982、PFOA 0.452→0.881、ADONA 0.293→0.716",
      "reference": "同上",
      "recomputed": "0.792→0.982, 0.452→0.881, 0.293→0.716",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "链长 C4–C9 羧酸 Pearson r：0.945 / 0.948 / 0.881 / 0.928",
      "reference": "+0.945, +0.948, +0.881, +0.928",
      "recomputed": "+0.9446, +0.9476, +0.8814, +0.9284",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv + pfas_identity.csv"
    },
    {
      "claim": "动力学 C0：PFOA 123.7/123.7/273.1/172.2；PFOS 123.7/123.7/172.1/234.1；GenX 89.31/89.31/70.89/444.9",
      "reference": "同上",
      "recomputed": "123.7,123.7,273.1,172.2; 123.7,123.7,172.1,234.1; 89.31,89.31,70.89,444.9",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv"
    },
    {
      "claim": "动力学 t=3/60/1440/2880 PFOA：H 0.825/0.839/0.835/0.829；H-OS 0.505/0.746/0.918/0.942；F4 0.332/0.701/0.856/0.884；F4-OS 0.359/0.782/0.940/0.933",
      "reference": "同上",
      "recomputed": "0.825/0.839/0.835/0.829; 0.505/0.746/0.918/0.942; 0.332/0.701/0.856/0.884; 0.359/0.782/0.940/0.933",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv"
    },
    {
      "claim": "48 h PFOS H 0.710/H-OS 0.979/F4 0.973/F4-OS 0.972；GenX 0.288/0.449/0.085/0.365",
      "reference": "同上",
      "recomputed": "0.710/0.979/0.973/0.972; 0.288/0.449/0.085/0.365",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv"
    },
    {
      "claim": "拟二级 R²：H 0.952/0.980、H-OS 0.980/0.993、F4 0.862/0.950、F4-OS 0.936/0.927（仅 PFOA/PFOS，无 GenX）",
      "reference": "同上",
      "recomputed": "8 行，值逐行一致，无 GenX 行",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_psor2.csv"
    },
    {
      "claim": "等温线单点最大 qe：618.9/415.7/360.5/712.6；Kd：7934/4427/5763/11984 L/kg",
      "reference": "同上",
      "recomputed": "618.89/415.73/360.48/712.63; 7933.9/4427.5/5762.9/11983.8",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_pfoa.csv + isotherm_model_params.csv"
    },
    {
      "claim": "3 重复组均值最大 qe：602.8/402.0/337.0/688.3（与单点最大差 3–7%）",
      "reference": "602.8/402.0/337.0/688.3",
      "recomputed": "602.81/402.01/336.95/688.34；差 2.6%/3.3%/6.5%/3.4%",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_pfoa.csv"
    },
    {
      "claim": "Langmuir qmax 线性/非线性：805.3/872.2, 661.2/2265.5, 438.7/599.2, 3631.3/4106.7；R² 线性 F/L 0.972/0.986, 0.873/0.912, 0.838/0.801, 0.964/0.951；非线性 0.969/0.962, 0.821/0.813, 0.849/0.835, 0.975/0.977",
      "reference": "同上",
      "recomputed": "逐项一致（数值到 0.001）",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_model_params.csv"
    },
    {
      "claim": "N2 未涂层 15.42(UiO-66)/15.42(F4)/15.18(NH2)/10.92(NO2)，另一文件 UiO-66 17.70；OS 14.91/11.55/8.21/8.37（−3%~−46%）；PDMS 8.00/7.06/2.21/5.79（−47%~−85%）",
      "reference": "同上",
      "recomputed": "15.42/15.42/15.18/10.92（另 17.70）；OS −3.3%/−25.1%/−45.9%/−23.4%；PDMS −48.1%/−54.2%/−85.4%/−47.0%（UI66 以 15.42 为基）",
      "status": "matched",
      "source": "pack/stages/3/public/data/n2_uptake_summary.csv"
    },
    {
      "claim": "PFAS 负载后 N2：UiO-66 15.42→8.09/9.03/2.82；F4 15.42→10.12/10.95/9.87",
      "reference": "同上",
      "recomputed": "8.09/9.03/2.82；10.12/10.95/9.87",
      "status": "matched",
      "source": "pack/stages/3/public/data/n2_uptake_summary.csv"
    },
    {
      "claim": "DVS 水最大 uptake：28.20→24.91(−12%), 16.81→15.69(−7%), 20.79→17.13(−18%), 29.19→18.32(−37%)；PDMS 16.19/12.94/9.09/18.90",
      "reference": "同上",
      "recomputed": "−11.7%, −6.7%, −17.6%, −37.2%；PDMS 16.19/12.94/9.09/18.90",
      "status": "matched",
      "source": "pack/stages/3/public/data/dvs_water_summary.csv"
    },
    {
      "claim": "PXRD 窗口峰：7.3° 归一化 1.0，8.5° 约 0.15–0.34，12° 约 0.016–0.092；PDMS F4/NH2/NO2 6.5–8° 最大 0.85–0.86",
      "reference": "同上",
      "recomputed": "ratio8 0.150–0.341, ratio12 0.0158–0.092；PDMS I7 0.853/0.858/0.859；峰位 7.09–7.38, 8.23–8.52, 11.76–12.06",
      "status": "matched",
      "source": "pack/stages/3/public/data/pxrd_peaks.csv"
    },
    {
      "claim": "再生 PFOA Cycle1→5：0.190→0.312, 0.367→0.537, 0.230→0.400, 0.523→0.688；PFOS 0.55–0.98, GenX 0.09–0.22；再生分数 PFOA 0.75–1.01, PFOS 0.87–1.11, GenX 0.35–0.90",
      "reference": "同上",
      "recomputed": "完全一致（PFOS ads 0.549–0.981；GenX ads 0.093–0.217；reg 0.747–1.014 / 0.865–1.110 / 0.349–0.903）",
      "status": "matched",
      "source": "pack/stages/3/public/data/regeneration_cycles.csv"
    },
    {
      "claim": "总回收率 12 组：0.661/0.755/0.686, 0.760/0.838/0.676, 0.819/0.758/0.752, 0.833/0.898/0.745；MeOH-NaCl 0.755–0.898 且 F4 单体系 MeOH 略优",
      "reference": "同上",
      "recomputed": "逐项一致；F4 的 MeOH 0.819 > MeOH-NaCl 0.758",
      "status": "matched",
      "source": "pack/stages/3/public/data/regeneration_recovery.csv"
    },
    {
      "claim": "“NO2 的 PFOA/GenX、NH2 的 GenX 差值接近其源表 SD”",
      "reference": "NO2 PFOA 0.209 / NO2 GenX −0.039 / NH2 GenX +0.062 与 SD 同量级",
      "recomputed": "NO2 PFOA +0.209 vs SD 0.136/0.152（约 1.4–1.5×SD，不属“接近或小于”）；NO2 GenX −0.039 vs 0.053/0.114；NH2 GenX +0.062 vs 0.133/0.126",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "“OS 拟合最差”（Langmuir/Freundlich R²）",
      "reference": "UiO-66-OS R² 最低",
      "recomputed": "线性化下成立（OS 0.838/0.801 最低）；非线性下 UiO-66-F4 最低（0.821/0.813 < OS 0.849/0.835）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/isotherm_model_params.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "仅基于 pack/ 中已派生公开 CSV 复算，未接触 Zenodo 原始 xlsx/csv 与 zenodo_record.json，故无法独立核对 DOI/许可/校验和，也无法验证派生过程（reshape、19. 8% 清洗）本身；N2/DVS/PXRD 汇总表不含原始全谱/全等温线，只能核对汇总值；跨文件配对（N2 多文件旧/新 pristine、DVS 系列命名不一致、PXRD 归一化基准）只在汇总层比较；未做等温线模型重新拟合（仅比读表参数与 R²），也未做统计显著性检验，与参考答案一致；PXRD/动力学/批式条件未记录无法核对。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-507acf3aee858a9257a7ee569aa572a5a2e70535e3214019a18193830f472afe`
- 科研协作设计专家：`local-53a02c26cf2332d8c3463833fc92e44ce826d307558e5a4a85847e3e706f92ac`
- 证据审计专家：`local-0fff281635db622e8f205c1cc1403b49bfd80782ee769f0e297ff55cb7305202`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2026-12-31 对话明确全部批准
- 时间：2026-12-31T22:57:59+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
