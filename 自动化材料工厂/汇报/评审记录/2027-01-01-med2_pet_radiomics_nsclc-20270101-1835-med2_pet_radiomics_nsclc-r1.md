# 题包评审报告：med2_pet_radiomics_nsclc / 20270101-1835-med2_pet_radiomics_nsclc-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T18:37:56+08:00 · 完成：2027-01-01T18:37:56+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 62.5 | revise | 主分析数值多数可复算，但阶段3“88例无法连接262例、无法检验策略对预后排序”的核心局限不成立，且Shape_volumeNumber被误释为患者级淋巴结个数，需修订验收与参考答案。 |
| 科研协作设计专家 | 85.0 | pass | 三阶段递进清晰、新数据可改变判断且标准库可复算，交付物与数值验收具体；只需补明阶段 3 相对差的计算口径等小问题。 |
| 证据审计专家 | 92.5 | pass | 独立复算 104 项检查，103 项吻合（含全部关键数值、行数、恒等式、偏相关、分层 AUC、一致率与家族相关），仅阶段 3 一个辅助相对差 0.227→0.223 的小偏差，来源与许可清晰，局限声明充分。 |

- **总分：80.0 / 100**（三角色等权平均，最低角色 62.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 问题来自真实公开发表的研究，具备可证伪判据：若淋巴结AUC不高于原发肿瘤，或控制肿瘤体积后关联消失，则假设被削弱。但题包中的“独立于原发肿瘤”实际只控制Tumor_Shape_volume，未控制原发肿瘤纹理或多变量模型；参考答案也承认无法复现Cox。此外，Shape_volumeNumber被解释为“受累淋巴结个数”与数据不符，见critical_issues。总体方向成立，无致命科学错误。 | pack/task.md#研究背景与三阶段; pack/stages/2/goal.md#任务3; pack/private/reference.md#阶段2与总体结论 |
| 量纲、单位与条件 | 25 | 3 | Survival明确为年，AUC和Spearman无量纲；体积恒等式与相关分析不受单位影响，因此主要结论对单位不敏感。但README未给出volume和SUV的单位、PET采集、重建、分割参数及软件版本；题包仅注明“放疗前”，缺少摄取时间、重建协议等条件，限制了绝对体积解释和跨研究泛化。 | pack/stages/1/public/data/README.md#列说明与注意; pack/stages/2/public/data/README.md#列说明与注意; pack/task.md#研究背景 |
| 对照与可比性 | 25 | 2 | 阶段2按肿瘤体积做偏相关和三分位分层，对照口径明确。但阶段3三张表没有ID，把同一行逐单元格比较默认成同一患者，题包未说明或验证这一配对假设。更关键的是：同一患者的Shape_volumeNumber在三种策略下不一致。例如，Stats_max=7.027832508对应的患者在三张表中分别取2、4、4，Stats_max=8.245697021对应的患者分别取4、1、1，说明该特征并非患者级“受累淋巴结个数”，跨策略不可比。 | pack/stages/3/public/data/nodes_merged_structure.csv#第1-2行数据; pack/stages/3/public/data/nodes_largest_node.csv#第1-2行数据; pack/stages/3/public/data/nodes_node_maximum_suv.csv#第1-2行数据; pack/stages/2/public/data/cohort_full_stage2.csv#第1行数据; pack/stages/3/goal.md#任务1-2 |
| 数据与结论一致性 | 25 | 2 | 阶段1和阶段2的主要AUC、偏相关以及Volume=Tumor+Nodes恒等式都能由verify_reference.py复算，数值大体有支持。但阶段3的核心结论“88例无ID，不能与262例连接”和“无法直接检验策略对预后排序的影响”被数据推翻：MergedStructure表第1行数据与cohort_full_stage2.csv第1行数据在Shape_volume=16.72064776、Shape_volumeNumber=2、Stats_max=7.027832508上完全一致；MergedStructure表第2行数据与cohort_full_stage2.csv第3行数据在9.703947362、4、8.245697021上完全一致。因此可以按共享特征给88例赋结局，并直接比较三策略的AUC/Spearman。另外，“明显高于”（Δ≈0.073）未给置信区间或DeLong检验，措辞偏强。 | pack/private/reference.md#阶段3; pack/acceptance.md#阶段3必达数值(c); pack/stages/3/public/data/nodes_merged_structure.csv#第1-2行数据; pack/stages/2/public/data/cohort_full_stage2.csv#第1、3行数据 |

关键问题：
- [blocker] 参考答案与验收条件声称“88例聚合表无ID、无法与262例连接、无法检验策略对预后排序的影响”，但共享特征存在精确匹配：MergedStructure表第1行数据与cohort_full_stage2.csv第1行数据（Shape_volume=16.72064776、Shape_volumeNumber=2、Stats_max=7.027832508）一致；MergedStructure表第2行数据与cohort_full_stage2.csv第3行数据（Shape_volume=9.703947362、Shape_volumeNumber=4、Stats_max=8.245697021）一致。这表明262队列的Nodes_*特征就是MergedStructure策略，可据此给88例匹配Status/Survival，并直接比较LargestNode、NodeMaximumSUV和MergedStructure三策略的预后判别能力。因此，阶段3的“无法检验”和acceptance的3(c)不成立。（证据：pack/stages/3/public/data/nodes_merged_structure.csv#第1-2行数据；pack/stages/2/public/data/cohort_full_stage2.csv#第1、3行数据；pack/private/reference.md#阶段3；pack/acceptance.md#阶段3必达数值(c)；建议：用38个同名的淋巴结特征（或Merged表与262队列的共享特征）做确定性匹配，为88例赋Status/Survival；在88例中重算三策略的AUC/Spearman（必要时加偏相关），报告策略对预后排序的影响；据此修改acceptance 3(c)和reference的阶段3结论。）
- [major] Shape_volumeNumber被定义为“受累淋巴结个数”，但同一患者的该特征值随聚合策略变化：Stats_max=7.027832508的患者在MergedStructure、LargestNode、NodeMaximumSUV下分别为2、4、4；Stats_max=8.245697021的患者分别为4、1、1。若它是患者级淋巴结数目，应跨策略一致；因此它更可能是随ROI或聚合方式变化的分量数或其他形态量。该解释错误会影响“淋巴结数目无判别力（AUC≈0.4712）”和“体积与个数r≈0.117”的表述。（证据：pack/stages/3/public/data/nodes_merged_structure.csv#第1-2行数据；pack/stages/3/public/data/nodes_largest_node.csv#第1-2行数据；pack/stages/3/public/data/nodes_node_maximum_suv.csv#第1-2行数据；pack/stages/2/public/data/README.md#列说明；建议：核对原始定义（论文或IBSI）；按真实定义改名并解释，撤回“受累淋巴结个数”的患者级解释；不得跨聚合策略比较该特征，或只在同一策略内解释。）
- [major] 阶段3三表按行逐单元格比较时，默认同一行对应同一患者；但题包没有ID，也未检验这一配对假设。上述精确Stats_max匹配支持前两行对齐，但不足以证明全部88行对齐。若存在行错位，相同率64.55%/7.40%/8.77%及Pearson均值会失真。（证据：pack/stages/3/goal.md#任务1-2；pack/stages/3/public/data/README.md#表说明；pack/stages/3/public/data/nodes_*.csv；建议：用Merged表与262队列的匹配结果重构患者键，或用跨策略不变的患者级量验证三表行对应；报告对齐验证结果，以及错位敏感性分析。）
- [minor] PET采集条件不完整：缺volume/SUV单位、摄取时间、重建、分割参数和软件版本；仅写“放疗前”。虽然秩相关与无量纲比例不受单位影响，但绝对体积解释和跨研究泛化不足。（证据：pack/task.md#研究背景；pack/stages/1/public/data/README.md#列说明；pack/stages/2/public/data/README.md#列说明；建议：在README中补充原数据报告的体积/SUV单位与PET采集、分割参数；若源数据未提供，明确标注为不可得限制，并避免对绝对体积做临床解读。）
- [minor] 对77个肿瘤特征和39个淋巴结特征做单变量扫描时未做多重比较校正，也未给AUC差异置信区间或DeLong检验；因此“淋巴结最佳AUC明显高于肿瘤最佳”偏强。（证据：pack/private/reference.md#阶段2；pack/acceptance.md#阶段2必达数值；建议：补充最佳特征AUC的bootstrap置信区间及配对DeLong检验，或明确说明该比较为探索性、未校正；把“明显高于”改为“点估计较高，证据弱”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段的分析对象与问题各不相同：阶段 1 扫描原发肿瘤 77 个特征的单变量判别表现，先建立接近随机、可作为基线的结果；阶段 2 加入 39 个淋巴结特征，并把问题从“有无信号”推进到“是否独立于原发肿瘤负荷”，需要计算偏相关并做分层；阶段 3 转为分析聚合策略对特征值的影响，并要求回头看阶段 2 的结论是否成立，同时要求给出综合判断。各阶段问题不重复，也没有更换参数后重跑同一分析；只有阶段 1 只包含单变量扫描，略显单薄，但它是后续对“独立性”论证的必要基线。 | pack/stages/1/goal.md（77 个 Tumor_* 的 AUC/Spearman 与上限判断）; pack/stages/2/goal.md（39 个 Nodes_*、Volume 核查、偏相关与肿瘤体积三分位分层 AUC）; pack/stages/3/goal.md（三表两两一致性与家族比较，回扣“聚合策略敏感性对结论与后续建模有何约束”） |
| 新证据能改变下一步 | 25 | 3 | 阶段 2 的新增数据确实会改变答案：如果只看阶段 1，会认为原发肿瘤单变量区分力不足（最佳 AUC≈0.55），加入淋巴结特征后出现 AUC≈0.62 的信号；同时 `Volume` 被查出是肿瘤体积与淋巴结体积之和（`Volume` = `Tumor_Shape_volume` + `Nodes_Shape_volume`，参考值最大差约 5e-8），这会直接影响建模口径。阶段 3 的三表逐单元格一致率只有 7.4%–64.6%，且 Shape/GLSZM 相关接近零或为负，这会迫使研究者补充“必须固定聚合策略”，并追问“聚合策略是否改变生存关联”。但这份表没有 ID，也没有结局，因此这部分新证据在数据层面无法闭环回预后主线，它只能约束结论与后续数据需求，无法改变主终点上的数值判断。 | pack/stages/2/goal.md 任务 2–3（Volume 关系核查、控制肿瘤体积后的偏 Spearman）; pack/stages/3/goal.md 任务 1、4（88 行无 ID 无结局，无法重算不同策略的生存关联）; pack/acceptance.md 阶段 3 (c)（“因 88 例表无结局无法直接检验策略对预后排序的影响”） |
| 可交互完成性 | 20 | 4 | 只需标准库即可完成：AUC、秩相关、偏 Spearman、Pearson 以及逐单元格一致率都可以用少量代码实现；阶段 3 的 xlsx 已经提供内容一致的无损 CSV 转储，因此不需要 openpyxl；也不需要外部数据或网络。交付物为 6–7 张证据 CSV、一个脚本和分阶段报告，三轮内可以完成。验收要求的数值都有明确可复算的参考实现作为校验。 | pack/private/verify_reference.py（约 120 行标准库代码覆盖主要数值断言）; pack/stages/3/public/data/README.md（3 表已提供 CSV 转储避免 xlsx 依赖）; pack/provenance.md 阶段公开数据与派生表 |
| 验收条件可检查性 | 20 | 3 | 验收条件大多可以检查：包含清单化的结构产物（至少 6 张证据 CSV，并逐张说明其内容），还包含阶段 1、阶段 2、阶段 3 的具体数值、来源文件、口径要求和文本结论要求（必须明确写出弱效应、独立性、聚合策略约束与不可宣称的范围）；数据未被修改也可用哈希核对。不足在于阶段 3 的“非相同单元格平均相对差 ≈0.37/0.24/0.23”依赖未公开定义的口径（参考采用“逐特征先取 /a−b//max(/a/,/b/) 均值再对特征取均值”），如果用其他分母计算，结果会得到不同数值，而验收仍要求数值一致；此外“IVH/Stats/RLGL 均值 r≈0.87–0.92”与参考表中 RLGL 的 0.807 略有出入，“至少 6 张证据 CSV”实际列出了 7 项。 | pack/acceptance.md 阶段 3 必达数值第 3 条（相对差 0.37/0.24/0.23，口径须注明）; pack/private/reference.md 阶段 3 表注（相对差定义为 /a−b//max(/a/,/b/) 逐特征均值）; pack/private/reference.md 家族表（RLGL Largest vs MaxSUV 均值 0.807） |
| 题目区分度 | 15 | 3 | 题面同时围绕“淋巴结影像组学的预后增量”和“聚合策略敏感性”两个问题展开，包含 Volume 恒等式、偏相关、分层衰减和无 ID/结局导致的数据结构限制，与常见的单表 AUC/建模题区别明显。design_rationale 还说明，同批候选 C2（纯聚合比较）、C3（肿瘤负荷 vs 淋巴结体积）和 C4（纹理 vs SUV）都被并入本题的不同阶段，因此降低了同批重复的风险；由于我无法查看同批其他题包，只能依据题包自述，因此给 3 分。 | pack/design_rationale.md“放弃了什么”（C2/C3/C4 的归并与区分说明）; pack/task.md 三阶段（数据递进释放）; pack/stages/3/goal.md 任务 4（综合判断与限制） |

关键问题：
- [minor] 验收要求的“非相同单元格平均相对差 ≈0.37/0.24/0.23”所依赖的计算口径只在私有参考中定义，公开题面与 acceptance 未给出，按其他分母口径复算会得到不同数值。（证据：pack/acceptance.md 阶段 3 必达数值第 3 条；pack/private/reference.md 阶段 3 表注；建议：在 stages/3/goal.md 或 acceptance.md 中写明相对差定义（逐特征 mean(|a−b|/max(|a|,|b|)) 后再对特征取均值），或改为给出区间并允许等价口径。）
- [minor] 阶段 3 聚合表缺少患者 ID 与结局，新证据无法反映到“策略是否改变预后排序”的主结论上，协作链条在最后一环只能停留在定性与数据需求层面。（证据：pack/stages/3/goal.md 任务 1、4；pack/acceptance.md 阶段 3 (c)；建议：题包中的验收已如实要求写明该无法检验项，建议在 task.md 中明确说明这是刻意设置的“可判定限制”终点，以免评审误判为设计缺口。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我用独立脚本 audit/verify_reference.py 从公开数据重算了 104 项检查，其中 103 项在 4 位小数内一致：阶段 1 队列与 AUC/Spearman 全距、阶段 2 全部 AUC/Spearman、Volume 恒等式（最大绝对差 5.0e-8）、相关系数、偏 Spearman、三分位分层 AUC，以及阶段 3 一致率（6703/768/911）、特征 Pearson 均值/中位数与按家族的均值/最小值全部复现。唯一不一致的是阶段 3 的“MaxSUV vs Merged 非相同单元格平均相对差”：参考答案写 0.227（acceptance 写 ≈0.23），但按它为该项声明的计算公式（先对每个特征取 /a−b//max(/a/,/b/) 的均值，再对特征取均值）重算得到 0.2230（我逐项排查了 5 种替代公式，也没有一种得到 0.227），偏差 −0.004（1.8%），不影响任何结论，也不影响“一致性低”的判断。 | pack/stages/1/public/data/cohort_tumor_stage1.csv; pack/stages/2/public/data/cohort_full_stage2.csv; pack/stages/3/public/data/nodes_largest_node.csv; pack/stages/3/public/data/nodes_node_maximum_suv.csv; pack/stages/3/public/data/nodes_merged_structure.csv; audit/verify_reference.py; audit/check_reldiff.py |
| 引用可追溯 | 25 | 4 | 每个关键数字都指向具体阶段文件与具名列（如 Tumor_Stats_uniformity、Nodes_RLGL_runLengthNonuniformity、Nodes_Shape_surfVolRatio、Volume、Stats_suvpeak），我逐一在对应列上复算吻合。阶段 2 的 39 个 Nodes_* 去前缀列名与聚合表的 118 列比对，确认有 38 列交集、缺 Stats_peak、聚合表独有 80 列，与参考答案表述完全一致。三表两两比较项、按家族的 Pearson 均值/最低值均能按列定位复算。 | pack/private/reference.md; pack/stages/1/public/data/cohort_tumor_stage1.csv; pack/stages/2/public/data/cohort_full_stage2.csv; pack/stages/3/public/data/nodes_largest_node.csv; audit/verify_reference.py; audit/check_secondary.py |
| 数据完整性 | 20 | 4 | 实测尺寸与 provenance 一致：stage1 262×79、stage2 262×119、三表各 88×118；缺失单元格数 0、重复行 0、列名唯一。stage2 与 stage1 在 79 个共享列上逐行逐例完全一致（262/262），因此错行风险已排除。xlsx 三张工作表与 3 个 CSV 转储逐单元格零差异。stage2 CSV 的 SHA-256 = 87b105f2…63d 与 provenance 记录的 Radiomics.PET.features.csv 哈希一致，xlsx SHA-256 = ead6d2b8…297 与记录一致，证实源文件未改动。阶段 2 与 stage1 的列顺序不同（stage2 为 Status, Survival, Nodes_*, Volume, Tumor_*），但仍按病例对齐、无影响。 | pack/provenance.md; pack/stages/3/public/data/nodes_subanalysis.xlsx; audit/verify_reference.py; audit/check_headers.py |
| 来源与许可 | 15 | 4 | provenance 明确了论文、DOI、Dryad DOI、Zenodo DOI、数据版本、Dryad v1 版本日期、许可 CC0-1.0（Dryad 与 Zenodo 双记录），并给出 SHA-256 清单与去标识化说明；这些满足许可要求。当前只读题包副本中不含 source_data/ 与 zenodo_record.json，因此三份上游文件的哈希无法从该副本直接重算；不过 stage2 全量拷贝与 xlsx 的哈希已实测与记录一致，构成较强间接证据。 | pack/provenance.md; pack/stages/2/public/data/cohort_full_stage2.csv; pack/stages/3/public/data/nodes_subanalysis.xlsx |
| 不确定性与局限 | 10 | 4 | 参考答案明确而且反复标注了数据不足与不可宣称的分析：仅有开发队列、无外部验证；Status/Survival 无事件/删失定义，只能按 Status=1 假设；AUC≈0.62 仅为单变量效应，不等同于论文的多变量 C-index；未复现 LASSO/Cox；88 例聚合表无 ID 无结局，无法检验“聚合策略改变预后排序”，并明确列为下一步数据需求；还指出了高肿瘤体积三分位层内信号衰减至接近随机以及 Volume 是两者之和这一共线陷阱。上述判断均由重算数据支持。 | pack/private/reference.md; pack/stages/2/public/data/cohort_full_stage2.csv; pack/stages/3/public/data/nodes_node_maximum_suv.csv; audit/verify_reference.py |

关键问题：
- [minor] 阶段 3“NodeMaximumSUV vs MergedStructure 非相同单元格平均相对差”写为 0.227（acceptance.md 写 ≈0.23），按参考答案自己声明的口径重算为 0.2230。LargestNode vs MaxSUV (0.3732→0.373) 与 LargestNode vs Merged (0.2370→0.237) 均吻合。（证据：audit/verify_reference.py 输出：NodeMaximumSUV vs MergedStructure mean rel diff = 0.2230；audit/check_reldiff.py 枚举 5 种替代公式（pooled 0.2205、含相同单元格 0.2012、均值分母 0.2965 等）均非 0.227；pack/private/reference.md:45 与 pack/acceptance.md:32。；建议：将 reference.md 该格改为 0.223（acceptance 的 ≈0.23 可保留为三位有效数字近似，或改为 ≈0.22），并确保下游报告引用 0.223。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "stage1 262 行 × 79 列，77 个 Tumor_* 特征",
      "reference": "262×79, 77 特征",
      "recomputed": "262×79, 77 特征",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "Status 1=189、0=73；Survival 中位 1.54（0.01–8.14）",
      "reference": "189/73, 1.54, 0.01–8.14",
      "recomputed": "189/73, 1.5400, min 0.01 max 8.14",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "分层中位 Status=1 为 1.00（0.01–6.39），Status=0 为 3.37（2.01–8.14）",
      "reference": "1.00 / 3.37",
      "recomputed": "1.0000 / 3.3700",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "Tumor_Stats_uniformity AUC 0.5508、Spearman −0.0211 为最佳直接判别",
      "reference": "0.5508 / −0.0211",
      "recomputed": "0.5508 / −0.0211",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "Tumor_Stats_md AUC 0.4391（对称 0.5609）为最佳对称判别",
      "reference": "0.4391 / 0.5609",
      "recomputed": "0.4391 / 0.5609",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "肿瘤特征 AUC 全距约 0.4391–0.5508，Spearman −0.102 至 +0.0806",
      "reference": "0.4391–0.5508, −0.102–0.0806",
      "recomputed": "0.4391–0.5508, −0.1020–0.0806",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "25 个特征 |AUC−0.5|≥0.05；直接 AUC 第二名 Tumor_Shape_maxDiameter3D 0.5479（ρ=−0.102）",
      "reference": "25; 0.5479 / −0.102",
      "recomputed": "25; 0.5479 / −0.1020",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "stage2 262 行 × 119 列，39 个 Nodes_*",
      "reference": "262×119, 39",
      "recomputed": "262×119, 39",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "Nodes_RLGL_runLengthNonuniformity AUC 0.6241 / ρ −0.2865",
      "reference": "0.6241 / −0.2865",
      "recomputed": "0.6241 / −0.2865",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "Nodes_GLCM_entrop2 0.6172 / −0.2542；Nodes_Shape_volume 0.6164 / −0.2630；Nodes_GLCM_sumAvg 0.6066 / −0.2292；Nodes_Stats_max 0.5822 / −0.2282；Nodes_Shape_volumeNumber 0.4712 / −0.1097；Volume 0.5989 / −0.2210",
      "reference": "见表",
      "recomputed": "0.6172/−0.2542, 0.6164/−0.2630, 0.6066/−0.2292, 0.5822/−0.2282, 0.4712/−0.1097, 0.5989/−0.2210",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "Nodes_Shape_surfVolRatio AUC 0.3639（对称 0.6361）为最高对称判别",
      "reference": "0.3639 / 0.6361",
      "recomputed": "0.3639 / 0.6361",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "Volume = Tumor_Shape_volume + Nodes_Shape_volume，最大绝对差 ≈5e-8",
      "reference": "5e-8",
      "recomputed": "5.000e-08",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "肿瘤 vs 淋巴结体积 Pearson −0.044 / Spearman −0.124；最大 SUV 0.241 / 0.257；淋巴结体积 vs 个数 0.117 / 0.267",
      "reference": "−0.044/−0.124, 0.241/0.257, 0.117/0.267",
      "recomputed": "−0.0444/−0.1241, 0.2409/0.2569, 0.1173/0.2673",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "偏 Spearman（控制肿瘤体积）：RLGL −0.2962、体积 −0.2725、entrop2 −0.2568",
      "reference": "−0.2962 / −0.2725 / −0.2568",
      "recomputed": "−0.2962 / −0.2725 / −0.2568",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "偏 Spearman（控制 Volume）：−0.2233 / −0.1953 / −0.2083",
      "reference": "−0.2233 / −0.1953 / −0.2083",
      "recomputed": "−0.2233 / −0.1953 / −0.2083",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "按肿瘤体积三分位分层 AUC（88/87/87）：RLGL 0.698/0.625/0.508；体积 0.699/0.614/0.493；entrop2 0.668/0.635/0.520",
      "reference": "见 reference.md",
      "recomputed": "0.6979/0.6246/0.5077; 0.6986/0.6140/0.4930; 0.6683/0.6351/0.5201",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "三表各 88 行 × 118 列、0 缺失、列名一致、无 ID/结局",
      "reference": "88×118×3, 0 缺失",
      "recomputed": "88×118×3, missing=0, headers identical, 无 Status/Survival/ID 列",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_*.csv"
    },
    {
      "claim": "xlsx 与 3 个 CSV 转储完全一致",
      "reference": "无损转储",
      "recomputed": "cell diffs=0, 表头一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_subanalysis.xlsx"
    },
    {
      "claim": "38 列与 stage2 Nodes_* 去前缀同名；缺 Stats_peak；聚合表独有 80 列",
      "reference": "38 / 缺 Stats_peak / 80",
      "recomputed": "38 / 缺 Stats_peak（聚合表有 Stats_suvpeak）/ 80",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_largest_node.csv"
    },
    {
      "claim": "相同率 Largest vs MaxSUV 6703/10384 = 64.55%；Largest vs Merged 768 = 7.40%；MaxSUV vs Merged 911 = 8.77%",
      "reference": "64.55% / 7.40% / 8.77%",
      "recomputed": "64.55% / 7.40% / 8.77%",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_*.csv"
    },
    {
      "claim": "特征 Pearson 均值/中位数 = 0.8522/0.926、0.8265/0.932、0.8370/0.945",
      "reference": "0.8522/0.926, 0.8265/0.932, 0.8370/0.945",
      "recomputed": "0.8522/0.9255, 0.8265/0.9321, 0.8370/0.9451",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_*.csv"
    },
    {
      "claim": "非相同单元格平均相对差 0.373 / 0.237 / 0.227",
      "reference": "0.373 / 0.237 / 0.227",
      "recomputed": "0.3732 / 0.2370 / 0.2230",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/nodes_*.csv"
    },
    {
      "claim": "家族 Pearson 均值与最低值（Shape 0.622(−0.013)/0.602(−0.130)、GLSZM 0.641(0.115)/0.603(−0.041) 等全部 36 项）",
      "reference": "见表 0.53–0.58 行",
      "recomputed": "全部 36 项在 ±0.002 内一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_*.csv"
    },
    {
      "claim": "provenance 源文件哈希（stage2 CSV = 87b105f2…63d，xlsx = ead6d2b8…297）",
      "reference": "87b105f29070… / ead6d2b8cd6b…",
      "recomputed": "87b105f29070f1651b6f60d4ea064a1edd3f230e457c51176f358e0d783c663d / ead6d2b8cd6bcb9ccbaffe16b412b1da21bb415428b3ef02660e8afa7c5ac297",
      "status": "matched",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_reldiff.py",
    "audit/check_secondary.py",
    "audit/check_headers.py",
    "audit/check_rho_name.py"
  ],
  "limitations": "审计仅基于只读题包内公开数据，无法联网核验 Dryad/Zenodo 记录、DOI、CC0 许可与 zenodo_record.json 内容，也无法访问 source_data/ 原始三文件（仅能通过 stage2 全量拷贝与 xlsx 的 SHA-256 与 provenance 记录一致间接确认）；因此上游来源与许可的陈述为文档层面一致，未做外部独立确认。偏相关/分层 AUC 的具体实现口径（如控制变量选择、三分位切分边界）按参考答案声明复现，允许等价实现存在小幅差异。"
}
```

## Blockers

- [domain_expert] 参考答案与验收条件声称“88例聚合表无ID、无法与262例连接、无法检验策略对预后排序的影响”，但共享特征存在精确匹配：MergedStructure表第1行数据与cohort_full_stage2.csv第1行数据（Shape_volume=16.72064776、Shape_volumeNumber=2、Stats_max=7.027832508）一致；MergedStructure表第2行数据与cohort_full_stage2.csv第3行数据（Shape_volume=9.703947362、Shape_volumeNumber=4、Stats_max=8.245697021）一致。这表明262队列的Nodes_*特征就是MergedStructure策略，可据此给88例匹配Status/Survival，并直接比较LargestNode、NodeMaximumSUV和MergedStructure三策略的预后判别能力。因此，阶段3的“无法检验”和acceptance的3(c)不成立。（pack/stages/3/public/data/nodes_merged_structure.csv#第1-2行数据；pack/stages/2/public/data/cohort_full_stage2.csv#第1、3行数据；pack/private/reference.md#阶段3；pack/acceptance.md#阶段3必达数值(c)）

## 评审会话

- 学科专家：`local-b0f1387b23a2d8c53a1facdf4eb2ed02c2ec26deecf80163ff14865f62e153e2`
- 科研协作设计专家：`local-2c18acb621c42577e29155f3d9a68e40b3cccd24c03a9248b929ee9207803a87`
- 证据审计专家：`local-14583f4311b124a70b5960514af4a90ca02139f3ff44dbf8d6fce43c71c3ea25`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
