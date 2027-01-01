# 题包评审报告：cdzns_cdte_three_knob_losses / 20270101-1916-cdzns_cdte_three_knob_losses-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T19:18:41+08:00 · 完成：2027-01-01T19:18:41+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 75.0 | revise | 题包基于真实数据集、假设可证伪、多数数值（XPS/EQE/XRD/J-V/Eg/比值）可逐条复算且外推克制；但 W per g-Te 基准表与自述口径差 100 倍未标注、cdcl2_um 实为 nm 的单位误标、全程缺退火温度/气氛、以及与 600 s 退火混杂和参考答案少量计数/口径不一致，需修订后再用。 |
| 科研协作设计专家 | 85.0 | pass | 三阶段按电学→光学或组分→深度或晶体学→技术经济自然递进，新增数据（PZN14 的 x≈0.76、体内 S 0.84 at% 加 Rs 8.1）确实两次推翻假设，验收条目可检查且数值已抽样验证与公开 CSV 一致；仅剩 onset 定义与任务编号等补漏级小问题。 |
| 证据审计专家 | 81.25 | revise | 参考答案的阶段 1–3 关键数值与趋势经独立脚本几乎全部精确复现，引用可追溯、局限说明充分，仅需修正 W/gTe 换算口径的 100 倍单位不一致说明及 EQE 不可映射光谱计数（14 vs 15）两处文字问题。 |

- **总分：80.42 / 100**（三角色等权平均，最低角色 75.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：以真实 MOCVD CdTe 数据集检验“CdCl2→Jsc/Rs、30 s 空气退火→Voc/FF、过量 Zn→输运损失”的分项损失假设，并进一步检验“更宽窗口带隙→更高 Jsc”“高 Zn 抑制 S 扩散因而有利”两个推论；题包明确要求列出数据不能回答的问题（工艺变量非单因子），参考答案也确实用 PZN14（x≈0.76、Eg≈3.1 eV、Rs 8.1 Ω·cm²、FF 56.1%、体内 S 最低）否定后者。未发现明显学科错误：Cd1-xZnxS 弯曲公式 b=0.91、Eg(x) 与 XPS Zn/(Zn+Cd) 交叉核对、CdCl2 促进 S 互扩散而 Zn 不随 S 进入 CdTe 体内等判断均与领域常识一致，且对无法区分“窗口层电阻/界面带阶/晶界”作了明确保留。 | pack/task.md#任务目标; pack/stages/2/goal.md#任务3; pack/stages/3/goal.md#任务3; pack/private/reference.md#阶段2-EQE 结论 / 阶段3-结合机制判断 |
| 量纲、单位与条件 | 25 | 2 | 主要器件指标单位正确（V、mA/cm²、mV、%、Ω·cm²、eV、nm、atm），README 还纠正了原表 Rs/Rsh 误写为“W cm2”应为 Ω·cm²，值得肯定。但存在三处真实量纲/条件问题：(1) w_per_gte_benchmark.csv 的表列值与题包自述口径相差 100 倍——按 stage3 README/goal 的“100 mW/cm²、Te=0.5·ρ·t·A、ρ=5.86 g/cm³”复算，8.8%/0.248 cm²/500 nm 应为约 60.1 W/g-Te、First Solar 22.1%/1 cm²/500 nm 应为约 150.9 W/g-Te，表内却为 0.6007 与 1.5085，题包与参考答案均未标注；(2) table1_process.csv 列名 cdcl2_um 取值为 214.8/430.8，按沉积时间比例（359/179≈2.01）与 CdCl2 浸涂常识只能是 nm，参考答案却直接写成 214.8 nm，与公开数据列名矛盾且未说明；(3) 全题包没有任何温度与气氛信息（CdCl2 活化温度、600 s 退火与 30 s “air anneal”的温度/气氛），对 CdTe 工艺研究这是关键条件缺失，参考答案的局限清单也未列入。 | pack/stages/3/public/data/README.md#w_per_gte_benchmark 口径; pack/stages/3/goal.md#新增数据第3条; pack/stages/3/public/data/w_per_gte_benchmark.csv#第5、13行; pack/stages/1/public/data/table1_process.csv#第4-6行 cdcl2_um 列; pack/stages/1/public/data/README.md#table1_process.csv 说明; pack/private/reference.md#Phase 1 第9行（214.8 nm）/ 全局局限 |
| 对照与可比性 | 25 | 3 | 对照结构总体讲清楚了：Reference 为同 PZn（6.0e-5）、同 0.5 µm 的未处理器件；PZN07→PZN14 是唯一仅 PZn 变化的干净对比；Baseline 作 2.25 µm 厚度对照且仅在 Table 2/EQE 出现；XRD 各曲线归一至 CdTe(111)≈554 允许相对比较；XPS 10 s 刻蚀时间偏移与“无溅射率标定、只能比同时间窗相对量”已被明确写出；原始 J-V 样本数（2–3 片）少于 Table 3 mean±SD 的样本数也已声明。仍有三处可比性缺口：(a) table1_process.csv 中 Reference 的 anneal_s=0 而三个处理器件均为 600 s，三段分解把 Reference→PZN06 全部归因于“CdCl2”，未说明 600 s 退火属于 CdCl2 活化步骤还是独立变量；(b) 温度/气氛缺失使“30 s 空气退火”这一对照条件本身不完整；(c) 同一批 PZN14 电池的原始 Jsc（343 d5 19.50、b4 18.39、a4 18.33，均值 18.7）高于 Table 3 的 17.4±0.9，README/参考答案只交代了 PCE 差值，没有交代 Jsc 口径差，而阶段 2 的“PZN14 Jsc 最低”正是用 Table 3 数值推出的。 | pack/stages/1/public/data/table1_process.csv#Reference 行(anneal_s=0) 与 PZN06 行(anneal_s=600); pack/stages/3/public/data/README.md#xps_depth_profiles 10 s 偏移、xrd 归一化; pack/stages/1/public/data/README.md#已知异常第2-4条; pack/stages/1/public/data/jv_curves.csv#343 d5 光照曲线 V≈0 处 J≈-19.50; pack/stages/1/public/data/table3_device_metrics.csv#PZN14 Jsc 17.4 ± 0.9 |
| 数据与结论一致性 | 25 | 3 | 绝大多数数值都可在题包公开数据中逐条复现，未发现编造：XPS 体内 S 均值复算得 PZN06 2.047、PZN07 1.960、PZN14 0.837、Reference 0.000（与 2.05/1.96/0.84/0.00 一致），630/1230/1830 s 三点与 Zn 体内为 0 也逐点吻合；EQE 抽查 201 a3 峰值 79.99%@650 nm、50% onset 845 nm，209 A3 峰值 51.71%@690 nm，343 b3 67.81%@510 nm、CSER 343 b5 76.68%@510 nm 均与参考答案一致；XRD 抽查 Reference 38.168°/3.58、PZN07 38.211°/81.17、PZN06 39.567°/18.39、PZN14 39.524°/12.04、CdTe(111) 23.772°/553.6 全部吻合；J-V 的 Jsc 19.50/0.590 V/FF 58.5%/6.73% 自洽；Eg(x) 网格与 Vegard 值（x=0.764→3.112、0.574→2.840、0.33→2.588）吻合；比值 0.601/0.244=2.46、0.601/1.509=0.40 正确。问题只在少量陈述层面：(1) 把 0.601/0.244/1.509 “W/gTe”当作按所给公式复算的结果，实际按该公式差 100 倍（数值取自原基准表列）；(2) “其余 15 条”与“全局局限 14 条不对应 Table 1/3”自相矛盾，且“Control 209 b3”被同时计入 209 组与未映射清单；(3) 证伪“窗口 Eg 越宽→Jsc 越高”时使用 Table 3 的“PZN14 Jsc 17.4 最低”，但参考答案自己给出的原始最佳电池 343 d5 Jsc 19.50 为所有原始电池中最高，该论点的稳健性被高估。结论层面（超薄 500 nm 路线 Te 利用优势但效率差距大；S 扩散少未带来收益；PZN14 归因输运/串联电阻并保留三种不可区分机制）均有数据支持且外推克制。 | pack/stages/3/public/data/xps_depth_profiles.csv#630–4830 s S2p 列; pack/stages/2/public/data/eqe_spectra.csv#spectrum_index 0/11/22/23; pack/stages/3/public/data/xrd_patterns.csv#38.17°/38.21°/39.57°/39.52° 附近; pack/stages/1/public/data/jv_curves.csv#343 d5、209 b3 光照曲线; pack/stages/2/public/data/eg_model_x_grid.csv#0.575→2.842/0.775→3.129; pack/private/reference.md#第34-36行、第58-61行、第67行 |

关键问题：
- [major] W per g-Te 基准表数值与题包自述口径相差 100 倍，且未被标注：按 README/goal 给出的“100 mW/cm²、Te=0.5·ρ·t·A、ρ=5.86 g/cm³”复算，本合金 8.8%/0.248 cm²/500 nm 应为约 60.1 W/g-Te、First Solar 22.1%/1 cm²/500 nm 应为约 150.9 W/g-Te，表内为 0.600683 与 1.50853。两个比值（2.46、0.40）不受影响，但绝对单位“W/g-Te”与口径表述在该题包的三个验收数值上是量纲不一致的，参考答案还把 0.601/0.244/1.509 表述为按该口径算得。（证据：pack/stages/3/public/data/README.md#w_per_gte_benchmark 口径行；pack/stages/3/goal.md#新增数据第3条；pack/stages/3/public/data/w_per_gte_benchmark.csv#第5、6、13行（0.600683/0.244217/1.50853）；pack/private/reference.md#第58-61行；建议：在 README 与参考答案中注明该列为原工作簿给出的数值（与原表口径一致，较 100 mW/cm² 公式小 10^2，疑为原表按 1 mW/cm² 计算），或直接核对原 xlsx 后统一单位；参考答案改为“读自基准表”，比值照用。）
- [minor] table1_process.csv 的 cdcl2_um 列单位标错：取值 214.8/430.8 按 179 s/359 s 的时间比与 CdCl2 浸涂厚度常识只能是 nm，列名与 README（“原表 CdCl2 (~µm)”）均写 µm；参考答案却写作“179 s CdCl2≈214.8 nm”，与公开数据列名冲突且未作说明。（证据：pack/stages/1/public/data/table1_process.csv#第4-6行 cdcl2_um=214.79999999999998；pack/stages/1/public/data/README.md#table1_process 说明；pack/private/reference.md#第9行；建议：把列名改为 cdcl2_nm（或在 README 与任务提示中明确数值单位是 nm、原表表头为誤标），并在参考答案中说明换算依据（359 s/179 s≈2.01 与 430.8/214.8 一致）。）
- [minor] 全题包没有任何工艺温度或气氛条件：CdCl2 活化温度、600 s 退火与 30 s “air anneal”的温度/气氛均未给出，参考答案的局限清单也未把“温度/气氛未记录”列为数据缺口。对以退火为核心变量的 CdTe 工艺研判，这是条件描述不完整，也使“空气退火效应”与“CdCl2 活化效应”的物理归因缺少必要边界。（证据：pack/stages/1/public/data/table1_process.csv#仅有 cdcl2_s、cdcl2_um、anneal_s、air_anneal_s 列；pack/stages/1/public/data/README.md；pack/private/reference.md#全局局限（未列温度/气氛）；建议：补充论文中固定的活化/退火温度与气氛（或明确写出数据集未记录），并在参考答案“全局局限”中加入一条。）
- [minor] 三段分解中 Reference→PZN06 被整体归因于“CdCl2 活化”，但 table1 显示 Reference 的 anneal_s=0 而所有处理器件均为 600 s；若该 600 s 退火属于 CdCl2 活化步骤应在题包中说明，否则该段是 CdCl2 与 600 s 退火的双变量。（证据：pack/stages/1/public/data/table1_process.csv#Reference 行 vs PZN06/PZN07/PZN14 行；pack/private/reference.md#第21-23行；建议：在 stage1 goal 与参考答案中明确 600 s 退火是 CdCl2 活化配方的一部分（或作为混杂变量列出），并说明 Reference 作为对照同时缺失该退火步骤。）
- [minor] 参考答案内部计数不一致：阶段 2 写“合计 4+1+6+1+1+1+15=29”，同时把“Control 209 b3”列入未映射清单（它被计入 209 组 6 条），而全局局限写“29 条光谱中 14 条不对应 Table 1/3 器件”。按公开标签实际未映射为 15 条（207×3、208×4、211×4、253、348、362、364），两组说法冲突。（证据：pack/stages/2/public/data/eqe_spectra.csv#spectrum_index 4-10、16-19、24-26、28 的 sample_label；pack/private/reference.md#第34行与第67行；建议：统一为 15 条未映射，并把“Control 209 b3”移至 209 组内说明（与 14 vs 15 的计数冲突一并修正）。）
- [minor] 证伪“窗口 Eg 越宽→Jsc 越高”时以“PZN14 Jsc 17.4 为四器件最低”为前提，但这只对 Table 3 汇总口径成立；参考答案自身给出的原始最佳电池 343 d5 的 Jsc 为 19.50（三片原始均值约 18.7），高于 PZN06/PZN07 的原始最佳 Jsc，因此该论点在原始曲线口径下并不成立，需注明其依赖 Table 3 汇总值。（证据：pack/stages/1/public/data/table3_device_metrics.csv#PZN14 Jsc 17.4 ± 0.9；pack/stages/1/public/data/jv_curves.csv#343 d5 V≈0 处 J≈-19.50；pack/private/reference.md#第19行与第36行；建议：在阶段 2 结论句补一句口径限定（“按 Table 3 汇总值”），并说明原始最佳电池的 Jsc 差异使该证据强度下降，主证据仍为 Rs/FF。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段各自推进一层物理证据，并非给同一问题换参数：阶段 1 用 Table 1/3 与原始 J-V 做三段工艺分项拆解（电学损失归属）；阶段 2 新增 Zn 浸出、Eg 模型、29 条 EQE 与 XPS 窗口成分，把讨论从电学指标推到合金组分与光学带隙，并提出“窗口带隙更宽→Jsc 更高”的可证伪假设；阶段 3 再新增 XPS 深度剖面、XRD 与 W/gTe 基准，把问题推进到体内互扩散/晶体学与 Te 利用的技术经济决策。三段依赖关系明确：阶段 3 任务 3 直接以阶段 1 的 Rs 8.1、FF 56.1 对比阶段 2 的 x≈0.76 与阶段 3 的体内 S 0.84 形成机制判断；阶段 3 任务 4 的 W/gTe 决策又依赖阶段 1 的 8.83% 与 0.5 µm 厚度。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/3/public/data/README.md |
| 新证据能改变下一步 | 25 | 3 | 新证据确实能迫使研究者纠偏：阶段 2 的 eg_workbook_summary.csv 在 Table 2 缺 PZN14 的情况下给出 x≈0.764、窗口 Eg 3.05–3.11 eV，按光学预期应得最高 Jsc，但阶段 1 实测 Jsc 17.4 为最低，构成真正的证伪点；阶段 3 的 XPS 深度显示 PZN14 体内 S 最低（0.84 at%，约 PZN07 的 0.43）却 Rs 8.1、FF 56.1%，于是“高 Zn 抑制 S 互扩散因此有利”被推翻，机制被迫转向输运/串联电阻，同时 XRD 38.2° 强峰仅在 PZN07 出现这一新线索会引出下一问。扣分点在于题目把结论方向半显式地写进任务：阶段 2 任务 3 直接点名要判断“该假设是否被证伪”，阶段 3 任务 2 直接问“38.2° 强特征是否仅 PZN07 出现”，削弱了研究者自行发现反例的空间。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/2/public/data/eg_workbook_summary.csv; pack/stages/3/public/data/xps_depth_profiles.csv; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 所有数据都是纯 CSV，计算量（J-V 功率象限取极值、Voc 线性插值、Eg(x) 网格内插、29 条 EQE 分组取峰与 onset、XPS 600–5000 s 八点均值、XRD 3702 点峰值搜索、W/gTe 比值）用一份 Python 脚本即可在有限轮次内完成，验收所需交付物（report.md、evidence/ CSV、analysis.py）也已在 task.md 与各阶段 goal 中定义清楚。风险点在于单轮内要处理的工作面偏宽，且有两处需要自行判断并说明（EQE 标签映射到 201/209/370/343 的策略、50%-of-max onset 的定义），若轮次预算紧容易遗漏证据表；好在阶段数据与字段均有 README 说明，异常点（Table 2 缺 PZN14、EQE 标签混杂、采样时间 10 s 偏移）已提前披露。 | pack/task.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 4 | 验收条件逐条对应可检查产物：report.md 必引用的 11 个 CSV 点名到文件名；evidence/ 要求阶段 1 复算汇总 CSV、阶段 2 浸出与 Eg/EQE 汇总 CSV、阶段 3 XPS 深度 S 与 XRD 峰位 CSV 以及仅依赖公开 CSV 的可复现代码；数值条目给到具体数字与容差（η 2.74/7.08/8.83/6.09、Rs 10.5/3.0/3.0/8.1、x=0.24→2.52 eV、体内 S 0.00/2.05/1.96/0.84、W/gTe 0.601/0.244/1.509 及 2.46 与 0.40 比值）；还要求写明 PCE=/V·J/max/100 mW cm⁻²×100 与取值/插值方法、列局限清单、注明 Zenodo 265506 与 CC-BY-4.0。抽样核对数据侧可复现：pack/stages/3/public/data/xps_depth_profiles.csv 中 PZN06 的 630/1230/1830/2430/3030/3630/4230/4830 s 八点均值确为 2.05 at%；w_per_gte_benchmark.csv 给出 0.600683/0.244217/1.50853，0.601/0.244=2.46、0.601/1.509=0.40 与验收一致，未发现参考答案与验收条件矛盾。 | pack/acceptance.md; pack/stages/3/public/data/w_per_gte_benchmark.csv; pack/stages/3/public/data/xps_depth_profiles.csv; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 题目围绕特定数据集（0.5 µm MOCVD CdTe/Cd1-xZnxS）的三个工艺旋钮与三类损失项，跨三种数据模态（J-V/汇总表→EQE/XPS 成分→XPS 深度/XRD/Te 归一化功率），并附带 W/gTe 技术经济判断与多个“数据不能支持什么”的反例点，结构性难度来自数据缺口与混杂设计，与单纯换厚度/换掺杂的重复题明显不同。扣分原因仅是无法在同一评审工作区对比同批其他题包，故按保守判断给 3；仅从题包本身看，未见可被参数化替换掉的通用模板部分。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md; pack/acceptance.md |

关键问题：
- [minor] acceptance.md 对 50%-of-max onset 给出固定数值（201 组 845 nm、370 c4 835 nm、209 组 825 nm、343 组 810–815 nm），但未定义取值方法；reference 指出改用线性插值会整体高 +3–5 nm，仍得只按硬阈值判分会误杀定义不同的正确复算。（证据：pack/acceptance.md 第 9 条；pack/private/reference.md 第 34 行括号说明；建议：在 pack/stages/2/goal.md 或 stages/2/public/data/README.md 写明 onset 定义（最后一个 EQE ≥ 峰值 50% 的 5 nm 网格点，或线性插值），或在 acceptance 中改为容差区间（如 ±5 nm）并接受两种口径。）
- [minor] 阶段 1 goal 的任务编号重复为“2.”、缺少“1.”，属编号疏漏，不影响可完成性但会让研究者以为漏了一步。（证据：pack/stages/1/goal.md 第 10–11 行（两行均以 “2.” 开头）；建议：把第一项改为 “1.”，其余顺延。）
- [minor] 多处验收数值的取法仍留歧义，例如“PZN06/201 组峰值约 79–80%”依赖标签分组规则，“343 组蓝移（810–815 nm）”仅对应 2 条光谱，“600–5000 s 体内 S 平均”对 Reference 实际落在 620–4820 s 八点，若复算用 600–5000 s 严格不等号截取会得到同一结果，但 PZN14 的八点窗口包含 1230 s 的 0.00 值，对均值敏感。（证据：pack/acceptance.md 第 9、11 条；pack/stages/3/public/data/xps_depth_profiles.csv；pack/private/reference.md 第 43–45 行；建议：在 acceptance 中显式写出“取刻蚀时间在 [600,5000] s 内的全部点并报告 n”，并对 Reference 说明用其自身 620/1220/…/4820 s 八点。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 阶段 1/2/3 绝大多数关键数值均由独立脚本精确复现：Table 3 四器件全部指标、8 个光照电池的 Jsc/Voc/PCE/FF、raw best 与 Table 3 差值（+0.29 abs/+4.1%、+0.64 abs/+10.5%）、Table 2 浸出、Eg(x) 内插点、XPS 窗口 x、EQE 29 条光谱峰值与 50% onset、XPS 深度体内 S 均值与 630/1230/1830 s 点值、XRD 峰位/强度、W/gTe 比值（2.46/0.40/2.51）均对得上。但参考答案给出的 W per g-Te 换算基准“Te=0.5·ρ·V（ρ=5.86 g/cm³）、100 mW/cm²”按独立计算得 8.8%/500 nm/0.248 cm² 为 60.1 W/g，而表中/参考答案为 0.601，差 100 倍（2250 nm 行同理 24.4 vs 0.244）；参考答案照抄了原工作簿列值却未指出其与所述公式不自洽。 | audit/verify_reference.py; audit/integrity.py; pack/stages/1/public/data/table3_device_metrics.csv; pack/stages/1/public/data/jv_curves.csv; pack/stages/2/public/data/eqe_spectra.csv; pack/stages/3/public/data/xps_depth_profiles.csv; pack/stages/3/public/data/xrd_patterns.csv; pack/stages/3/public/data/w_per_gte_benchmark.csv |
| 引用可追溯 | 25 | 3 | 每个关键数值都能定位到具体 CSV 列、行与条件（器件/电池标签/刻蚀时间窗口/2θ 区间），Table 3 字符串、Table 1 工艺参数、EQE 光谱按 index+label 分组均已核对。存在小瑕疵：EQE 不可映射光谱数在正文写 15 条、全局局限写 14 条，且正文 15 条的标签列举中包含了实际归入 209 映射组（index 20）的“Control 209 b3”，分组枚举自相矛盾。 | pack/private/reference.md:34; pack/private/reference.md:67; pack/stages/2/public/data/eqe_spectra.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 3 | 行数/点数核对一致：jv_curves.csv 1300 行、13 块（8 光照+5 暗态）每块 100 点；eqe_spectra.csv 4089 行 = 29 光谱×141 点无空值；xrd_patterns.csv 14808 行 = 4×3702 无重复、步长 0.0054°；xps 深层 Reference/PZN06/PZN07 29 点、PZN14 31 点（16230 s），空值仅在 Cl2p/C1s 不影响 S/Zn 结论；Eg 网格 41 点与公式最大偏差 5e-4 eV。参考答案对缺测（Table 2 无 PZN14、PZN14 空白点 S=0）、时间偏移、归一化、原始曲线样本数均如实说明。扣分点：W/gTe 的“100 mW/cm² 口径”与 provenance README 一致但物理上与该表数值差 100 倍（表值对应约 1 mW/cm² 入射功率，README 的“W/m²=1（即 100 mW/cm²）”本身错误），参考答案未标记此单位不一致。 | pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; pack/stages/3/public/data/w_per_gte_benchmark.csv; audit/integrity.py; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance.md 明确给出数据集 DOI 10.5281/zenodo.265506、论文 DOI 10.1016/j.matchemphys.2017.01.067、CC-BY-4.0 许可、Zenodo related_identifiers 绑定关系、逐文件派生映射与未纳入项的说明；参考答案也注明 W/gTe 为文献/换算基准而非独立实测。唯一可挑的是 W/gTe 口径说明的物理单位表述不准（已在 data_integrity 记分）。 | pack/provenance.md; pack/task.md:3 |
| 不确定性与局限 | 10 | 4 | 参考答案在阶段 1/2/3 与全局局限中系统列出：PZN 与退火混杂、无重复对照、raw/Table 差异无法归因、Table 2 缺 PZN14 且 x 来自 XPS 口径不同、EQE 映射不全与标签混杂、EQE Eg 与 hc/λ 差 0.02–0.03 eV、XPS 无溅射率标定与 10 s 偏移、XRD 仅 20–40° 归一化单峰不能指认物相、W/gTe 含假想行；并明确说明“窗口电阻 vs 界面带阶 vs 晶界”不可区分、单一窗口光学解释被证伪而输运损失相容，未过度声称结论。 | pack/private/reference.md:25; pack/private/reference.md:36; pack/private/reference.md:37; pack/private/reference.md:51; pack/private/reference.md:64-72 |

关键问题：
- [major] W per g-Te 口径自相矛盾：参考答案与 README 声称按 ρ=5.86 g/cm³、Te=0.5·ρ·V、100 mW/cm² 计算，但用该口径复算 8.8%/0.248 cm²/500 nm 得 60.07 W/g、16.1%/2250 nm 得 24.44 W/g，而 CSV/参考答案为 0.601 与 0.244（恰差 100 倍，表值对应约 1 mW/cm² 入射功率）；参考答案未注明该不一致。（证据：audit/verify_reference.py W per gTe 段：reported 0.600683 vs recomputed 242.21（以 W/cm² 计）/60.07（以 100 mW/cm² 口径正确换算）；pack/stages/3/public/data/w_per_gte_benchmark.csv；pack/stages/3/public/data/README.md；建议：在参考答案 W/gTe 说明处注明：基准表列值仅按原工作簿照录，按 100 mW/cm² 与 ρ=5.86 g/cm³ 独立复算会高 100 倍（表值实际对应 1 mW/cm² 入射功率），因此只用表内比值（2.46、0.40、2.51）与相对排序，不引用绝对 W/gTe；并在 README 修正单位表述。）
- [minor] EQE 不可映射光谱数量与标签列举不一致：正文写“其余 15 条（...及 Control 209 b3）”，但 Control 209 b3（index 20）实际被计入 209/Reference 映射组 6 条之一；全局局限又写“14 条不对应 Table 1/3 器件”，同一事实出现 15 与 14 两个数。（证据：pack/private/reference.md:34 与 :67；audit/verify_reference.py EQE 段实际分组：映射组 6=index 11–14,20,21，不可映射=index 4–10,16–19,24–26,28 共 15 条；建议：统一为“不可映射 15 条（207/208/211/253/348/362/364）”，去掉 Control 209 b3；若按“排除标签矛盾块”口径计 14 条则明确说明哪条被剔除，并同步全局局限。）
- [minor] XRD 38.2° 强峰与其余器件强度比写作“4–22 倍”，实测 81.2/18.4=4.4、81.2/3.6=22.7，范围端点略有取整偏差。（证据：pack/private/reference.md:51；audit/verify_reference.py XRD 段 PZN07 81.17、PZN06 18.39、Reference 3.58、PZN14 12.04；建议：改为“约 4.4–23 倍”或直接给出比值。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "Table 3 四器件 best/mean η、Jsc、Voc、FF、Rs、Rsh（Reference 2.74/2.6±0.2/11.0/483/47.9/10.5/218；PZN06 7.08/6.8±0.5/19.4/584/60.1/3.0/515；PZN07 8.83/8.3±0.5/18.4/644/69.8/3.0/658；PZN14 6.09/5.8±0.3/17.4/591/56.1/8.1/474）",
      "reference": "同 Table 3 字符串",
      "recomputed": "逐字匹配",
      "status": "matched",
      "source": "pack/stages/1/public/data/table3_device_metrics.csv"
    },
    {
      "claim": "原始 J-V 各电池 Jsc/Voc/PCE/FF（209 b3 11.88/0.489/2.74/47.3；201 b4 19.78/0.589/7.37/63.3；370 c4 19.51/0.649/8.83/69.7；343 a4 18.33/0.597/6.09/55.7；343 d5 19.50/0.590/6.73/58.5 等全部 8 片）",
      "reference": "见 reference.md:15-19",
      "recomputed": "8 片全部一致（PZN06 均值 7.20、PZN14 均值 6.34、PZN07 均值 8.79）",
      "status": "matched",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    },
    {
      "claim": "PZN06 raw best 7.37 比 Table 3 best 7.08 高 0.29 abs/+4.1%；PZN14 raw best 6.73 比 6.09 高 0.64 abs/+10.5%；Reference/PZN07 精确一致",
      "reference": "+4.1%、+10.5%",
      "recomputed": "0.29/7.08=4.10%，0.64/6.09=10.51%；Reference 2.74、PZN07 8.83 一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    },
    {
      "claim": "Table 2 浸出：Baseline 0.70→0.63(0.07)；PZN06 0.60→0.24(0.36)；PZN07 0.70→0.33(0.37)；无 Reference/PZN14",
      "reference": "同左",
      "recomputed": "逐行一致，无 Reference/PZN14 行",
      "status": "matched",
      "source": "pack/stages/2/public/data/table2_zn_leaching.csv"
    },
    {
      "claim": "Eg(x) 内插：x=0.63→2.914、0.24→2.523、0.33→2.588、0.574→2.841、0.764→3.111、0–1 端点 2.42/3.54、0.625→2.907、0.65→2.941",
      "reference": "同左",
      "recomputed": "2.9138/2.5226/2.5882/2.8408/3.1114/2.42/3.54/2.9070/2.9410（网格 41 点，与公式最大偏差 5e-4 eV）",
      "status": "matched",
      "source": "pack/stages/2/public/data/eg_model_x_grid.csv"
    },
    {
      "claim": "XPS 窗口 Zn/(Zn+Cd)：Reference 0.576、PZN06 0.229、PZN07 0.326、PZN14 0.762，与工作簿 x（0.574/0.235/0.333/0.764）在 ~0.01 内一致",
      "reference": "0.576/0.229/0.326/0.762",
      "recomputed": "0.5764/0.2286/0.3261/0.7618；工作簿 x 与 Zn/(Zn+Cd) 逐行复现，偏差 ≤0.007",
      "status": "matched",
      "source": "pack/stages/2/public/data/xps_window_composition.csv, eg_workbook_summary.csv"
    },
    {
      "claim": "Eg 工作簿 EQE 边 Eg 比 hc/λ 高 0.02–0.03 eV（410→3.024 vs 3.05；475→2.610 vs 2.63；500→2.480 vs 2.50；440→2.818 vs 2.84；430→2.883 vs 2.91）",
      "reference": "同左",
      "recomputed": "3.024/2.610/2.480/2.818/2.883，偏差 0.026/0.020/0.020/0.022/0.027",
      "status": "matched",
      "source": "pack/stages/2/public/data/eg_workbook_summary.csv"
    },
    {
      "claim": "EQE 29 条×141 点；201 组（4 条）峰值 79.2–80.0% @650–690、onset 845；370 c4 76.7%@535、835；209 组 46.9–52.2%@570–695、825；Baseline 96 a1 86.6%@510、840；343 b3 67.8%@510、810；CSER 343 b5 76.7%@510、815",
      "reference": "同左",
      "recomputed": "29 条、每条 141 点、无空值；全部峰值/onset 一致（207/208 等 15 条不可映射）",
      "status": "matched",
      "source": "pack/stages/2/public/data/eqe_spectra.csv"
    },
    {
      "claim": "不可映射 EQE 光谱：正文 15 条（含 Control 209 b3），全局局限 14 条",
      "reference": "15（正文）/14（局限）",
      "recomputed": "实际不可映射 15 条（index 4–10,16–19,24–26,28）；Control 209 b3 属已计入的 209 组 6 条（index 20）",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/eqe_spectra.csv"
    },
    {
      "claim": "XPS 深度表面 S：Reference 1.02/0/0；PZN06 0.79/1.25/1.70/1.46；PZN07 0.81/1.05/1.34/1.22；PZN14 0.38/0.43/0.64/0.61；630/1230/1830 s 点值 1.90/1.39/1.78、2.20/1.57/1.31、1.30/0.00/0.65",
      "reference": "同左",
      "recomputed": "1.023/0/0；0.785/1.25/1.70/1.464；0.809/1.046/1.34/1.22；0.384/0.435/0.639/0.612；1.897/1.391/1.775、2.2/1.57/1.31、1.296/0/0.653",
      "status": "matched",
      "source": "pack/stages/3/public/data/xps_depth_profiles.csv"
    },
    {
      "claim": "600–5000 s 体内 S 平均（n=8）：Reference 0.00、PZN06 2.05、PZN07 1.96、PZN14 0.84，PZN14≈PZN07 的 0.43；体内 Zn 全为 0",
      "reference": "0.00/2.05/1.96/0.84，0.43",
      "recomputed": "n=8 各器件；0.000/2.047/1.960/0.837；0.837/1.960=0.427；体内 Zn2p3 集合均为 {'0'}；PZN14 最深 16230 s",
      "status": "matched",
      "source": "pack/stages/3/public/data/xps_depth_profiles.csv"
    },
    {
      "claim": "XRD：CdTe(111) 23.77/23.81/23.80/23.82°（峰高归一 554）；36–40° 最强峰 Reference 38.17°/3.6、PZN06 39.57°/18.4、PZN07 38.21°/81.2、PZN14 39.52°/12.0",
      "reference": "同左",
      "recomputed": "23.77/23.81/23.80/23.82，I=553.6；38.17/3.58、39.57/18.39、38.21/81.17、39.52/12.04；每器件 3702 点、2θ 20.0001–39.9997、步长 0.0054、无重复",
      "status": "matched",
      "source": "pack/stages/3/public/data/xrd_patterns.csv"
    },
    {
      "claim": "W/gTe 表值 0.601（8.8%/0.248 cm²/500 nm）、0.244（16.1%/2250 nm）、1.509（22.1%/500 nm）；比值 2.46、0.40、2.51",
      "reference": "0.601/0.244/1.509，2.46/0.40/2.51",
      "recomputed": "CSV 列值 0.600683/0.244217/1.50853，比值 2.4596/0.3982/2.5114",
      "status": "matched",
      "source": "pack/stages/3/public/data/w_per_gte_benchmark.csv"
    },
    {
      "claim": "W/gTe 按 ρ=5.86 g/cm³、Te=0.5·ρ·V、100 mW/cm² 计算",
      "reference": "0.601（8.8%/0.248/500 nm）",
      "recomputed": "60.07 W/g（同一口径）；表值 0.601 相当于 1 mW/cm² 入射功率，差 100 倍；2250 nm 行 24.44 vs 0.244 同理",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/w_per_gte_benchmark.csv, pack/stages/3/public/data/README.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/integrity.py"
  ],
  "limitations": "仅从 pack 内派生的公开 CSV 复算，未接触原始 xlsx/Zenodo 档案，无法核验提取过程本身（如 jv 块标签映射、xlsx sheet 解析）；EQE 50% onset 仅按“最后一个 ≥50% 峰值的 5 nm 网格点”核验，未核验参考答案声称的线性插值会统一高 3–5 nm；W/gTe 只复核表值与比值及所述口径的可复算性，未考证原工作簿作者的真实单位假设；未评审任何 submission 报告，只评审参考答案本身。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-4cb8533291c3303c6fc659b9eee639b88996d6cf2789365774a0243cd6406de0`
- 科研协作设计专家：`local-c65eb797f90eb6f955c725c5dbc7cdf90dd7ba5f7887b9ec26938542696f6777`
- 证据审计专家：`local-2c3e108a80e61a6cd80c6a9553e58c7fcc9f9f6877a4f58379ae93fd7e68e02f`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
