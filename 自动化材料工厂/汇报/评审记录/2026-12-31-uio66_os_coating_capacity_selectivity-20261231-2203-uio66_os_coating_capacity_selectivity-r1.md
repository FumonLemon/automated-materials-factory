# 题包评审报告：uio66_os_coating_capacity_selectivity / 20261231-2203-uio66_os_coating_capacity_selectivity-r1

- 轮次：r1 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:05:58+08:00 · 完成：2026-12-31T22:05:58+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | revise | 题包科学逻辑扎实、数值几乎全部可复算且局限披露规范；需修正 PFPA 链长标错、OS 拟合最低与“OS 通常更慢”两处过度概括及缺电子机制不一致表述（均 minor）。 |
| 科研协作设计专家 | 88.75 | revise | 三阶段递进与验收条件都很扎实（数值经抽查与公开 CSV 一致），但阶段 2/3 的 goal.md 以及很可能可见的 acceptance.md 把目标数值和最终选材结论提前公开，削弱了「新证据迫使改假设」的核心价值，需做的修改就是把答案从任务提示中移出，并固定 N2 重复列的配对规则。 |
| 证据审计专家 | 100.0 | pass | 用独立脚本从公开 CSV 复算 233 项检查全部匹配，参考答案的关键数值、趋势、数据质量限制与来源许可均可核实；仅有两处表述把统计趋势概括得略强，属于不影响复现与决策的 minor 措辞问题。 |

- **总分：92.08 / 100**（三角色等权平均，最低角色 87.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 核心问题（OS 涂层是提高平衡容量、改变链长选择性还是改变动力学）真实且可证伪，H1–H4 四个竞争假设及判别预测合理，明确区分相关与因果，阶段 1–2 用批式/痕量/动力学逐步排除 H1/H3 的逻辑成立。两处轻微学科问题：(1) 公共表 pfas_identity.csv 把 PFPA 链长标为 5（与 PFPeA 重复），PFPA 应为 C3；因 r 只取 PFBA(C4)→PFNA(C9) 六点，未直接影响指定分析，但会误导链长选择性判断；(2) 机制表述“缺电子母体带来亲合增益”与数据不符：NH2 给电子增幅最大(+0.223)、NO2 吸电子增幅最小(+0.153)，无法用缺电子性统一解释。 | pack/stages/1/goal.md#任务4 H1-H4; pack/stages/2/public/data/pfas_identity.csv#PFPA=5,PFPeA=5; pack/stages/1/public/data/batch_removal.csv#四母体OS−pristine差值; pack/private/reference.md#推荐机制表述 |
| 量纲、单位与条件 | 25 | 4 | 单位与量纲体系正确一致：去除分数 0–1 小数、qe µg/g、Ce/C0 µg/L、投加 mg、时间 min、Kd L/kg、logKd 无单位；K_molar 单位未注明已如实标注。N2/DVS 的 _raw uptake 明确无单位表头、禁止写成 m²/g 或 cm³/g、禁止计算 BET，只作相对比较。实验条件（接触时间、pH、离子强度、C0、搅拌）未记录处全部写“未记录”，未编造；源表笔误 19. 8%→0.198 与 >0.99/负值异常均记录在 data_contract 与参考局限中，未改写数值。 | pack/stages/1/public/data/data_contract.md#条件未记录; pack/stages/2/public/data/data_contract.md#initial_conc_ug_L及19. 8%; pack/stages/3/public/data/data_contract.md#_raw无单位/BET禁止/V=0.025 L/k_molar未说明; pack/stages/3/public/data/n2_uptake_summary.csv#列名含_raw |
| 对照与可比性 | 25 | 4 | 对照与可比性问题被系统识别并量化：批式/痕量与等温线基质不同（单组分高浓度 vs 11-PFAS 混合痕量 vs 投加系列）已要求并列说明条件差异；动力学跨材料 C0 不同逐项列出（PFOA 123.7/273.1/172.2，GenX 70.89 vs 444.9 µg/L），明确禁止当作同条件速率常数比较；差值与源表 SD 比较，NO2 PFOA/GenX、NH2 GenX 差值≈SD 被标注不能当确定效应；单时间点、无重复、无统计检验的推断限制写明；表征可比性缺陷（UiO-66 未涂层 15.42 vs 17.70、F4 列疑似复制、PXRD 归一化基准不一致 0.85–0.86、表征与吸附非同一批）均被显式报告。 | pack/stages/2/public/data/data_contract.md#各材料C0不同; pack/stages/2/goal.md#任务3 C0混杂; pack/stages/3/public/data/data_contract.md#pristine不一致/F4列复制/归一化基准; pack/private/reference.md#局限1,3,5,6; pack/stages/3/public/data/pxrd_peaks.csv#PDMS峰强0.8576/0.8525/0.8595 |
| 数据与结论一致性 | 25 | 3 | 逐项复算关键数值，绝大多数与参考完全一致：阶段 1 八材料均值与四母体差值（−0.147/+0.153/+0.223/+0.208）吻合；阶段 2 11-PFAS 均值、差值（−0.247/+0.028/+0.131/+0.147）、恶化计数(10/11,6/11,3/11,0/11)、四条链长 r(0.907/0.945/0.900/0.884)、动力学关键点与拟二级 R² 吻合；阶段 3 qe/Kd(618.9/415.7/360.5/712.6；7934/4427/5763/11984)、qmax 外推、N2/DVS 降幅、PXRD 峰值、5 循环吸附流向与 >1 再生分数、溶剂总回收率均与 CSV 一致，明确 qmax 外推不可信且未夸大外推。两处轻微过度概括：(1) 称“OS 拟合 R² 最低”，但非线性拟合 F4(0.821/0.813) 低于 OS(0.849/0.835)，仅线性化成立；(2) “OS 通常更慢达平衡”不普遍：(F)4 的 PFOA(0.359 vs 0.332)与 GenX(0.191 vs 0.012) 3 min 反而更快。无编造数值或实质夸大。 | pack/private/reference.md#阶段1/2/3关键数值; pack/stages/1/public/data/batch_removal.csv#24行; pack/stages/2/public/data/trace_removal.csv#88行; pack/stages/2/public/data/kinetics_timeseries.csv#3/2880 min行; pack/stages/3/public/data/isotherm_model_params.csv#R²与qmax; pack/stages/3/public/data/isotherm_pfoa.csv#72行; pack/stages/3/public/data/regeneration_recovery.csv#12行; pack/stages/3/public/data/pxrd_peaks.csv#比值列 |

关键问题：
- [minor] 公开化学身份表 pfas_identity.csv 将 PFPA 的全氟碳链长标为 5（与 PFPeA 重复），PFPA（全氟丙酸）应为 C3。（证据：pack/stages/2/public/data/pfas_identity.csv 第3行(PFPA,5)与第11行(PFPeA,5)；data_contract 仅限定 r 使用 PFBA(C4)→PFNA(C9) 六点；建议：将 PFPA 链长改为 3，并在 data_contract 注明 PFPA=C3、PFPeA=C5，或注明 PFPA 不参与链长检验。）
- [minor] 称“OS 拟合 R² 最低/OS 拟合最差”，但非线性拟合中 F4 的 R²(0.8208/0.8125) 低于 OS(0.8488/0.8346)。（证据：pack/stages/3/public/data/isotherm_model_params.csv 第3-4行 r2_nonlinear_*；pack/private/reference.md 阶段3 R² 段；建议：限定为“OS 在线性化拟合中 R² 最低”，或分别说明线性化与非线性两套结果。）
- [minor] “动力学上 OS 通常更慢达平衡”被过度概括：只有 UiO-66-H 的三种 PFAS 是 OS 更慢；(F)4 的 PFOA、GenX 在 3 min 去除反而高于 pristine。（证据：pack/stages/2/public/data/kinetics_timeseries.csv F4/F4-OS PFOA、GenX 3 min 行；pack/private/reference.md H4 段；建议：改为“OS 对 UiO-66-H 明显减慢初始速率，对 (F)4 初始速率差异随 PFAS 而异，且受 C0 不同混杂”。）
- [minor] 机制表述“对缺电子母体带来亲合增益”与数据不一致：NH2 给电子但增幅最大，NO2 吸电子却增幅最小。（证据：pack/stages/1/public/data/batch_removal.csv 四母体 OS−pristine 差值；建议：改为不绑定电子效应的中性表述，如“对部分官能化母体有增益、对母体 UiO-66 削弱”，并将电子效应列为未检验假设。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段分别承担「筛选定方向并提竞争假设」「混合+动力学改判定」「等温/孔隙/结构/再生做决策」的任务，任务重心逐段变化：阶段 1 只给 8 材料×3 PFAS 批式，要求自建 H1–H4 与判别预测；阶段 2 引入痕量 11-PFAS、48 h 时间序列与 C0 列，把课题从「是否提升」转为「容量/选择性/动力学三者中哪个成立」；阶段 3 再引入等温线、N2/DVS、PXRD、5 循环再生，从机制判定转为有条件的材料与洗脱决策。三阶段不是同一计算换数据集：阶段 2 的唯一新增推理是链长 Pearson r、动力学终点与 C0 混杂；阶段 3 的新增推理是模型外推审查、孔隙与水竞争、结构稳定性与回收率。 | pack/stages/1/goal.md（任务 2–5：配对差值、SD 比较、提出 H1–H4 与判别预测）; pack/stages/2/goal.md（新增 trace_removal/kinetics_timeseries/kinetics_psor2 与链长 r、C0 混杂）; pack/stages/3/goal.md（任务 1–6：实测 qe/Kd、Langmuir 外推、N2/DVS、PXRD、再生与溶剂回收）; pack/task.md（三阶段释放概览） |
| 新证据能改变下一步 | 25 | 3 | 数据本身确实构成逐步纠偏：阶段 2 的 trace_removal 显示母体 UiO-66 的 OS 差值 −0.247 且 10/11 变差，直接推翻阶段 1 的 H1（OS 普遍提高）；链长 r 均为强正相关（0.884–0.945），说明 H3 的「逆转排序」不成立；kinetics_timeseries 的 initial_conc_ug_L 让「OS 更慢」的读数被 C0 混杂（GenX F4-OS 444.9 vs F4 70.89）制约；阶段 3 的等温线又显示「动力学终点更高」不能等同于平衡容量提升（OS 母体 qe 618.9→360.5、Kd 7934→5763），且 Langmuir qmax（F4-OS 3631–4107 vs 实测 712.6）与 N2/DVS 重复列迫使研究者把机制改写为「孔隙/水竞争的母体依赖相关性」。扣分点：阶段 2 任务 4 直接写出拟二级 R² 全部数值，阶段 3 任务 3/5/6 直接写出 15.42 vs 17.70、MeOH 0.819 vs MeOH-NaCl 0.758 以及「(F)4-OS 优先、母体 UiO-66 不宜 OS 化」的结论，纠偏方向被题面（及很可能同样可见的 acceptance.md 中 0.733/−0.147/7934 等目标值）预先给出，新证据更像是「核对题面给定的答案」，而不是迫使得出该结论。 | pack/stages/2/goal.md 任务 4（直接给出 H 0.952/0.980、H-OS 0.980/0.993 等 R²）; pack/stages/3/goal.md 任务 3（15.42 vs 17.70）与任务 5（0.819/0.758）、任务 6（(F)4-OS 优先、母体 UiO-66 不宜 OS 化）; pack/private/reference.md（H1 证伪、H3 基本证伪、H4 需修正）; pack/acceptance.md 第 5–7 行（目标数值直接列在验收条件中） |
| 可交互完成性 | 20 | 3 | 可行性强：全部交付物只需读公开 CSV 做算术（分组均值、差值、Pearson r、相对百分比、行级比较），data_contract.md 明确描述了每个字段（qf 为单次值、kinetics 含初始浓度、N2/DVS 无单位只能相对比较、loading_level 分组规则、源表已有 Kd 列），阶段 goal 又把任务拆成编号清单，Agent 写一个 python3 脚本即可一次性产出 report/evidence 的表格。限制在于验收点目数量过大：三阶段合计约 40+ 个精确数值检查点（均值、排序、差值、r 区间、3 min/2880 min 关键点、qmax、N2/DVS 百分比、PXRD 峰强比、循环范围与回收率）加 8 条局限与引用，有限轮次下有漏项风险；且部分目标值依赖源文件重复系的取舍（见 critical_issues 2），Agent 若按同文件配对会得到与验收不同的 N2 百分比。 | pack/stages/3/goal.md 任务 1–6（六个编号任务、7 个新 CSV）; pack/stages/3/public/data/data_contract.md（loading_level 派生规则、qe 不可反推、_raw 无单位）; pack/acceptance.md 第 3–11 行（验收点目密度） |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎逐项可检查：文件存在性（submission/report.md、evidence/ 汇总 CSV、python3 可复现入口、不得含 private/参考文件）、必须引用的 10 个 CSV 文件名、逐阶段的具体数值（0.733/0.321、−0.147/+0.153/+0.223/+0.208、0.922→0.701、0.878→0.455、618.9/415.7/360.5/712.6 与 7934/4427/5763/11984、3631–4107 vs 712.6、r 0.88–0.95）、必须报告的数据质量问题（15.42 vs 17.70、F4 列重复、0.85–0.86 归一化）、以及明确的禁令（不得把 _raw 写成 m²/g、不得宣称统计显著、不得写编造条件）和来源/许可要求；抽查参考值的复算（各材料均值、4 母体 OS−pristine 均值、11-PFAS 均值与变差计数、四种羧酸 r、Kd、循环范围、回收率）与公开 CSV 一致。小瑕疵：少数条目仍是判断性表述（「至少提出 2 个可证伪的竞争假设」「机制表述为相关而非因果」），需人工或 LLM 判定；N2 「OS 约 −3% 到 −46%」在重复列并存时结论依赖取舍。 | pack/acceptance.md 第 3–11 行（逐条数值与禁令）; pack/stages/3/public/data/isotherm_pfoa.csv（理论最大 qe 618.9/415.7/360.5/712.6 分别对得上）; pack/stages/3/public/data/n2_uptake_summary.csv（UiO-66 pristine 15.42 行与 17.70 行并存）; pack/stages/2/public/data/trace_removal.csv（UiO-66 均值 0.678、OS 变差 10/11） |
| 题目区分度 | 15 | 4 | 题材与判定结构都很特殊：UiO-66 四种母体 × OS 有机硅烷涂层的母体依赖效应，围绕「容量—选择性—动力学」三分解做数据判别，并连续设置四个真实数据陷阱（动力学 C0 跨材料相差 6 倍不得直接比速率、Langmuir qmax 远超实测需判外推失效、N2/DVS 无单位表头且重复列需只报相对变化、PXRD 归一化基准 0.85–0.86 不可跨谱比峰强），落点是带条件的选材 + 洗脱溶剂决策（(F)4-OS / 母体 UiO-66 禁忌 / 短链 GenX 另选 / MeOH-NaCl 依材料）。这种结构与只换材料名或换目标药剂的参数变体题有明显区别。局限：本工作区只能看到该题包，无法与同批其他题包逐项对照，因此区分度判断基于题包自身结构与特有陷阱。 | pack/task.md（核心问题表述与三阶段路径）; pack/stages/3/goal.md 任务 2/3/4（qmax 外推、无单位孔隙、归一化不一致三类陷阱）; pack/private/reference.md（H1/H3 证伪、H4 需修正的结构） |

关键问题：
- [major] 阶段 2/3 的 goal.md 把待推导的数值与最终结论直接写进任务提示（拟二级 R² 全表、N2 15.42 vs 17.70、MeOH 0.819 vs 0.758、以及「(F)4-OS 优先、母体 UiO-66 不宜 OS 化」），若 acceptance.md 对科研 Agent 可见，则 0.733/−0.147/r 0.88–0.95/7934 等目标值也全部预先公开，任务会从「用新证据改假设」变成「把题面给定的答案复算抄录」，新证据不会再改变下一步研究。（证据：pack/stages/2/goal.md 任务 4；pack/stages/3/goal.md 任务 3/5/6；pack/acceptance.md 第 5–7 行；建议：goal.md 只保留「比较什么、用什么列、输出什么格式」，删去预期数值与结论性措辞（把 0.819/0.758、R² 数字、最终选材建议移回 private/reference.md）；若 acceptance.md 会对 Agent 展示，将其拆为 checkable 的公开版（文件、结构、格式、禁令）与仅评审可见的数值版。）
- [minor] 验收条件要求「OS N2 约 −3% 到 −46%」，但数据中 UiO-66 未涂层有 15.42 与 17.70 两个值、OS 有 14.91 与 13.50 两个值（分属两个文件），按同文件配对算 UiO-66-OS 为 −24%，按跨文件配对算 −3%；-3% 虽标了「约」，但按正确的同文件配对会落在验收区间外。（证据：pack/stages/3/public/data/n2_uptake_summary.csv 第 2/4 行（15.42→14.91）与第 51/55 行（17.70→13.50）；pack/acceptance.md 第 7 行；建议：在 stages/3/public/data/data_contract.md 或 goal 任务 3 中明确配对规则（建议同 source_file 内配对），并把验收改为区间或列出两端取值（例如「UiO-66-OS 约 −3%（与 15.42 对）或 −24%（与 17.70 对）均可，需说明取值依据」）。）
- [minor] task.md 与各阶段 data_contract.md 都把派生脚本指向 `evidence/architect_datasets.py`，但该文件不在 pack 中（pack 仅有 public/data/*.csv），而 `evidence/` 又是要求 Agent 写入的输出目录，容易导致 Agent 去找不存在的脚本或覆盖同名文件。（证据：pack/task.md 第 9 行（「派生脚本见 evidence/architect_datasets.py」）；pack/stages/1/public/data/data_contract.md 第 3 行；pack/acceptance.md 第 4 行（evidence/ 需可更现代码入口且不含 private/ 文件）；建议：把该引用移到 provenance.md（只对生成方/评审有意义），或将 architect_datasets.py 一并放入 pack 并在 task.md 注明 Agent 输出使用的脚本名不要与它重名。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本 audit/verify_reference.py 从公开 CSV 重算 233 项断言全部通过，覆盖三阶段均值、OS−pristine 差值、链长 Pearson r、动力学时间点与 C0、等温 qe/Kd/qmax/R²、N2/DVS 相对变化、PXRD 窗口、再生与回收率；未发现编造或无法复现的关键数值。 | audit/verify_reference.py; audit/verify_output.txt; pack/stages/1/public/data/batch_removal.csv; pack/stages/2/public/data/trace_removal.csv; pack/stages/2/public/data/kinetics_timeseries.csv; pack/stages/3/public/data/isotherm_pfoa.csv; pack/stages/3/public/data/isotherm_model_params.csv; pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/3/public/data/dvs_water_summary.csv; pack/stages/3/public/data/pxrd_peaks.csv; pack/stages/3/public/data/regeneration_cycles.csv; pack/stages/3/public/data/regeneration_recovery.csv |
| 引用可追溯 | 25 | 4 | 关键数值均可按文件名加 material/pfas/time_min/loading_level/cycle 唯一定位到相应 CSV 行；参考答案虽未逐条给行号，但给出了材料、PFAS、时间点、加载水平、循环编号等可核对键，且所引文件全部存在，抽查与逐项重算均能对应。 | pack/private/reference.md; pack/stages/1/public/data/batch_removal.csv; pack/stages/2/public/data/trace_removal.csv; pack/stages/2/public/data/kinetics_timeseries.csv; pack/stages/3/public/data/isotherm_pfoa.csv; pack/stages/3/public/data/regeneration_cycles.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数（批式 24、痕量 88、动力学 132、等温 72、再生 60、回收 12）与 data_contract/provenance 一致；无缺失值、无重复键；分数均在 0–1 范围；N2/DVS 的无单位表头、UiO-66 15.42 vs 17.70、F4 未涂层列与 UiO-66 相同、PXRD PDMS 归一化基准不一致等异常均在参考答案和脚本中被识别，未把原始读数误写为 m²/g 或 cm³/g。 | pack/provenance.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | pack/provenance.md 与 pack/task.md 明确给出 Zenodo record 12634526、DOI 10.5281/zenodo.12634526、记录页 URL、CC-BY-4.0 许可、配套论文 DOI 10.1002/adma.202413120，并逐文件说明从 xlsx/CSV 到公开 CSV 的派生链；引用要求也明确要求不得声称为本任务原创。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考答案用 8 条局限显式说明条件未记录、源表文本笔误与负值/>1 异常、动力学 C0 混杂且无重复、只有 PFOA 等温线且 qmax 外推、N2/DVS 无单位、PXRD 无精修、再生仅 5 循环、样本少未做显著性检验；综合判断明确把机制称为相关性解释而非已证因果，并给出短链/GenX 仍弱和真实水体需补数据的边界。 | pack/private/reference.md; pack/acceptance.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |

关键问题：
- [minor] 参考答案把羧酸 C4→C9 的强 Pearson 相关表述为“链长排序保持/链越长去除越高”，但数据并非严格单调：四个材料的 PFBA(C4) 均高于 PFPA(C5)（如 UiO-66 0.316 vs 0.158，UiO-66-OS 0.082 vs 0.0），强正相关不等于排序完全保持；更准确的说法是 OS 未逆转长链总体优势且未改变总体正相关。（证据：pack/stages/2/public/data/trace_removal.csv 中 PFBA/PFPA 行；pack/private/reference.md 第 23、40 行；audit/verify_reference.py 的 Pearson r 检查（0.907/0.945/0.900/0.884）；建议：改为“C4→C9 总体强正相关，但 C4→C5 非单调；OS 压低部分短/中链、未逆转长链总体优势”，避免把相关系数表述为严格链长排序。）
- [minor] 综合判断称“OS 提高 48 h 终点”，但 UiO-66-(F)4 的 PFOS 48 h 由 0.973 略降至 0.972，虽幅度很小且后文已列出两值，概括仍不够精确。（证据：pack/stages/2/public/data/kinetics_timeseries.csv 中 UiO-66-(F)4 与 UiO-66-(F)4-OS 的 PFOS 2880 min 行；pack/private/reference.md 第 24、41 行；建议：改为“多数材料/PFAS 在 48 h 的 OS 终点更高；F4 的 PFOS 基本持平/略降”，与逐项数值保持一致。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1 各材料 3-PFAS 平均去除分数",
      "reference": "UiO-66 0.691、UiO-66-OS 0.544、UiO-66-NO2 0.321、UiO-66-NO2-OS 0.474、UiO-66-NH2 0.357、UiO-66-NH2-OS 0.579、UiO-66-(F)4 0.525、UiO-66-(F)4-OS 0.733",
      "recomputed": "0.69128、0.544127、0.320919、0.473893、0.356605、0.579137、0.525124、0.733228",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "阶段 1 OS−pristine 差值及均值",
      "reference": "UiO-66 −0.221/+0.080/−0.300（均值 −0.147）；NO2 +0.209/+0.289/−0.039（+0.153）；NH2 +0.301/+0.305/+0.062（+0.223）；(F)4 +0.232/+0.176/+0.215（+0.208）",
      "recomputed": "UiO-66 −0.220945/+0.079699/−0.300213（−0.147153）；NO2 +0.208558/+0.289326/−0.038960（+0.152975）；NH2 +0.300740/+0.304959/+0.061897（+0.222532）；(F)4 +0.232463/+0.176418/+0.215430（+0.208104）",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "UiO-66-OS 的 PFOA 与 GenX 负效应",
      "reference": "PFOA 0.922→0.701；GenX 0.494→0.194",
      "recomputed": "PFOA 0.921554→0.700609；GenX 0.494082→0.193869",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "阶段 2 各材料 11-PFAS 平均去除率",
      "reference": "UiO-66 0.678、UiO-66-OS 0.430、UiO-66-NO2 0.293、UiO-66-NO2-OS 0.321、UiO-66-NH2 0.332、UiO-66-NH2-OS 0.463、UiO-66-(F)4 0.527、UiO-66-(F)4-OS 0.674",
      "recomputed": "0.677545、0.430273、0.293091、0.320909、0.332000、0.463273、0.527455、0.674455",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "阶段 2 11 项均值差及变差项数",
      "reference": "UiO-66 −0.247（10/11 变差）、NO2 +0.028（6/11 变差）、NH2 +0.131（3/11 变差）、(F)4 +0.147（0/11 变差）",
      "recomputed": "−0.247273（10/11）、+0.027818（6/11）、+0.131273（3/11）、+0.147000（0/11）",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "UiO-66-OS 短/中链变化",
      "reference": "PFHpA 0.878→0.455、PFHxS 0.782→0.364、GenX 0.528→0.162、ADONA 0.969→0.727；PFNA 仍 0.965",
      "recomputed": "PFHpA 0.878→0.455、PFHxS 0.782→0.364、GenX 0.528→0.162、ADONA 0.969→0.727；PFNA 0.936→0.965",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "UiO-66-NH2-OS 长链提升",
      "reference": "PFNA 0.792→0.982、PFOA 0.452→0.881、ADONA 0.293→0.716",
      "recomputed": "0.792→0.982、0.452→0.881、0.293→0.716",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "羧酸 C4→C9 的 Pearson r",
      "reference": "UiO-66 +0.907、UiO-66-OS +0.945、UiO-66-(F)4 +0.900、UiO-66-(F)4-OS +0.884",
      "recomputed": "0.907324、0.944628、0.899543、0.883642",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv + pfas_identity.csv"
    },
    {
      "claim": "动力学 PFOA 3/60/1440/2880 min",
      "reference": "H 0.825/0.839/0.835/0.829；H-OS 0.505/0.746/0.918/0.942；F4 0.332/0.701/0.856/0.884；F4-OS 0.359/0.782/0.940/0.933",
      "recomputed": "H 0.824899/0.838884/0.835166/0.829103；H-OS 0.505335/0.746241/0.918189/0.942029；F4 0.332479/0.700879/0.855840/0.883779；F4-OS 0.359466/0.782172/0.940360/0.933159",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv"
    },
    {
      "claim": "动力学 PFOS/GenX 48 h 终点",
      "reference": "PFOS：H 0.710、H-OS 0.979、F4 0.973、F4-OS 0.972；GenX：H 0.288、H-OS 0.449、F4 0.085、F4-OS 0.365",
      "recomputed": "PFOS 0.709539/0.978731/0.972528/0.971880；GenX 0.287986/0.448998/0.084638/0.365475",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv"
    },
    {
      "claim": "拟二级 R²（PFOA/PFOS）",
      "reference": "H 0.952/0.980、H-OS 0.980/0.993、F4 0.862/0.950、F4-OS 0.936/0.927",
      "recomputed": "0.952/0.980、0.980/0.993、0.862/0.950、0.936/0.927",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_psor2.csv"
    },
    {
      "claim": "各材料/PFAS 初始浓度 C0",
      "reference": "PFOA 123.7/123.7/273.1/172.2；PFOS 123.7/123.7/172.1/234.1；GenX 89.31/89.31/70.89/444.9 µg/L",
      "recomputed": "PFOA 123.7/123.7/273.1/172.2；PFOS 123.7/123.7/172.1/234.1；GenX 89.31/89.31/70.89/444.9",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv"
    },
    {
      "claim": "PFOA 等温线实测最大 qe",
      "reference": "UiO-66 618.9、UiO-66-F4 415.7、UiO-66-OS 360.5、UiO-66-F4-OS 712.6 µg/g",
      "recomputed": "618.889、415.731、360.480、712.628",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_pfoa.csv"
    },
    {
      "claim": "Kd 与 logKd",
      "reference": "UiO-66 7934 L/kg（3.90）、F4 4427（3.65）、OS 5763（3.76）、F4-OS 11984（4.08）",
      "recomputed": "7933.90/3.89949、4427.49/3.64616、5762.85/3.76064、11983.77/4.07859",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_model_params.csv"
    },
    {
      "claim": "Langmuir qmax 线性/非线性",
      "reference": "UiO-66 805.3/872.2；F4 661.2/2265.5；OS 438.7/599.2；F4-OS 3631.3/4106.7",
      "recomputed": "805.303/872.187、661.191/2265.535、438.717/599.191、3631.250/4106.694",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_model_params.csv"
    },
    {
      "claim": "模型拟合 R² 线性/非线性 F/L",
      "reference": "线性：0.972/0.986、0.873/0.912、0.838/0.801、0.964/0.951；非线性：0.969/0.962、0.821/0.813、0.849/0.835、0.975/0.977",
      "recomputed": "线性 0.971554/0.986297、0.873039/0.911606、0.838053/0.800675、0.963741/0.951192；非线性 0.968822/0.961585、0.820846/0.812521、0.848778/0.834568、0.975337/0.977337",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_model_params.csv"
    },
    {
      "claim": "N2 未涂层/OS/PDMS 最大 uptake 与数据不一致",
      "reference": "UiO-66 15.42（另一文件 17.70）、F4 15.42（与 UiO-66 相同）、NH2 15.18、NO2 10.92；OS 14.91/11.55/8.21/8.37；PDMS 8.00/7.06/2.21/5.79",
      "recomputed": "UiO-66 15.4169 与 17.7039；F4 15.4169；NH2 15.1810；NO2 10.9189；OS 14.9149/11.5522/8.2061/8.3688；PDMS 7.9995/7.0601/2.2113/5.7879",
      "status": "matched",
      "source": "pack/stages/3/public/data/n2_uptake_summary.csv"
    },
    {
      "claim": "N2 OS 与 PDMS 相对下降范围",
      "reference": "OS 约 −3% 到 −46%；PDMS 约 −47% 到 −85%",
      "recomputed": "OS −3.26% 到 −45.95%；PDMS −46.99% 到 −85.43%",
      "status": "matched",
      "source": "pack/stages/3/public/data/n2_uptake_summary.csv"
    },
    {
      "claim": "DVS 最大水吸附及 OS 相对变化",
      "reference": "UiO-66 28.20→24.91（−12%）、NO2 16.81→15.69（−7%）、NH2 20.79→17.13（−18%）、F4 29.19→18.32（−37%）；PDMS 16.19/12.94/9.09/18.90",
      "recomputed": "28.2013→24.9107（−11.67%）、16.8138→15.6854（−6.71%）、20.7924→17.1277（−17.63%）、29.1862→18.3192（−37.23%）；PDMS 16.1893/12.9437/9.0946/18.8996",
      "status": "matched",
      "source": "pack/stages/3/public/data/dvs_water_summary.csv"
    },
    {
      "claim": "PXRD 特征峰窗口与 PDMS 归一化异常",
      "reference": "6.5–8° 约 7.3°、8–9.5° 约 8.5°、11–13° 约 12°；PDMS F4/NH2/NO2 6.5–8° 最大 0.85–0.86；8.5° 比约 0.15–0.34、12° 比约 0.016–0.092",
      "recomputed": "7° 窗口 7.01–7.53°；8.5° 窗口 8.15–8.91°；12° 窗口 11.68–12.22°；PDMS F4/NH2/NO2 0.8525–0.8595；实验谱 8.5° 比 0.1498–0.3415、12° 比 0.0158–0.0920",
      "status": "matched",
      "source": "pack/stages/3/public/data/pxrd_peaks.csv"
    },
    {
      "claim": "PFOA 再生 Cycle 1→5 吸附分数",
      "reference": "UiO-66-H 0.190→0.312、UiO-66-F4 0.367→0.537、OS-UiO-66-H 0.230→0.400、OS-UiO-66-F4 0.523→0.688",
      "recomputed": "0.189537→0.311643、0.366879→0.536624、0.229673→0.399506、0.523230→0.688114",
      "status": "matched",
      "source": "pack/stages/3/public/data/regeneration_cycles.csv"
    },
    {
      "claim": "再生分数范围及 GenX 最低",
      "reference": "PFOA 0.75–1.01、PFOS 0.87–1.11、GenX 0.35–0.90；PFOS 吸附 0.55–0.98、GenX 0.09–0.22",
      "recomputed": "PFOA 0.7472–1.0140、PFOS 0.8653–1.1103、GenX 0.3492–0.9032；PFOS 吸附 0.5492–0.9813、GenX 0.0932–0.2173",
      "status": "matched",
      "source": "pack/stages/3/public/data/regeneration_cycles.csv"
    },
    {
      "claim": "三种溶剂总回收率",
      "reference": "UiO-66-H 0.661/0.755/0.686；UiO-66-H-OS 0.760/0.838/0.676；UiO-66-F4 0.819/0.758/0.752；UiO-66-F4-OS 0.833/0.898/0.745",
      "recomputed": "0.661172/0.755059/0.686466；0.759540/0.838021/0.676102；0.818590/0.757790/0.751558；0.833170/0.897563/0.745263",
      "status": "matched",
      "source": "pack/stages/3/public/data/regeneration_recovery.csv"
    },
    {
      "claim": "公开数据行数与缺失/重复检查",
      "reference": "24 批式行、88 痕量行、132 动力学行、72 等温点、60 再生行、12 回收行；无缺失、无重复键",
      "recomputed": "24/88/132/72/60/12；缺失 0；重复键 0",
      "status": "matched",
      "source": "pack/stages/*/public/data/*.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "审计仅使用 pack/ 中的公开派生 CSV 与 provenance/data_contract 文本，未读取 pack 外的原始 xlsx、source_data/zenodo_record.json 或网络元数据，因此无法独立核验原始文件 SHA256、Excel 原始行表或 Zenodo 许可字段，只确认 pack 内声明的 DOI/许可与派生链；未重做 Langmuir/Freundlich 非线性拟合、未做统计显著性/不确定度传播、未做 PXRD 全谱精修；N2/DVS 因无单位只做相对比较。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-b2a6b9eabb26c1ec857cc88e9a756319bad21d4c02738307fd75846389a6b188`
- 科研协作设计专家：`local-0ecbeece108086c7a3062ca09d56ba94b0715c124a72a230584012318f644273`
- 证据审计专家：`local-fe1cff2791170deb63e5eda40efea69cd3d0dec954d4ca37a85bfcb1e5f198ad`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
