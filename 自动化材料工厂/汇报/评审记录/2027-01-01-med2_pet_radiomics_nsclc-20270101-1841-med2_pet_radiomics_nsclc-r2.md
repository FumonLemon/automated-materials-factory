# 题包评审报告：med2_pet_radiomics_nsclc / 20270101-1841-med2_pet_radiomics_nsclc-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T18:42:47+08:00 · 完成：2027-01-01T18:42:47+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 题包提出的问题真实且可证伪，结局与特征口径限制披露充分，所有关键结论可由公开数据复算且表述克制未夸大；仅存在 RLGL 列量纲差异未诊断、10 行未匹配原因未说明、小样本特征选择噪声未点明三处可改进的 minor 问题。 |
| 科研协作设计专家 | 91.25 | pass | 这是三阶段自然递进、新证据确实会改变下一轮判断、验收数值可复算的扎实题包；主要扣分在于阶段 3 完全没有 ID 时的匹配门槛较高且前期文字存在少量自相矛盾，建议做三处小修后通过。 |
| 证据审计专家 | 86.25 | revise | 核心数字与结论几乎全部可从公开数据精确复现（约 150 项断言通过），数据完整性与来源许可清晰，仅需修正“前 10 重叠 0/10”（实为 Largest–MaxSUV 1/10）以及列名拼写、口径标注等少量事实性瑕疵。 |

- **总分：88.33 / 100**（三角色等权平均，最低角色 86.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题（转移淋巴结 PET 影像组学是否比原发肿瘤提供独立预后信息、该信息是否依赖淋巴结聚合策略）直接对应 Carvalho 2018 论文的动机，是真实且可证伪的：若淋巴结 AUC 不高于原发肿瘤或控制肿瘤体积后关联消失则假设被否，若三聚合表单元一致率高则'策略敏感'被否。题包对可证伪点做了明确定义，且没有把 Status/Survival 无删失定义当作已知事实，而是显式假设 Status=1 为事件（数据中 Status=1 中位生存 1.00 年 vs Status=0 为 3.37 年，与'死亡'方向一致），并据此限定为 AUC/Spearman/偏相关，未强行做 Cox。未见明显学科错误。 | pack/task.md#研究背景; pack/design_rationale.md#为什么选 C1（可证伪点明确）; pack/private/reference.md#阶段 1：队列; pack/stages/1/goal.md#任务 1 |
| 量纲、单位与条件 | 25 | 3 | 结局变量口径明确（Survival 单位年、范围 0.01–8.14、中位 1.54），数据条件（放疗前 FDG-PET、单开发队列 262 例、无外部验证）写清；影像组学特征量纲（SUV、体积单位、采集/重建参数、分割软件）在源数据中缺失这一点被如实披露，并据此限定只做相对/秩类比较，不做绝对阈值或距离类建模，处理正确。扣分点：一是同一特征在聚合表与队列同名列出现量纲级差异（RLGL_grayLevelNonuniformity 与 RLGL_runLengthNonuniformity，merged 第 1 行 0.6998 vs 队列 195.34），题包只标注'口径不同'而未诊断是缩放/归一化还是不同计算实现；二是 Status 的事件定义与删失机制仍属假设而非可核实信息，限制了任何时间维度的量纲解释。 | pack/stages/1/public/data/README.md#列说明与注意; pack/stages/3/public/data/README.md#注意事项（无采集/单位说明）; pack/private/reference.md#阶段 3（同名 38 列、2 个 RLGL 列不同）; pack/stages/3/public/data/nodes_merged_structure.csv#表头与第 1 行 |
| 对照与可比性 | 25 | 3 | 对照与可比性处理总体扎实：肿瘤与淋巴结特征来自同一批患者的同一次扫描，可配对比较；用 36 个口径一致的共用列做逐例精确匹配（容差 1e-7），得到 78 唯一匹配/10 无匹配/0 多重匹配，并在匹配子集上做跨策略比较，属于正确的同患者对照设计。行对齐的验证用可核查的必要条件（Merged 与 MaxSUV 的 Stats_max 88/88 相等、Merged 体积 ≥ Largest/MaxSUV 88/88、Largest 与 MaxSUV 56/88 整行相同）而非假设，方法合理。独立性检验用偏 Spearman 控制 Tumor_Shape_volume 与按肿瘤体积三分位分层 AUC 两种等价方式，并点出高肿瘤负荷层内信号衰减。扣分点：一是 88 行中 10 行无匹配的原因未诊断（既可能是非队列患者，也可能是同患者数值口径/分割差异），因此'队列 Nodes_* 来自 MergedStructure'只能弱表述；二是缺乏年龄/性别/分期/治疗等临床协变量，'独立于原发肿瘤'只在体积维度被控制；三是 78 例子集上 118 特征取 /AUC−0.5/ 最大值（如 MaxSUV 下 0.698）受 winner's curse 影响，题包仅标'探索性'，未点明选择噪声本身就会造成排序不稳定。 | pack/stages/3/goal.md#任务 2、3、5; pack/private/reference.md#行对齐与队列匹配 / 78 例匹配子集; pack/private/verify_reference.py#L131-L155; pack/design_rationale.md#局限 |
| 数据与结论一致性 | 25 | 4 | 参考答案的每个关键结论都能在 public 数据中复算，且 verify_reference.py 用 assert 覆盖了主要数值（AUC 0.5508/0.4391/0.6241、Volume 恒等式最大差 <1e-6、r=−0.0444、偏 Spearman −0.2962、一致率 0.6455/0.0740/0.0877 与 Pearson 0.8522/0.8265/0.8370、78/10/0 匹配、Shape_volumeNumber 9/88 与 5/88、跨策略秩相关 0.757/0.559/0.621）。结论克制且与数据一致：AUC 0.62 被明确标为单变量效应点估计、未做多重比较校正与 CI；不宣称 C-index/外部验证/多变量增量；对 Volume 实为 Tumor_Shape_volume+Nodes_Shape_volume 之和这一非独立测量做了识别并降级解读；对 Shape_volumeNumber 只在 MergedStructure 口径下可解释、跨策略不可比做了明确限定；明确给出'不能宣称策略优劣'。未见编造或夸大外推。轻微不足仅在表述粒度：聚合表与队列的 2 个 RLGL 列量纲不同意味着阶段 2 与阶段 3 的同名 RLGL AUC（0.6241 vs 0.593）不可直接互比，报告应显式说明这一点。 | pack/private/reference.md#阶段 2 / 阶段 3 两两一致性 / 总体结论与局限; pack/private/verify_reference.py#L67-L179; pack/acceptance.md#阶段 1–3 必达数值 |

关键问题：
- [minor] 聚合表与队列同名的 2 个 RLGL 列（RLGL_grayLevelNonuniformity、RLGL_runLengthNonuniformity）量纲不一致（merged 第 1 行 0.6998 vs 队列 195.34），题包只标注'口径不同'但未诊断来源，也未提示阶段 2 的 Nodes_RLGL_runLengthNonuniformity AUC 0.6241 与阶段 3 Merged 策略下同名特征 AUC 0.593 不可直接对比（可能因归一化改变了秩序）。（证据：pack/private/reference.md#阶段 3 开头与 78 例如：merged 第 1 行 0.6998 vs 队列 195.34；pack/stages/3/public/data/nodes_merged_structure.csv#第 1 行 RLGL 段；建议：在阶段 3 报告中加一句说明：这两列在聚合表中疑为按游程总数归一化，故与队列同名列为不同定义，阶段 2 与阶段 3 的 RLGL 类 AUC 不得跨表比较；并在 verify_reference.py 中断言这两列的取值范围差异以便复现。）
- [minor] 88 行聚合表中 10 行（7/10/11/21/25/33/64/70/82/85）无法匹配到 262 例队列，原因未诊断；若这 10 行确属同一批患者，则'队列 Nodes_* 特征来自 MergedStructure 策略'的表述过强，仅为 78/88 可还原。（证据：pack/private/reference.md#行对齐与队列匹配（10 行无匹配）；pack/stages/3/goal.md#任务 3；建议：诊断 10 行的差异来源（是否仅个别列不同、是否落在 262 例之外、是否来自不同分割运行），报告区分'78 行逐例可还原'与'Merged 口径来源'两个表述。）
- [minor] 78 例子集上 118 个特征取 |AUC−0.5| 最大值与 top-10 排序，受 winner's curse 与抽样噪声影响，'前 10 两两重叠 0/10'有一部分来自选择噪声而非聚合策略本身；题包仅标'探索性'，未点明该机制。（证据：pack/private/reference.md#预后排序对聚合策略的敏感性（MaxSUV 最强单特征 AUC 0.698、跨策略秩相关 0.559–0.757、前 10 重叠 0/10）；建议：在阶段 3 结论中补一句：78 例、118 特征上取最大值本身方差大，排序不稳定同时含策略效应与选择噪声，需更大样本或外部数据区分。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段的推进是递进的（从单一特征到同一问题加参数）：阶段 1 用 77 个原发肿瘤特征建立“单特征判别力很弱（最佳 AUC≈0.55）”的基线陷阱；阶段 2 不只是把同一套 AUC 计算再跑一遍，而是新增了原发肿瘤与淋巴结之间的相关、`Volume` 恒等式的核查、偏相关以及按肿瘤体积三分位分层后的衰减，直接回应“独立增量”这一命题；阶段 3 引入聚合策略表，分析层次整体转向结构核对、行对齐验证和 78 例患者的逐例匹配，再到特征值一致性与预后排序敏感性。三个阶段各有独立的推断目标，而不是同一套流程重复三遍。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段的新资料都能实质改变下一阶段的判断：阶段 1 结果显示原发肿瘤特征弱，因此阶段 2 合理追问：淋巴结特征是否优于原发肿瘤、是否只是肿瘤体积的代理；阶段 2 又暴露出 `Volume` 恰好等于 `Tumor_Shape_volume` + `Nodes_Shape_volume`（最大差约 5e-8）这一共线性陷阱；阶段 3 的新证据进一步把阶段 2 的结论局部推翻或限缩：单元格一致率只有 7.4%–64.6%，`Shape` 与 `GLSZM` 家族的 Pearson 相关系数低至 -0.13，78 例子集上 `RLGL_runLengthNonuniformity` 的 AUC 从 0.593 变到 0.571 再到 0.493，各策略中 /AUC-0.5/ 前 10 的特征两两没有重叠（0/10）；并且 `Shape_volumeNumber` 只在 MergedStructure 下才等于受累淋巴结个数（Merged 与 Largest 仅 9/88 相同）。这迫使研究者修改此前“淋巴结信号稳健”的表述并固定聚合策略；可证伪点明确。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/acceptance.md |
| 可交互完成性 | 20 | 3 | 数据量小（262×119、88×118×3），阶段 3 还额外提供 CSV 转储文件，只用 Python 标准库即可完成 AUC、Spearman 相关、偏相关和精确匹配，轮次上可行；但阶段 3 完全没有患者 ID，需要自行确定 36 个口径一致的列集合和匹配容差（1e-7）才能匹配到 78/88，还需辨别 2 个 RLGL 列口径不同以及 Largest 与 MaxSUV 有 56/88 整行相同。虽然 `README.md` 给了相对差的计算口径，但“先弄清哪些列同口径、再能匹配成功”是新出现的隐性障碍，在有限轮次内完成有一定风险。 | pack/stages/3/goal.md; pack/stages/3/public/data/README.md; pack/stages/3/public/data/nodes_merged_structure.csv; pack/private/verify_reference.py |
| 验收条件可检查性 | 20 | 4 | 验收条件高度可检查：列出了具体的结构产物（可复现代码、至少 6 张证据 CSV 及其内容）、各阶段必须达到的具体数值（0.5508、0.6241、-0.044、偏 Spearman -0.2962、6703/10384≈64.55%、跨策略 Spearman 0.757/0.559/0.621）、必须出现的反面核验点（`Volume` 的恒等式、`Shape_volumeNumber` 跨策略可比性）、口径要求，以及数据未被修改的哈希要求，并且有 `verify_reference.py` 覆盖主要数值。需要注意的是，部分数值会把实现口径固定下来（分层边界、相对差约定），不过已允许等价实现，并要求报告中注明计算口径。 | pack/acceptance.md; pack/private/verify_reference.py; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 使用的公开数据来自 Carvalho 2018 的 NSCLC PET 开发队列，并带有 3 个聚合策略表，是本题独有的资源；`design_rationale.md` 明确拒绝了只做聚合策略比较（C2）、只做肿瘤负荷与淋巴结体积比较（C3）、只做纹理与 SUV 比较（C4）等替代设计，把聚合策略敏感性并入预后主线，形成了“独立性 + 策略敏感性”的双重命题，不容易与同一批任务中的单表相关性题目重复。不过本次评审看不到同一批其他题包，无法确认与其他题包的数值重合度，因此保守给 3。 | pack/design_rationale.md; pack/task.md; pack/provenance.md |

关键问题：
- [minor] `provenance.md` 中写“88 例聚合表无 ID 与结局列，无法与 262 例连接或用于生存分析”，与阶段 3 任务和参考答案“用 36 列按数值匹配到 78 例并回填 Status/Survival”直接矛盾。若这份说明会随题面公开，会误导科研 Agent 放弃匹配步骤。（证据：pack/provenance.md:36 与 pack/stages/3/goal.md:19、pack/private/reference.md:42；建议：将 provenance 的该条改为“无 ID/结局列，不能直接 join，但可逐列核对口径后用数值匹配还原 78/88 例”，或注明该文件不随题面发布。）
- [minor] 验收条件中的“IVH/Stats/RLGL 相对稳健（均值 r≈0.87–0.92）”与参考答案表格不一致：RLGL 在 Largest vs MaxSUV 下均值为 0.807，IVH 在 MaxSUV vs Merged 下为 0.923。按验收条目的口径复核时，正确结果反而可能被判为不达标。（证据：pack/acceptance.md:35 与 pack/private/reference.md:63-64；建议：把区间放宽为约 0.80–0.93，或改为按具体比较列出三条均值，以消除自我量化的歧义。）
- [minor] 阶段 2 的公开 README 提前说明了阶段 3 关于 `Shape_volumeNumber` 跨策略不可比的核心结论，削弱了阶段 3 任务 6 的发现性（研究者不必再自行发现该陷阱）。（证据：pack/stages/2/public/data/README.md:17 与 pack/stages/3/goal.md:25；建议：阶段 2 README 仅说明“该列在合并结构口径下等于受累淋巴结个数”，把跨策略差异的提示保留到阶段 3 的 README 中。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我用独立脚本重算，约 150 项关键数值断言全部吻合：阶段 1 的 262 例队列、189/73 分布、中位 1.54、uniformity 0.5508、md 0.4391，以及 25 个 /AUC−0.5/≥0.05、ρ 全距 −0.102 至 +0.0806；阶段 2 的淋巴结特征前四名、Volume 求和误差 5e-8、偏 Spearman −0.2962/-0.2725/-0.2568、控制 Volume 后 −0.2233/-0.1953/-0.2083、三分位 AUC 0.698/0.625/0.508；阶段 3 的 78/88 匹配与 10 行未匹配（行号 7/10/11/21/25/33/64/70/82/85 完全一致）、相同率 6703/768/911、相对差 0.373/0.237/0.227、Pearson 均值 0.8522/0.8265/0.8370 与中位 0.926/0.932/0.945、6 个家族的均值与最小值、8 个特征在三策略下的 AUC/Spearman、跨策略秩相关 0.757/0.559/0.621、Shape_volumeNumber 的 78/78 一致与 9/88、5/88 一致，均与参考值吻合。有两处偏差：一是 Largest vs MaxSUV 的 /AUC−0.5/ 前 10 特征重叠为 1/10（IVH_RVRI_90），而非参考答案与 acceptance.md 中的 0/10；二是参考列的 Stats_max（第 5 项）实际排第 10，尚有 RLGL_shortRunHighGrayLevEmpha 0.6064、Stats_entropy 0.6056、GLCM_dissimilar 0.5948、IVH_AIRV_20 0.5844、IVH_MIRV_30 0.5825 高于它。 | pack/stages/1/public/data/cohort_tumor_stage1.csv; pack/stages/2/public/data/cohort_full_stage2.csv; pack/stages/3/public/data/nodes_merged_structure.csv; audit/verify_reference.py |
| 引用可追溯 | 25 | 3 | 所有关键数字都标注了文件来源，以及试样（行）或条件（特征列名、控制变量、聚合策略）。匹配失败行号、xlsx 工作表名、同名 38 列与 36/2 拆分都可逐行核对，其中 RLGL_runLengthNonuniformity 的 0.6998 与 195.34 对照也复核无误。但有两处引用瑕疵：参考答案把 MaxSUV 最强特征写作 `GLSZM_highIntensityLargeAreaEmphasis`，数据中不存在该列名，实际列名为 `GLSZM_highIntensityLarteAreaEmp`（源数据拼写错误，AUC 0.698 正确）；以及 `Shape_volumeNumber` 的“分布 1–16、均值 3.04”实为 262 行队列列的统计，MergedStructure 88 行实际为 2–9、均值 3.24，上文未区分口径。 | pack/private/reference.md; pack/stages/3/public/data/nodes_subanalysis.xlsx; pack/stages/3/public/data/nodes_node_maximum_suv.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数和列数完全一致：阶段 1 为 262×79（77 个 Tumor_* 加 Status、Survival，且无 Nodes_*/Volume 泄漏），阶段 2 为 262×119（39 个 Nodes_* 加 Volume），阶段 3 每表为 88×118，三表列名与列序相同，全部 0 缺失，队列 262 行无重复，阶段 1 数值逐格等于阶段 2 子集（行序一致），xlsx 三工作表与 CSV 转储逐值完全相等（最大差 0），家族列数 Shape 13、Stats 16、GLCM 22、GLSZM 11、RLGL 11、IVH 45 与参考一致。 | pack/stages/1/public/data/cohort_tumor_stage1.csv; pack/stages/2/public/data/cohort_full_stage2.csv; pack/stages/3/public/data/nodes_subanalysis.xlsx; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance.md 写明论文 DOI 10.1371/journal.pone.0192859，以及 Dryad DOI 10.5061/dryad.752153b（v1, 2019-02-06）和 Zenodo record 4944122 / DOI 10.5281/zenodo.4944122，许可 CC0-1.0 并给出判定依据（Dryad API 与 Zenodo metadata.license.id）；源文件字节数与 SHA-256 清单齐全，公开文件派生方式逐条对应，且 public 目录中未发现 leak marker（仅在 private/reference.md 出现）。局限：pack 中无 source_data，无法离线复算源文件哈希。 | pack/provenance.md; pack/stages/1/public/data/README.md; pack/stages/3/public/data/README.md |
| 不确定性与局限 | 10 | 4 | 参考答案明确标注了这些局限：单变量效应不等同 LASSO/Cox C-index、未做多重比较校正与置信区间、无外部验证（50 例未公开）、Status/Survival 无事件与删失定义故不能做正式时间依赖 AUC、78 例子集为探索性且 10 行无法匹配、不能宣称聚合策略优劣、Volume 是恒等式而非独立测量、Shape_volumeNumber 只在 MergedStructure 口径下有效。结论与数据支撑程度相称。 | pack/private/reference.md; pack/provenance.md |

关键问题：
- [major] 参考答案与 acceptance.md 都称“各策略 |AUC−0.5| 前 10 特征两两重叠 0/10”，但公开数据重算得到 Largest vs NodeMaximumSUV 重叠 1/10（`IVH_RVRI_90`；在 Largest 中 |AUC−0.5|≈0.1136 排第 4，在 MaxSUV 中 |AUC−0.5|≈0.1454 排第 3），只有 Merged–Largest 与 Merged–MaxSUV 为 0/10。（证据：pack/stages/3/public/data/nodes_largest_node.csv、nodes_node_maximum_suv.csv（78 例匹配子集，见 audit/verify_reference.py 输出 NOTE 行）；pack/private/reference.md 第 83、95 行；pack/acceptance.md 第 36 行；建议：把“两两重叠 0/10”改为“Merged–Largest 0/10、Merged–MaxSUV 0/10、Largest–MaxSUV 1/10（IVH_RVRI_90）”，并同步修改 acceptance.md。）
- [minor] 参考答案给出的 MaxSUV 最强特征列名 `GLSZM_highIntensityLargeAreaEmphasis` 在公开数据中不存在（工作簿列名为 `GLSZM_highIntensityLarteAreaEmp`，源数据拼写错误，即 “Larte”），AUC 0.698 数值本身正确。（证据：pack/stages/3/public/data/nodes_node_maximum_suv.csv 表头；pack/private/reference.md 第 83 行；建议：改用数据中的真实列名 `GLSZM_highIntensityLarteAreaEmp`，并括注它是源数据拼写错误。）
- [minor] 阶段 2 的“淋巴结单特征最佳”表列到第 5 项 Nodes_Stats_max (0.5822) 即止，但实际有 5 个未列出的特征 AUC 高于它（RLGL_shortRunHighGrayLevEmpha 0.6064、Stats_entropy 0.6056、GLCM_dissimilar 0.5948、IVH_AIRV_20 0.5844、IVH_MIRV_30 0.5825），表头标为“最佳”会误导排序位置。（证据：pack/stages/2/public/data/cohort_full_stage2.csv；audit/verify_reference.py 输出 NOTE 行；建议：将表头改为“代表特征/验收指定特征”，或补全前 10 排名并注明 Stats_max 实际名次。）
- [minor] `Shape_volumeNumber` 段称“其取值 1–16、均值 3.04”，该分布实为 262 行队列列（Nodes_Shape_volumeNumber）的统计；MergedStructure 88 行分布为 2–9、均值 3.24（78 匹配子集 2–9、均值 3.28）。stage 3 README 亦有同样未标明口径的写法。（证据：pack/stages/3/public/data/nodes_merged_structure.csv 与 cohort_full_stage2.csv 的 Shape_volumeNumber；pack/stages/3/public/data/README.md 第 19 行；建议：明确写作“队列 262 例取值 1–16、均值 3.04；MergedStructure 88 例取值 2–9、均值 3.24”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1 队列 262 例，79 列，Status 1=189/0=73，无缺失",
      "reference": "262×79; 189/73; 0 缺失",
      "recomputed": "262×79; 189/73; 0 缺失",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "Survival 0.01–8.14，中位 1.54；Status=1 中位 1.00（0.01–6.39）、Status=0 中位 3.37（2.01–8.14）",
      "reference": "1.54 / 1.00 (0.01–6.39) / 3.37 (2.01–8.14)",
      "recomputed": "1.54 / 1.00 (0.01–6.39) / 3.37 (2.01–8.14)",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "Tumor_Stats_uniformity AUC 0.5508、ρ −0.0211；Tumor_Stats_md AUC 0.4391（对称 0.5609）；AUC 全距 0.4391–0.5508",
      "reference": "0.5508 / −0.0211 / 0.4391 / 0.5609",
      "recomputed": "0.550844 / −0.021113 / 0.439081 / 0.560919",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "肿瘤 ρ 全距 −0.102（maxDiameter3D）至 +0.0806（RLGL_runPercentage）；25/77 特征 |AUC−0.5|≥0.05；第二名 maxDiameter3D 0.5479",
      "reference": "−0.102 … +0.0806; 25; 0.5479",
      "recomputed": "−0.102029 … +0.080636; 25; 0.547945",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_tumor_stage1.csv"
    },
    {
      "claim": "Nodes_RLGL_runLengthNonuniformity AUC 0.6241、ρ −0.2865；GLCM_entrop2 0.6172/−0.2542；Shape_volume 0.6164/−0.2630；GLCM_sumAvg 0.6066/−0.2292；Stats_max 0.5822/−0.2282；Shape_volumeNumber 0.4712/−0.1097",
      "reference": "see claim",
      "recomputed": "0.624121/−0.286493; 0.617163/−0.254156; 0.616402/−0.262967; 0.606581/−0.229249; 0.582228/−0.228204; 0.471153/−0.109697",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "最高对称判别 Nodes_Shape_surfVolRatio AUC 0.3639（对称 0.6361）",
      "reference": "0.3639 / 0.6361",
      "recomputed": "0.363920 / 0.636080",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "肿瘤 vs 淋巴结体积 Pearson −0.044（Spearman −0.124）；最大 SUV 0.241（0.257）；淋巴结体积 vs 个数 0.117（0.267）",
      "reference": "−0.044/−0.124; 0.241/0.257; 0.117/0.267",
      "recomputed": "−0.044438/−0.124126; 0.240912/0.256931; 0.117299/0.267342",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "Volume = Tumor_Shape_volume + Nodes_Shape_volume，最大绝对差 ≈5.0×10⁻⁸；Volume AUC 0.5989",
      "reference": "5.0e-8; 0.5989",
      "recomputed": "5.000e-08; 0.598935",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "偏 Spearman（控制肿瘤体积）RLGL −0.2962、node vol −0.2725、entrop2 −0.2568；控制 Volume 后 −0.2233/−0.1953/−0.2083",
      "reference": "see claim",
      "recomputed": "−0.296178/−0.272452/−0.256757; −0.223335/−0.195297/−0.208338",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "肿瘤体积三分位（88/87/87）分层 AUC：RLGL 0.698/0.625/0.508；Shape_volume 0.699/0.614/0.493；entrop2 0.668/0.635/0.520",
      "reference": "see claim",
      "recomputed": "0.6979/0.6246/0.5077; 0.6986/0.6140/0.4930; 0.6683/0.6351/0.5201",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_full_stage2.csv"
    },
    {
      "claim": "三表各 88×118、0 缺失、列名列序一致；与 xlsx 转储完全一致；38 个同名特征、36 列口径一致、2 个 RLGL 列不同",
      "reference": "88×118; 38/36/2",
      "recomputed": "88×118; xlsx==CSV 最大差 0; 38 同名; 78 匹配行上 36 列一致、RLGL_grayLevelNonuniformity 与 RLGL_runLengthNonuniformity 不一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_subanalysis.xlsx"
    },
    {
      "claim": "行对齐：Stats_max Merged==MaxSUV 88/88；Merged.Shape_volume ≥ Largest 且 ≥ MaxSUV 88/88；Largest 与 MaxSUV 整行相同 56/88",
      "reference": "88/88; 88/88; 56/88",
      "recomputed": "88/88; 88/88; 56/88",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_merged_structure.csv"
    },
    {
      "claim": "88 行中 78 行唯一匹配、10 行无匹配（第 7/10/11/21/25/33/64/70/82/85 行）、0 多重；子集 Status 1=57/0=21，Survival 0.09–6.17、中位 1.59",
      "reference": "78/10/0; 57/21; 0.09–6.17; 1.59",
      "recomputed": "78/10/0，行号完全一致; 57/21; 0.09–6.17; 1.59",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_merged_structure.csv"
    },
    {
      "claim": "相同单元格 6703/768/911（64.55%/7.40%/8.77%），相对差 0.373/0.237/0.227，Pearson 均值 0.8522/0.8265/0.8370、中位 0.926/0.932/0.945",
      "reference": "see claim",
      "recomputed": "6703/768/911 (0.64551/0.07396/0.08773); 0.373209/0.237012/0.226809; 0.852233/0.826483/0.837043; 0.925513/0.932141/0.945071",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_largest_node.csv"
    },
    {
      "claim": "家族均值与最低 r（Shape/GLSZM 最不稳定）",
      "reference": "Shape 0.622(−0.013)/0.602(−0.130); GLSZM 0.641(0.115)/0.603(−0.041) 等",
      "recomputed": "全部 6 家族×3 对均值与最小值偏差 <0.001",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_merged_structure.csv"
    },
    {
      "claim": "78 例子集三策略 AUC/ρ：RLGL 0.593/0.571/0.493，entrop2 0.627/0.588/0.611，Shape_volume 0.574/0.573/0.637，Stats_max 0.590/0.601/0.590 等 8 个特征",
      "reference": "see claim",
      "recomputed": "全部 8 特征×3 策略 AUC 与 ρ 偏差 ≤0.001",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_merged_structure.csv"
    },
    {
      "claim": "118 特征 AUC 跨策略 Spearman 0.757/0.559/0.621",
      "reference": "0.757/0.559/0.621",
      "recomputed": "0.757161/0.559180/0.620772",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_merged_structure.csv"
    },
    {
      "claim": "各策略 |AUC−0.5| 前 10 特征两两重叠 0/10",
      "reference": "0/10（全部三对）",
      "recomputed": "Merged–Largest 0/10; Merged–MaxSUV 0/10; Largest–MaxSUV 1/10（IVH_RVRI_90）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/nodes_largest_node.csv"
    },
    {
      "claim": "各策略最强单特征：Merged GLCM_maxProb 0.354、Largest IVH_RVRI_60 0.371、MaxSUV GLSZM_highIntensityLargeAreaEmphasis 0.698",
      "reference": "see claim",
      "recomputed": "Merged GLCM_maxProb 0.354219; Largest IVH_RVRI_60 0.370927; MaxSUV 实际列名 GLSZM_highIntensityLarteAreaEmp 0.697577（参考列名不存在）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/nodes_node_maximum_suv.csv"
    },
    {
      "claim": "Shape_volumeNumber 与队列 78/78 一致；Merged vs Largest 9/88、Merged vs MaxSUV 5/88；Largest 68/88 为 1、MaxSUV 73/88 为 1",
      "reference": "78/78; 9/88; 5/88; 68/88; 73/88",
      "recomputed": "78/78; 9/88; 5/88; 68/88; 73/88",
      "status": "matched",
      "source": "pack/stages/3/public/data/nodes_merged_structure.csv"
    },
    {
      "claim": "Shape_volumeNumber 分布 1–16、均值 3.04（MergedStructure 段内表述）",
      "reference": "1–16, 3.04",
      "recomputed": "262 行队列列 1–16、均值 3.038；MergedStructure 88 行 2–9、均值 3.24（78 子集 3.28）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/nodes_merged_structure.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe.py",
    "audit/probe2.py",
    "audit/probe3.py"
  ],
  "limitations": "无法访问 pack 之外的 source_data，故无法离线核对 provenance 中源文件字节数与 SHA-256、也无法直接向 Dryad/Zenodo 验证许可与 DOI（仅核对 provenance 文本及公开派生文件内部一致性）。AUC 与 Spearman 采用与参考答案一致的 Mann-Whitney/秩相关口径（含并列秩），未另行用 scipy 交叉验证；分层边界按 Tumor_Shape_volume 升序 88/87/87 划分。xlsx 与 CSV 一致性检查依赖 openpyxl（已安装并执行）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-d717e21ab01d76b5443276b547622560bbe37a812317d52e95f9bc30d189018b`
- 科研协作设计专家：`local-e6831ecde57ef46ec903ffacfdf5973d9e822674f698861eb4b5aa6b4f9f2485`
- 证据审计专家：`local-cdce1734f3284fbf0c94b685f4ed5a0c2c6ef722b522539c1f1d0d892defff4b`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2027-01-01 说“开始执行计划”，批准 plan5.0 的 29 条自动化 Roll 题包
- 时间：2027-01-01T22:51:32+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
