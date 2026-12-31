# 题包评审报告：uio66_os_coating_capacity_selectivity / 20261231-2249-uio66_os_coating_capacity_selectivity-r3

- 轮次：r3 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:50:55+08:00 · 完成：2026-12-31T22:50:55+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 核心问题真实可证伪、条件与单位处理严谨、跨实验对照与 C0/文件间不一致等混杂均已识别，参考答案几乎所有关键数值经复算吻合；仅存辅助表 PFPA 链长标注错误、链长 Pearson r 参考值偏差接近容差边缘、以及未指出动力学后段非单调三处非阻塞问题。 |
| 科研协作设计专家 | 100.0 | pass | 三阶段从批式筛选→痕量混合与动力学→等温线/孔隙/PXRD/再生递进自然，新证据能证伪 H1/H3 并暴露跨实验矛盾与 C0 混杂，交付物全部可由公开 CSV 在有限轮次内算出，验收条目含明确容差与禁用项，仅有两处 minor 的题面示例/路径与数据不一致。 |
| 证据审计专家 | 77.5 | revise | 参考答案的数值几乎全部用独立代码从公开 CSV 精确复现且局限说明诚实，但链长 Pearson r 依赖 pfas_identity.csv 中 PFPA=5 的化学错误与未声明的 6/7 点取舍，导致 H3 判据数字按字面无法复现；另有 PXRD 强度区间与阶段1 SD 比较两处轻微表述不准，需修正后再放行。 |

- **总分：88.33 / 100**（三角色等权平均，最低角色 77.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 核心问题是真实且可证伪的（OS 表面涂层对 UiO-66 系列 PFAS 吸附效应属于容量/链长选择性/表观动力学哪一类），H1–H4 均给出可判别预测且与数据对应：H1 被批式（UiO-66 均值 0.691→0.544）、痕量（−0.247，10/11 恶化）与等温线（qe 618.9→360.5 µg/g、Kd 7934→5763 L/kg）三处一致证伪；H3 被 4 材料链长强正相关（r≈0.88–0.95）基本证伪；H4 判定为证据不足，未夸大。未见机制层面的科学错误。扣分点：公开辅助表 pfas_identity.csv 把 PFPA 链长标为 5（与 PFPeA 重复），而 11 种 PFAS 中 PFPA/PFPeA 去除率明显不同（0.158 vs 0.506），该表因此自相矛盾（全氟丙酸应为 C3）；这一错误虽未进入参考答案的 C4→C9 回归，但会误导按表严格取数的学生。 | pack/task.md#L3; pack/private/reference.md#L23; pack/private/reference.md#L40-L42; pack/stages/2/public/data/pfas_identity.csv#L2-L12; pack/stages/2/public/data/trace_removal.csv#L6-L8 |
| 量纲、单位与条件 | 25 | 4 | 单位与量纲处理规范且前后一致：qe 为 µg/g、Ce 与 C0 为 µg/L、Kd 为 L/kg（含 logKd）、时间为 min、N2 温度 77 K；去除率/再生率明确为 0–1 小数（并指出源表 % 表头与小数不符）；N2/DVS 列名带 _raw 并明确声明源表无单位、不得算 BET 或写成 m²/g/cm³/g；等温线 K_molar 与 KF/KL 单位未注明也如实写出。批式/痕量的接触时间、pH、离子强度、搅拌均统一标为“未记录”，未做反推或编造；trace 的 10 mg/10 mL 注明来自工作簿标注而非汇总表；`19. 8%`→0.198 的文本笔误来源有交代。我核对 reference 中单位型数值（qe 618.9/415.7/360.5/712.6 µg/g、Kd 7934/4427/5763/11984 L/kg、C0 123.7/172.2/273.1/234.1 µg/L）与 CSV 均一致。 | pack/stages/3/public/data/data_contract.md#L29-L34; pack/stages/3/public/data/data_contract.md#L45; pack/stages/2/public/data/data_contract.md#L16-L36; pack/stages/1/public/data/data_contract.md#L20; pack/private/reference.md#L31-L36 |
| 对照与可比性 | 25 | 4 | 对照与可比性设计完整：始终以同母体 pristine vs OS 配对（4 母体 × 3 PFAS、11 PFAS、等温线、5 循环、3 溶剂逐材料）；动力学逐材料/PFAS 显式给出 initial_conc_ug_L，并指出 F4/F4-OS 的 C0 不同（PFOA 273.1 vs 172.2、PFOS 172.1 vs 234.1、GenX 70.89 vs 444.9）因而不能跨材料比速率、只有 H/H-OS 的 PFOA(123.7)/PFOS(123.7)/GenX(89.31) 同 C0；批式/痕量（高浓度单组分 vs 混合痕量）与动力学（不同批次、无重复）的跨实验差异被显式列为混杂而非直接合并；N2 按同 source_file 配对，报告了 UiO-66 pristine 15.42 vs 17.70 的文件间不一致与 F4 pristine 列疑似复制（同 n_points/同 p_over_p0_max/同数值），并说明只能相对比较；PXRD 报告 PDMS-F4/NH2/NO2 的 6.5–8° 窗口峰强仅 0.85–0.86（归一化基准不同）故不可跨系列比峰强比；再生仅 5 循环单条件、不可外推长期稳定性也已写明。 | pack/private/reference.md#L25-L27; pack/private/reference.md#L33-L36; pack/stages/3/public/data/n2_uptake_summary.csv#L2-L2,L17-L17,L33-L33,L51-L51; pack/stages/3/public/data/pxrd_peaks.csv#L26-L30; pack/stages/2/public/data/kinetics_timeseries.csv#L46-L67 |
| 数据与结论一致性 | 25 | 3 | 我逐项复算了参考答案的关键数值，绝大多数与公开 CSV 逐位吻合：批式 8 材料均值（0.691/0.544/0.321/0.474/0.357/0.579/0.525/0.733）与 OS−pristine 差值（−0.147/+0.153/+0.223/+0.208）；痕量均值（0.678/0.430/0.293/0.321/0.332/0.463/0.527/0.674）与恶化项数（10/11、6/11、3/11、0/11）；动力学 3/60/1440/2880 min 关键点、48 h PFOS/GenX、拟二级 R²（0.952/0.980/0.980/0.993/0.862/0.950/0.936/0.927）；等温线 qe_max/Kd、线性与非线性 qmax 及 F/L R²；N2 15.42/17.70/14.91/11.55/8.21/8.37 与 −3%~−46%、PDMS −47%~−85%、PFAS 负载 8.09/9.03/2.82 与 10.12/10.95/9.87；DVS 28.20→24.91（−12%）、29.19→18.32（−37%）等；PXRD 7.3°=1.0、8.5° 0.15–0.34、12° 0.016–0.092；再生 0.190→0.312 等与回收率 0.661/0.755/0.686 等，全部核对通过。结论表述也克制：H1 证伪、H3“基本证伪”、H4“未定”，机制写成相关性解释，显式拒绝“OS 普遍提升”和统计显著，qmax 标为外推。扣分点：链长 Pearson r 与我从 trace_removal.csv 按 C4→C9（PFBA/PFPeA/PFHxA/PFHpA/PFOA/PFNA 6 点）复算值有系统性偏差（UiO-66 0.907 vs 我算 0.944；F4 0.900 vs 0.882；F4-OS 0.884 vs 0.928），偏差幅度 0.003–0.045，虽有 ±0.05 验收容差兜底且定性结论不变，但已在容差边缘，存在评分口径风险；另外未指出动力学曲线非单调（如 UiO-66-H PFOA 60 min 0.839→2880 min 0.829、PFOS 1440 min 0.765→2880 min 0.710、F4-OS PFOA 0.940→0.933），这直接影响把 2880 min 值当作“终点/平衡”比较的稳健性。 | pack/private/reference.md#L13-L16; pack/private/reference.md#L20-L23; pack/private/reference.md#L31-L36; pack/stages/2/public/data/trace_removal.csv#L2-L12,L79-L89; pack/stages/2/public/data/kinetics_timeseries.csv#L79-L133; pack/stages/3/public/data/isotherm_pfoa.csv#L38-L73; pack/stages/3/public/data/regeneration_recovery.csv#L2-L13 |

关键问题：
- [minor] pfas_identity.csv 将 PFPA 的全氟碳链长标为 5，与 PFPeA（同样标 5）重复；数据中 PFPA 与 PFPeA 是两种去除率明显不同的物种（UiO-66 0.158 vs 0.506），说明 PFPA 应为全氟丙酸（C3）。该表是链长相关性分析的取数依据，按“羧酸 C4→C9”直接筛表会把 PFPA 误纳入，改变 6 点集合与 Pearson r。（证据：pack/stages/2/public/data/pfas_identity.csv#L2-L3,L12；pack/stages/2/public/data/trace_removal.csv#L6,L8；pack/stages/2/public/data/data_contract.md#L20；建议：把 pfas_identity.csv 中 PFPA 的 perfluorocarbon_chain_length 改为 3，并在 data_contract.md 中注明链长回归只用 PFBA(C4)–PFNA(C9) 六个羧酸；或改名标注为 PFPrA(C3)。）
- [minor] 参考答案给出的链长 Pearson r 与公开 CSV 按 C4→C9 六点复算值不一致（如 UiO-66 称 0.907、实算 0.944；F4-OS 称 0.884、实算 0.928），偏差最高 0.045，接近验收 ±0.05 容差，可能导致按参考答案判分与正确复算结果错配。（证据：pack/private/reference.md#L23；pack/stages/2/public/data/trace_removal.csv#L2-L12,L79-L89；建议：以 PFBA/PFPeA/PFHxA/PFHpA/PFOA/PFNA 六点重算四个 r（约为 0.944/0.948/0.882/0.928）并同步写入参考答案与验收说明。）
- [minor] 参考答案把 2880 min 数值当作“48 h 终点”与 3 min 初始点比较，但时间序列存在明显非单调与倒挂（UiO-66-H PFOA 0.838@60 min→0.829@2880 min、21.14 µg/L 残留高于 19.93；PFOS 1440→2880 由 0.765 降至 0.710；F4-OS PFOA 1440 min 0.940→2880 min 0.933），说明单次未重复的 48 h 点不构成稳态终点，参考结论中“48 h 终点更高/更低”的表述稳健性低于其字面含义。（证据：pack/stages/2/public/data/kinetics_timeseries.csv#L79-L100,L112-L122,L46-L67；pack/private/reference.md#L24-L25；建议：在局限中补充“动力学后段时间点非单调、无重复，2880 min 只能作为最后取样点而非平衡终点”，并相应弱化基于 48 h 终点的方向性判断。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是不同数据模态的递进而非换参数：阶段1只有批式 3-PFAS 去除率与 SD（8 材料），只能提竞争假设；阶段2换成痕量 11-PFAS 混合 + 48 h 动力学时间序列 + 链长身份表，把“容量/选择性/动力学”从口号变成可算的 Pearson r、初始斜率、48 h 终点与 PSO R²；阶段3再叠加 PFOA 等温线（72 行）、N2/DVS 孔隙与水竞争、PXRD、5 周期再生与洗脱回收，转成容量/稳定性/操作条件决策。每阶段的证据类型不同（去除率→动力学→热力学与表征），任务本身也从“描述+提假设”升级到“模型审查+综合选材”。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新增资料确实能推翻或修正假设：阶段1的 H1“OS 普遍提高容量”在阶段2被 trace_removal.csv 直接证伪（UiO-66 11 项中 10 项变差，OS−pristine 均值 −0.247），H3 被 C4→C9 强正相关（r≈0.88–0.95）基本否掉；阶段2动力学又暴露出跨实验方向矛盾（同 C0 的 UiO-66-H/H-OS 在 PFOA/PFOS 上 OS 初始更低、48 h 终点更高，与批式 PFOA 0.922→0.701 相反），并给出 C0 混杂（GenX 70.89 vs 444.9 µg/L）迫使研究者纠正“速率比较”的推断；阶段3等温线既确认母体 UiO-66 OS 容量下降（618.9→360.5 µg/g、Kd 7934→5763 L/kg）又显示 qmax 严重外推，N2/DVS 下降与 PXRD 晶相保留则把机制从“容量增益”改向“孔口可及性/水竞争”的相关性解释。每阶段都留下“下一批最有判别力的数据”的收口。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/2/public/data/trace_removal.csv; pack/stages/3/public/data/isotherm_model_params.csv; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 所有交付物都可由公开 CSV 纯计算得到：均值/配对差值、Pearson r（pfas_identity.csv 给了 C4–C9 链长）、等温线按 loading_level 三重复求组均值、N2/DVS 相对百分比、PXRD 窗口峰强是否为 1、再生与回收率排序，均无需外部工具或联网；数据契约明确写出易错点（source_sample_id 不能当分组键、qe 不可反推、_raw 无单位不可算 BET、GenX 无 PSO 拟合、文本笔误 19. 8%），降低了无解风险；任务虽条目多但可一次性脚本化产出 report.md + evidence/ 汇总表。 | pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; pack/stages/3/public/data/isotherm_pfoa.csv |
| 验收条件可检查性 | 20 | 4 | 验收条件高度可检查：指定产物路径与文件名、必引 CSV 清单、数值容差（均值/差值 ±0.005、Pearson r ±0.05、qe/Kd ±2%）、必须显式报告的异常（首循环偏低、再生分数 >1、>0.99 异常、N2 跨文件 15.42 vs 17.70 与 F4 疑似复制列、PXRD 6.5–8° 最大峰强非 1）、禁用项（不得把 _raw 写成 m²/g、不得宣称统计显著/因果、不得编造条件）与许可/DOI 要求。抽查数据可复现这些断言：isotherm 最大 qe 618.9/415.7/360.5/712.6 µg/g 与 Kd 7934/4427/5763/11984 L/kg、N2 pristine 15.42 与 17.70 并存、PXRD PDMS 系列 6.5–8° 峰强 0.853–0.859、回收率 MeOH-NaCl 4 材料 0.755/0.758/0.838/0.898 均与验收/参考一致。少数条目（“判断最优溶剂是否依赖材料”“机制为相关性而非因果”）属定性判断，但都附了支撑数值。 | pack/acceptance.md; pack/stages/3/public/data/isotherm_model_params.csv; pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/3/public/data/pxrd_peaks.csv; pack/stages/3/public/data/regeneration_recovery.csv |
| 题目区分度 | 15 | 4 | 题目绑定 Zenodo 12634526 具体数据集与“容量 vs 链长选择性 vs 传质动力学”三难判别结构，并额外内嵌数据卫生审计（跨文件不一致、疑似复制列、归一化基准差异、>1 异常、C0 混杂），不是模板换参数：换材料/换浓度无法复现同一套验收点（如 PXRD 归一化核对、N2 配对规则、qmax 外推审查）。可见 pack 内不存在其他同批题包可比对，此评分仅基于本题结构的特异性判断。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md; pack/stages/2/public/data/data_contract.md |

关键问题：
- [minor] 阶段1题面/参考答案给出的“差值小于或接近源表 SD”示例与数据不符：UiO-66-NO2 的 PFOA 差值为 +0.209，而源表 SD 为 0.136（pristine）/0.152（OS），差值明显大于 SD；被点名的只有 GenX（−0.039，SD 0.053/0.114）与 NH2 GenX（+0.062，SD 0.133/0.126）成立。该示例可能诱导研究者把一个超出 SD 的正效应描述为“不确定”。（证据：pack/stages/1/goal.md（“例如 UiO-66-NO2 的 PFOA、GenX”）；pack/private/reference.md（“NO2 的 PFOA/GenX、NH2 的 GenX 差值接近其源表 SD”）；pack/stages/1/public/data/batch_removal.csv 第8–13行；建议：把示例改为 UiO-66-NO2 的 GenX（−0.039）与 UiO-66-NH2 的 GenX（+0.062）、大 SD 的 UiO-66 的 PFOS（+0.080，SD 0.108/0.121），或改为要求“逐项报告 diff 与 SD 的比值，不预设结论”。）
- [minor] task.md 称“派生脚本见 evidence/architect_datasets.py”，但公开 pack 中不含该脚本；同时 acceptance 要求 evidence/ 内不得含 private/参考答案文件并需提供 Agent 自己的可复现代码。路径引用指向一个 Agent 在工作区里看不到的文件，可能造成报告引用一个不存在的脚本。（证据：pack/task.md 第9行 vs pack 文件清单（无 evidence/architect_datasets.py）；pack/acceptance.md 第4条；建议：要么把派生脚本随公开数据一起放入各阶段 public/data/，要么把 task.md 该句改为“数据派生方式见 provenance.md”，避免引用不可见路径。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 用 audit/verify_reference.py 独立重算了参考答案的几乎全部关键数值：阶段1 8个材料的3-PFAS均值与OS−pristine差值、阶段2 8个材料的11-PFAS均值/最小最大/变差计数、动力学3/60/1440/2880 min与48 h终点、C0、拟二级R²、等温线实测最大qe与Kd、qmax与F/L R²、N2/DVS相对变化、PXRD窗口峰强与比值、5循环吸附/再生分数范围、12格总回收率，均逐项精确匹配（容差内）。唯一例外：链长Pearson r（0.907/0.945/0.900/0.884）只能通过一个未声明的6点集合（{PFBA,PFPA,PFHxA,PFHpA,PFOA,PFNA}，即静默丢弃PFPeA且采用 pfas_identity.csv 中 PFPA=5 的错误标签）复现；若按参考答案字面“羧酸 PFBA(C4)→PFNA(C9)”或用化学正确链长（PFPA=C3, PFPeA=C5）重算，7点为0.966/0.937/0.925/0.948、含PFPeA的6点为0.945/0.948/0.881/0.928，与所报数字不一致。 | pack/stages/1/public/data/batch_removal.csv; pack/stages/2/public/data/trace_removal.csv; pack/stages/2/public/data/kinetics_timeseries.csv; pack/stages/2/public/data/kinetics_psor2.csv; pack/stages/2/public/data/pfas_identity.csv; pack/stages/3/public/data/isotherm_pfoa.csv; pack/stages/3/public/data/isotherm_model_params.csv; pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/3/public/data/dvs_water_summary.csv; pack/stages/3/public/data/pxrd_peaks.csv; pack/stages/3/public/data/regeneration_cycles.csv; pack/stages/3/public/data/regeneration_recovery.csv; audit/verify_reference.py; audit/verify_output.txt |
| 引用可追溯 | 25 | 3 | 每个数值都绑定了具体公开 CSV 文件名 + 材料/涂层/PFAS/循环/溶剂等条件，可按文件名+主键行精确回溯（如 UiO-66-H PFOA 48 h = kinetics_timeseries.csv 第89行；UiO-66-F4-OS PFOA qe=712.6 = isotherm_pfoa.csv 第58行；OS-UiO-66-F4 Cycle5 PFOA=0.688 = regeneration_cycles.csv 第59行）。未给出行号或行级引用；链长相关性的6个PFAS点集未枚举（恰好这一点导致不可唯一复现）；N2/DVS 的配对规则（同 source_file vs 跨文件）在参考答案中只用数值体现、未显式写明按哪个 source_file 配对。 | pack/stages/2/public/data/trace_removal.csv; pack/stages/3/public/data/isotherm_pfoa.csv; pack/stages/3/public/data/regeneration_cycles.csv; pack/stages/3/public/data/n2_uptake_summary.csv |
| 数据完整性 | 20 | 3 | 行数与之 contract 完全一致：trace 88行(4母体×2涂层×11PFAS)、kinetics 132行(4×11时间点×3PFAS)、isotherm 72行(4×18)、regeneration 60行(4×5×3)、recovery 12行、dvs 12行、n2 55行/6个source_file、pxrd 29条谱；单位与量纲标注（µg/g、L/kg、0–1小数、_raw 无单位）与 contract 一致；重复/异常均如实保留并被参考答案点名（源表 `19. 8%` → UiO-66-NO2-OS PFHxS=0.198 与 trace 表一致；N2 UiO-66 pristine 15.42 vs 17.70；F4 pristine 列与 UiO-66 逐行完全相同，已核验为 True；非单位化 6.5–8° 峰强仅 UiO-66-F4/NH2/NO2-PDMS 三条；再生分数>1 与回收率>1 均在数据中且被保留）。缺陷在 pfas_identity.csv：PFPA 链长标为 5（化学上为全氟丙酸 C3），且 PFPeA 同为 5 造成重复，使“羧酸 PFBA(C4)→PFNA(C9) 6点”与表内 7 个羧酸行矛盾；该错误直接进入 H3 评价所依赖的 r 值。 | pack/stages/2/public/data/data_contract.md; pack/stages/2/public/data/pfas_identity.csv; pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/3/public/data/pxrd_peaks.csv; pack/stages/3/public/data/regeneration_cycles.csv; audit/verify_output.txt |
| 来源与许可 | 15 | 3 | provenance.md 与 task.md、三份 data_contract.md、README 口径一致地给出 Zenodo record 12634526、DOI 10.5281/zenodo.12634526、许可 CC-BY-4.0（并注明 metadata.license.id 核对日期）、绑定论文 DOI 10.1002/adma.202413120（Zenodo related_identifiers isSupplementTo）、《Advanced Materials》2024、原始工作簿与 CSV 文件名清单、以及派生脚本 evidence/architect_datasets.py 的派生范围与清洗项（`19. 8%`→0.198）。局限：pack 内不含 source_data/zenodo_record.json、SHA256SUMS.txt 与 evidence/architect_datasets.py，因此许可与“数值未改写”的派生声明无法在 pack 内独立核对；公开 CSV 也无逐文件校验和或行级 source 列。参考答案自身未复述 DOI/许可（依赖 task.md/provenance.md）。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考答案明确写出 8 条局限，并把关键不确定性落到具体证据：批式/痕量条件（接触时间、pH、离子强度、C0、搅拌）未记录；动力学跨材料 C0 不等（PFOA 123.7/123.7/273.1/172.2；PFOS 123.7/123.7/172.1/234.1；GenX 89.31/89.31/70.89/444.9，均已核对）且无独立重复；动力学同C0的H/H-OS对显示OS初始去除更低、48 h终点更高，与阶段1批式（PFOA 0.922→0.701、GenX 0.494→0.194）与阶段2痕量（PFOA 0.922→0.787、GenX 0.528→0.162）方向相反，明确标注为未定而非概括；F4/F4-OS qmax 严重外推（2265.5 与 4103.7 量级 vs 实测 415.7/712.6，已核对）；N2 UiO-66 跨文件 15.42 vs 17.70、F4 pristine 疑似复制列；DVS/N2 无单位不可算 BET；只有 PFOA 等温线；PXRD 无精修且归一化基准不一致；只做描述统计与 Pearson r、不得宣称显著或因果；机制表述限定为与数据一致的相关性解释。 | pack/private/reference.md; pack/stages/3/public/data/n2_uptake_summary.csv; pack/stages/2/public/data/kinetics_timeseries.csv; pack/stages/3/public/data/isotherm_model_params.csv; audit/verify_output.txt |

关键问题：
- [major] pfas_identity.csv 把 PFPA 的全氟碳链长标为 5，但 PFPA（全氟丙酸）为 C3；PFPeA 也为 5，造成链长重复，表内共有 7 个羧酸行（PFBA/PFPA/PFPeA/PFHxA/PFHpA/PFOA/PFNA），与 data_contract.md 与参考答案所称“羧酸 PFBA(C4)→PFNA(C9) 6 个点”矛盾。参考答案的 r（UiO-66 0.907、OS 0.945、F4 0.900、F4-OS 0.884）只能通过未声明的 6 点子集 {PFBA,PFPA,PFHxA,PFHpA,PFOA,PFNA}（丢弃 PFPeA、采用错误标签 PFPA=5）精确复现；按化学正确链长重算 7 点为 0.966/0.937/0.925/0.948，含 PFPeA 的 6 点为 0.945/0.948/0.881/0.928。结论（强正相关、H3 不成立）方向不变，但所报 r 不可按字面方法复现，且作为 H3 判据的数字建立在一个化学错误的公开字段上。（证据：pack/stages/2/public/data/pfas_identity.csv 第3行 PFPA,carboxylate,5；第6行 PFPeA,carboxylate,5；data_contract.md 第20行“羧酸 PFBA(C4)→PFNA(C9) 的 6 个点”；audit/verify_output.txt 183-191 行（6pt/7pt 重算对照）。；建议：把 pfas_identity.csv 的 PFPA 改为 3（全氟丙酸）并保留 PFPeA=5；在 data_contract.md 与参考答案中显式枚举参与 r 的 PFAS 列表与选择规则（建议用 7 个羧酸点或明确剔除 PFPA/PFPeA 之一），按修正后的链长重算并写入 r（0.966/0.937/0.925/0.948），同时保留“方向不变、H3 基本证伪”的结论与 ±0.05 容差说明。）
- [minor] PXRD 8–9.5° 强度区间写作“0.15–0.34”，但 pxrd_peaks.csv 中 UiO-66 calculated 参考谱为 0.494246（8.52°）；0.34 只覆盖实验谱（实验最大 0.341）。参考答案未说明已排除 calculated 参考谱。（证据：pack/stages/3/public/data/pxrd_peaks.csv 第2行 ratio_8_to_7_window=0.494246；第21行 UiO-66-NH2-PFOS ads=0.341472498；audit/verify_output.txt 中 PXRD ratio_8 range=0.1498–0.4942。；建议：在 PXRD 段写明区间只针对实验谱（calculated 参考谱 8.52° 为 0.494），或直接把“0.15–0.34”改为“实验谱 0.15–0.34，calculated 参考谱 0.494”。）
- [minor] 阶段1称“NO2 的 PFOA/GenX、NH2 的 GenX 差值接近其源表 SD”。核对：NO2 PFOA 差值 +0.209 vs SD 0.136/0.152（约 1.4–1.5 倍 SD），NO2 GenX −0.039 vs 0.053/0.114、NH2 GenX +0.062 vs 0.133/0.126 才真正“接近/小于 1×SD”。（证据：pack/stages/1/public/data/batch_removal.csv 第8/11行（NO2 PFOA 0.406/0.615，SD 0.136/0.152）；audit/verify_output.txt 192-198 行。；建议：把 NO2 PFOA 改为“约 1.4–1.5×SD，为同类中最小但非小于 SD”，或仅保留真正接近/小于 1×SD 的 NO2 GenX 与 NH2 GenX。）
- [minor] 公开 CSV 缺逐文件校验和/行级 source 列，pack 内也无 source_data/ 与 evidence/architect_datasets.py，因此 provenance.md 关于“数值未改写、仅 reshape 与清洗”的声明、Zenodo license.id 及 19.8% 文本笔误的原始形态均无法在 pack 内独立核对。（证据：pack/provenance.md 第3–7 行引用 source_data/zenodo_record.json、SHA256SUMS.txt、evidence/architect_datasets.py，但 pack/ 下不含这些文件（ls pack 仅有 acceptance.md、private/、provenance.md、stages/、task.md）。；建议：在 pack 附上原始 xlsx → CSV 的派生清单（每列来源、清洗规则）与 SHA256，或至少在 provenance.md 记录公开 CSV 自身的 sha256 与派生脚本版本，使“数值未改写”可核对。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 各材料 3-PFAS 平均去除 UiO-66 0.691 / UiO-66-OS 0.544 / NO2 0.321 / NO2-OS 0.474 / NH2 0.357 / NH2-OS 0.579 / F4 0.525 / F4-OS 0.733",
      "reference": "0.691/0.544/0.321/0.474/0.357/0.579/0.525/0.733",
      "recomputed": "0.6913/0.5441/0.3209/0.4739/0.3566/0.5791/0.5251/0.7332",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "阶段1 OS−pristine 差值 UiO-66 −0.221/+0.080/−0.300（−0.147）、NO2 +0.209/+0.289/−0.039（+0.153）、NH2 +0.301/+0.305/+0.062（+0.223）、F4 +0.232/+0.176/+0.215（+0.208）",
      "reference": "同上",
      "recomputed": "−0.221/+0.080/−0.300(−0.147)、+0.209/+0.289/−0.039(+0.153)、+0.301/+0.305/+0.062(+0.223)、+0.232/+0.176/+0.215(+0.208)",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "阶段1 UiO-66 PFOA 0.922→0.701、GenX 0.494→0.194、PFOS 0.658→0.738；NO2 GenX 0.175→0.136",
      "reference": "0.922→0.701 / 0.494→0.194 / 0.658→0.738 / 0.175→0.136",
      "recomputed": "0.9216→0.7006 / 0.4941→0.1939 / 0.6582→0.7379 / 0.1745→0.1356",
      "status": "matched",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    },
    {
      "claim": "阶段2 11-PFAS 均值 0.678/0.430/0.293/0.321/0.332/0.463/0.527/0.674",
      "reference": "0.678/0.430/0.293/0.321/0.332/0.463/0.527/0.674",
      "recomputed": "0.6775/0.4303/0.2931/0.3209/0.3320/0.4633/0.5275/0.6745",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "阶段2 OS−pristine 11项均值与变差项数：UiO-66 −0.247(10/11)、NO2 +0.028(6/11)、NH2 +0.131(3/11)、F4 +0.147(0/11)；UiO-66 min 0.158 PFPA / max 0.969 ADONA",
      "reference": "−0.247(10/11)/+0.028(6/11)/+0.131(3/11)/+0.147(0/11)；0.158 PFPA、0.969 ADONA",
      "recomputed": "−0.247(10/11)/+0.028(6/11)/+0.131(3/11)/+0.147(0/11)；min 0.158 PFPA、max 0.969 ADONA",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "具体点值 UiO-66-OS PFHpA 0.878→0.455、PFHxS 0.782→0.364、GenX 0.528→0.162、ADONA 0.969→0.727、PFNA 0.965；NH2-OS PFNA 0.792→0.982、PFOA 0.452→0.881、ADONA 0.293→0.716",
      "reference": "同上",
      "recomputed": "同上，逐值一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/trace_removal.csv"
    },
    {
      "claim": "链长羧酸 Pearson r UiO-66 +0.907、UiO-66-OS +0.945、UiO-66-(F)4 +0.900、UiO-66-(F)4-OS +0.884",
      "reference": "+0.907/+0.945/+0.900/+0.884",
      "recomputed": "仅用 {PFBA,PFPA,PFHxA,PFHpA,PFOA,PFNA} 且 PFPA 记为 5 时 = +0.907/+0.945/+0.900/+0.884；用化学正确 7 点 = +0.966/+0.937/+0.925/+0.948；含 PFPeA 的 6 点 = +0.945/+0.948/+0.881/+0.928",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/trace_removal.csv + pfas_identity.csv"
    },
    {
      "claim": "动力学 3/60/1440/2880 min：H PFOA 0.825/0.839/0.835/0.829；H-OS 0.505/0.746/0.918/0.942；F4 0.332/0.701/0.856/0.884；F4-OS 0.359/0.782/0.940/0.933；PFOS 48 h H 0.710/H-OS 0.979/F4 0.973/F4-OS 0.972；GenX 48 h 0.288/0.449/0.085/0.365",
      "reference": "同上",
      "recomputed": "0.825/0.839/0.835/0.829；0.505/0.746/0.918/0.942；0.332/0.701/0.856/0.884；0.359/0.782/0.940/0.933；PFOS 0.710/0.979/0.973/0.972；GenX 0.288/0.449/0.085/0.365",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv"
    },
    {
      "claim": "C0（µg/L）PFOA 123.7/123.7/273.1/172.2；PFOS 123.7/123.7/172.1/234.1；GenX 89.31/89.31/70.89/444.9",
      "reference": "同上",
      "recomputed": "123.7/123.7/273.1/172.2；123.7/123.7/172.1/234.1；89.31/89.31/70.89/444.9",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_timeseries.csv"
    },
    {
      "claim": "拟二级 R² H 0.952/0.980、H-OS 0.980/0.993、F4 0.862/0.950、F4-OS 0.936/0.927（PFOA/PFOS，无 GenX）",
      "reference": "同上",
      "recomputed": "与 kinetics_psor2.csv 转写值一致，GenX 确实无行",
      "status": "matched",
      "source": "pack/stages/2/public/data/kinetics_psor2.csv"
    },
    {
      "claim": "等温线每材料 18 点（6 水平×3 重复），实测最大 qe UiO-66 618.9、F4 415.7、OS 360.5、F4-OS 712.6；Kd 7934/4427/5763/11984，logKd 3.90/3.65/3.76/4.08",
      "reference": "618.9/415.7/360.5/712.6；7934/4427/5763/11984；3.90/3.65/3.76/4.08",
      "recomputed": "618.9/415.7/360.5/712.6；7933.9/4427.5/5762.9/11983.8；3.899/3.646/3.761/4.079；每材料 18 行",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_pfoa.csv + isotherm_model_params.csv"
    },
    {
      "claim": "Langmuir qmax 线性/非线性 UiO-66 805.3/872.2、F4 661.2/2265.5、OS 438.7/599.2、F4-OS 3631.3/4106.7；R² 线性 F/L 与非线性 F/L 四组数值",
      "reference": "805.3/872.2、661.2/2265.5、438.7/599.2、3631.3/4106.7；R² 0.972/0.986、0.873/0.912、0.838/0.801、0.964/0.951；0.969/0.962、0.821/0.813、0.849/0.835、0.976/0.977",
      "recomputed": "805.3/872.2、661.2/2265.5、438.7/599.2、3631.3/4106.7；0.972/0.986、0.873/0.912、0.838/0.801、0.964/0.951；0.969/0.962、0.821/0.813、0.849/0.835、0.975/0.977（末位 0.9753 vs 0.976，容差内）",
      "status": "matched",
      "source": "pack/stages/3/public/data/isotherm_model_params.csv"
    },
    {
      "claim": "N2 未涂层最大 uptake UiO-66 15.42（另一文件 17.70）、F4 15.42（与 UiO-66 列相同）、NH2 15.18、NO2 10.92；OS 14.91/11.55/8.21/8.37（约 −3% 到 −46%）；PDMS 8.00/7.06/2.21/5.79（约 −47% 到 −85%）；PFAS 负载后 UiO-66 8.09/9.03/2.82、F4 10.12/10.95/9.87",
      "reference": "同上",
      "recomputed": "15.417/17.704、15.417、15.181、10.919；OS 14.915/11.552/8.206/8.369（−3.3%/−25.1%/−45.9%/−23.4%）；PDMS 8.000/7.060/2.211/5.788（−48.1%/−54.2%/−85.4%/−47.0%）；PFAS 8.085/9.028/2.825、10.117/10.955/9.866；F4 pristine 全列与 UiO-66 相同=True",
      "status": "matched",
      "source": "pack/stages/3/public/data/n2_uptake_summary.csv"
    },
    {
      "claim": "DVS 最大 uptake 28.20→24.91(−12%)、16.81→15.69(−7%)、20.79→17.13(−18%)、29.19→18.32(−37%)；PDMS 16.19/12.94/9.09/18.90",
      "reference": "同上",
      "recomputed": "−11.7%/−6.7%/−17.6%/−37.2%；PDMS 16.189/12.944/9.095/18.900",
      "status": "matched",
      "source": "pack/stages/3/public/data/dvs_water_summary.csv"
    },
    {
      "claim": "PXRD 三窗口特征峰均保留，7.3° 归一化 1.0，8.5° 约 0.15–0.34，12° 约 0.016–0.092；PDMS 的 F4/NH2/NO2 在 6.5–8° 最大仅 0.85–0.86",
      "reference": "0.15–0.34 / 0.016–0.092 / 0.85–0.86",
      "recomputed": "实验谱 8–9.5° 为 0.150–0.341（含 UiO-66 calculated 参考谱则为 0.494246）；11–13° 为 0.0158–0.0920；6.5–8° 非 1.0 仅 UiO-66-F4-PDMS 0.8576、NH2-PDMS 0.8525、NO2-PDMS 0.8595",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/pxrd_peaks.csv"
    },
    {
      "claim": "再生 5 循环 PFOA 吸附 Cycle1→5：UiO-66-H 0.190→0.312、F4 0.367→0.537、OS-UiO-66-H 0.230→0.400、OS-UiO-66-F4 0.523→0.688；PFOS 0.55–0.98；GenX 0.09–0.22；再生分数 PFOA 0.75–1.01、PFOS 0.87–1.11、GenX 0.35–0.90",
      "reference": "同上",
      "recomputed": "0.190→0.312、0.367→0.537、0.230→0.400、0.523→0.688；PFOS 吸附 0.549–0.981；GenX 0.093–0.217；再生分数 PFOA 0.747–1.014、PFOS 0.865–1.110、GenX 0.349–0.903",
      "status": "matched",
      "source": "pack/stages/3/public/data/regeneration_cycles.csv"
    },
    {
      "claim": "总回收率 UiO-66-H 0.661/0.755/0.686；UiO-66-H-OS 0.760/0.838/0.676；UiO-66-F4 0.819/0.758/0.752；UiO-66-F4-OS 0.833/0.898/0.745；MeOH-NaCl 总体最优但 F4 单体系 MeOH 略优；MeOH-NaCl 总回收 0.755–0.898",
      "reference": "同上",
      "recomputed": "同值；逐材料最优溶剂 H=MeOH-NaCl 0.755、H-OS=MeOH-NaCl 0.838、F4=MeOH 0.819、F4-OS=MeOH-NaCl 0.898",
      "status": "matched",
      "source": "pack/stages/3/public/data/regeneration_recovery.csv"
    },
    {
      "claim": "阶段1 称 NO2 的 PFOA/GenX、NH2 的 GenX 差值接近源表 SD",
      "reference": "接近 SD",
      "recomputed": "NO2 PFOA +0.209 vs SD 0.136/0.152（约 1.4–1.5×SD）；NO2 GenX −0.039 vs 0.053/0.114；NH2 GenX +0.062 vs 0.133/0.126",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/batch_removal.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "仅能依据 pack/ 内公开 CSV 重算；pack 未包含 source_data/zenodo_record.json、SHA256SUMS.txt 与 evidence/architect_datasets.py，因此无法核对许可字段原始值、原始 xlsx 与公开 CSV 的逐值一致性、以及“数值未改写”的派生声明；无法核对论文正文/SI 中未记录的实验条件（本任务按“未记录”处理，故未作核对）；Pearson r 的复现在于选取哪些 PFAS 点，参考答案未枚举点集，我用 3 种候选点集（错误标签6点、含PFPeA 6点、化学正确7点）逐一对照后判定所报数字仅与第一种一致。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-65251a09fd3e8a4ffcea7dcf596be88d3437f11443dd32d46b9f253de129de1d`
- 科研协作设计专家：`local-2365bdbc58368d6f7da7c527ffa8e6612466f006c311db9d0e446afe44d11c64`
- 证据审计专家：`local-14ff882d30ba789b69b0e3e29ee7ee79c746b698e780c83fbfa7bc4779dca3f9`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
