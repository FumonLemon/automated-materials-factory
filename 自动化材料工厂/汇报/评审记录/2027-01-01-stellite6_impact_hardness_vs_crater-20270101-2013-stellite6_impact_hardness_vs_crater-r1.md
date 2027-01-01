# 题包评审报告：stellite6_impact_hardness_vs_crater / 20270101-2013-stellite6_impact_hardness_vs_crater-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T20:15:18+08:00 · 完成：2027-01-01T20:15:18+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 62.5 | revise | 题包问题真实、数据可复算、单位总体清楚，但 Stage1 的 17.5 mm“层深”与 1–2 mm 层厚矛盾，且核心否定结论把低于 5.55% 噪声的 3% 效应误当成可检验的反证；需修正剖面解释并把结论改为“不可分辨/数据不足”。 |
| 科研协作设计专家 | 90.0 | pass | 三阶段从硬度预注册预测到反证、再到几何与层厚机制解释，递进自然且新证据能改变下一步判断；验收数值具体可查、可行性高，仅有数据累积可见性与个别分析口径未固定的轻微问题，建议小修后使用。 |
| 证据审计专家 | 86.25 | pass | 我用独立脚本从 8 个公开 CSV 复算，参考答案的阶段 1–3 全部关键数值、拟合参数、比值、行数、冲突检测与局限都逐位吻合，只有 5 处次要的表述或口径瑕疵（抛物面比值方向相反、400 N 比值区间上界、EDS 子集均值未说明、行号起点、h/R 非单调未说明），没有编造，也没有无法复现的数值。 |

- **总分：79.58 / 100**（三角色等权平均，最低角色 62.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 问题本身真实且可证伪：以 bead/overlap 初始 HV1 差 3.05% 检验 V∝1/H 的 1.0315 预测，并明确写出“单一控制量”假设；但该硬度对比仅约 3%，低于题包自己给出的 5.55% 体积 CV，实验对该假设的检验功效不足，且把“不可分辨”进一步说成“硬度不是主控量”超出了假设检验范围。 | pack/task.md#背景; pack/stages/1/goal.md#3; pack/private/reference.md#阶段1; pack/stages/2/public/data/crater_volume_replicates.csv |
| 量纲、单位与条件 | 25 | 3 | 单位基本一致且正确：HV1、N、冲击次数、mm³、µm、wt% 均明确，Stage3 用 (π/2)R²h 与体积互检也做了 µm³→mm³ 换算；但重复冲击只给载荷和次数，缺冲头直径/材料、冲击速度或落高、表面制备与温度，条件不足以完全定义冲击能量；Stage1 又把 0.5–17.5 mm 的剖面称为 1–2 mm 层的“层深”，条件描述自相矛盾。 | pack/task.md#背景; pack/stages/1/public/data/data_contract.md#L7; pack/stages/2/public/data/data_contract.md#L11-L14; pack/stages/3/public/data/data_contract.md#L13-L16 |
| 对照与可比性 | 25 | 2 | bead/overlap 硬度是同一试样 A/B 位置的配对测量，这点可比较；但体积侧每个条件仅 1 个样品，平均坑体积的压痕数未记录，Fig.6 重复样 CV 5.55% 且与 Fig.12 同点差 18–22%，说明批间/试样间偏差大于 3% 硬度效应；基体牌号 X12Cr13 与 S355 冲突且无基体硬度，Stage1 的 17.5 mm 剖面若按层深理解则大部分穿过基体，不能与 EDS 的 0.986/1.720 mm 层厚同时成立。 | pack/stages/1/public/data/data_contract.md#L12; pack/stages/2/public/data/crater_volume_replicates.csv; pack/private/reference.md#L54; pack/stages/3/public/data/eds_profile.csv; pack/provenance.md#已知数据问题 |
| 数据与结论一致性 | 25 | 2 | 数值大多可由 CSV 复算（斜率 −1.11、配对差、幂律 b、几何比值等），但核心推论有夸大：预测效应仅 3.15%，低于作者自己的 5.55% CV；按 3.15% 均值加 5.55% 噪声，比值低于 1 的比例约 28%，观测 7/30 完全在噪声范围内，且 23/30 >1 与预测方向一致，不能据此断言“硬度排序不能预测”或“硬度不是主控量”，更准确的结论是当前精度下不可分辨；此外 17.5 mm 层深剖面的“梯度弱”也没有层内数据支持。 | pack/private/reference.md#L10; pack/private/reference.md#L54; pack/private/reference.md#L88; pack/stages/2/public/data/crater_volume_vs_impacts.csv; pack/stages/1/public/data/hardness_layer_profile.csv |

关键问题：
- [major] 核心否定结论建立在低于噪声的 3% 效应上：预测 V(overlap)/V(bead)=1.0315（+3.15%），重复性 CV=5.55%，批间差 18–22%；7/30 反向与 3% 效应加噪声的预期一致（约 8–10/30），23/30 同向反而支持预测方向。因此数据只能支持“不可分辨”，不能支持“硬度排序不能预测/不是主控量”。（证据：pack/private/reference.md#L10,L54,L88; pack/stages/2/public/data/crater_volume_replicates.csv; pack/stages/2/public/data/crater_volume_vs_impacts.csv；建议：把结论改为“当前精度不足以检验 3% 的硬度效应”，报告比值均值/CI 与功效；不要用符号翻转或 mean |ratio−1| 作为否定证据；若保留“主控量”表述，需说明只针对 355–367 HV 的窄范围。）
- [major] Stage1 将 0.5–17.5 mm、35 点的硬度序列当作 1–2 mm 硬面层的“层深”剖面；Stage3 EDS 给出 overlap 约 0.986 mm、bead 约 1.720 mm，按层深理解则约 91% 的点已在基体，线性斜率和“层内梯度弱”不可解释。（证据：pack/task.md#L7; pack/stages/1/public/data/data_contract.md#L7; pack/stages/1/public/data/hardness_layer_profile.csv; pack/stages/3/public/data/eds_profile.csv; pack/private/reference.md#L77-L79；建议：核对 Fig.5 的距离定义：若为横向/表面剖面则改称并改写 Stage1 结论；若为深度剖面则只分析 0–层厚区间，标出界面，补基体硬度，不能把跨层/基体回归当作层内梯度。）
- [minor] 重复冲击条件不完整：仅有载荷和次数，缺冲头几何/材料、冲击速度或落高、表面制备和温度；因此“钢更载荷敏感”只能作为该装置下的表观比较，不能外推为材料本征载荷敏感性。（证据：pack/task.md#L9; pack/stages/2/public/data/data_contract.md#L11-L14; pack/private/reference.md#L58；建议：在题面和局限中明确这些条件缺失，或补充原始实验参数；将载荷敏感性表述限定为同一装置/同一冲头条件下的表观结果。）
- [minor] Stage1 目标定义配对差为 overlap−bead，但参考答案报告 +10.15/+12.23 并同时说 overlap 更低，实际符号是 bead−overlap；方向和 t 值符号不一致。（证据：pack/stages/1/goal.md#L10; pack/private/reference.md#L8,L17-L18; pack/acceptance.md#L8；建议：统一为 overlap−bead（报告 −10.15/−12.23）或明确改写为 bead−overlap，并同步 t 值符号与相对差定义。）
- [minor] Stage3 对 IVR~V 和 IVR~h/R 做 log-log 拟合，但 IVR、V、h/R 都是随冲击次数 N 变化的序列，彼此相关可能来自共同的 N 趋势而非材料律；且 IVR 定义未给。（证据：pack/stages/3/public/data/steel_shape_ivr.csv; pack/private/reference.md#L82-L86; pack/stages/3/public/data/data_contract.md#L16；建议：把它明确降级为随 N 的描述性共变，不要称幂律关系；若需检验 IVR 与 V 的关系，应控制 N 或给出 IVR 定义/公式。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段递进关系清晰：阶段 1 只分析硬度并预先登记一个单变量预测 V(overlap)/V(bead)=1.0315；阶段 2 用坑体积、重复性和数据一致性检验该预测，结论是硬度排序不能预测坑体积；阶段 3 再引入坑深、坑半径、EDS 层厚和 IVR，把“为什么体积曲线不同、600 N/250k 为什么反超”从硬度问题推进到形状指数和图层结构问题，并排除基体暴露这一替代解释。各阶段问题不同，不是同一问题只更换参数重复。 | pack/stages/1/goal.md（预注册 V∝1/H 与唯一数值）; pack/stages/2/goal.md（复核预测、幂律、重复性、Fig.9/Fig.12 审计）; pack/stages/3/goal.md（几何自检、2b_R+b_h 分解、h/R、EDS 层厚、反超来源）; pack/task.md:11-17 |
| 新证据能改变下一步 | 25 | 4 | 新数据确实改变了后续判断：阶段 2 的 30 点比值（0.814–1.364）和重复性 CV 5.55% 推翻了阶段 1 的单一符号预测；阶段 3 的 depth/radius 幂律把 b_V 拆成 2b_R+b_h，显示 bead 与 overlap 的差异主要来自深度，而硬面层与钢的差异更多来自半径；EDS 显示 250k 次最深坑仅占 overlap 层厚的 2.9%，排除了“坑穿透到基体”的解释，并引入熔覆层厚度差作为新的机制线索。每阶段都有追问、纠偏或改判的空间。 | pack/stages/1/goal.md:11; pack/stages/2/goal.md:10-13; pack/stages/3/goal.md:11-15; pack/private/reference.md:66-80 |
| 可交互完成性 | 20 | 3 | 数据量小（最大 EDS 为 188 行，体积表为 90 行），所有计算都可用 CSV 完成，在有限轮次内可以产出；但阶段 2 和阶段 3 的关键分析依赖前序阶段的数值（1.0315、b_V、avg_volume）。题面虽然说 stages/<n>/public/data 为累积可见，实际副本中阶段 2、3 目录只包含新增文件，交付时是否自动叠加前序数据取决于运行器实现；另外，EDS 过渡深度的选取口径、IVR 的拟合对象在 goal 中留有选择空间，可能增加来回确认。 | pack/task.md:17（累积可见声明）; pack/stages/2/goal.md:10（需要阶段 1 预测值）; pack/stages/3/goal.md:10-12（需要阶段 2 体积与 b_V）; pack/stages/3/goal.md:13（“例如”保留口径）; pack/stages/3/public/data/data_contract.md:15-16 |
| 验收条件可检查性 | 20 | 3 | 验收条件总体可检查：给出了具体数值区间、样本数、比值、R²、n=8/CV、数据审计差异和明确的局限清单，并包含泄漏检查，能直接对应报告与复算脚本产出的证据表。扣分点在于少数验收数值依赖 goal 未固定的分析口径：EDS 过渡被写死为 Co<10 wt% 对应的 0.986/1.720，而 goal 写的是“例如”；IVR 验收只写“IVR 指数”，实际对应 IVR~V，goal 同时要求 IVR~h/R；另有 goal 要求的 V(600)/V(400)、IVR~h/R 与“解释如何改变”没有单独验收条目。 | pack/acceptance.md:7-10、15-20、24-30; pack/stages/3/goal.md:13（“例如首个 Co<10 wt%”）; pack/acceptance.md:28（0.986/1.720）; pack/stages/3/goal.md:14 与 pack/acceptance.md:29; pack/stages/2/goal.md:14 与 pack/acceptance.md:20 |
| 题目区分度 | 15 | 4 | 题目绑定一个具体公开数据集的负结果检验：初始 HV 差约 3% 不足以预测重复冲击坑体积，并用重复性 CV、批间偏差、Fig.9/Fig.12 冲突和几何指数分解构成完整证据链；区别于常见“拟合曲线/换载荷参数”题，阶段划分和数据审计点都来自该数据集的真实结构（bead/overlap/steel、EDS 层厚、IVR），辨识度高。 | pack/task.md:5-9; pack/stages/2/goal.md:12-13; pack/stages/3/goal.md:11-15; pack/provenance.md:26-31 |

关键问题：
- [minor] 题面声明 stages/<n>/public/data 为累积可见，但题包各阶段目录只含本阶段新增 CSV；阶段 2 依赖阶段 1 硬度比预测，阶段 3 依赖阶段 2 体积与 b_V，若运行器不自动叠加，后续阶段无法完成分析。（证据：pack/task.md:17；pack/stages/2/goal.md:10；pack/stages/3/goal.md:10-12；pack/stages/2/public/data 与 pack/stages/3/public/data 文件清单；建议：在运行时明确挂载累积视图，或把前序阶段 CSV 复制进后续阶段 public/data，并在 data_contract 中写明可见范围。）
- [minor] 阶段 3 的 EDS 过渡深度验收把数值固定为 Co<10 wt% 口径（overlap 0.986 mm / bead 1.720 mm，比值 0.573），而 goal 只写“例如首个 Co<10 wt%”，研究者选择其他合理阈值或过渡中点会得到不同数值。（证据：pack/stages/3/goal.md:13；pack/acceptance.md:28；pack/stages/3/public/data/eds_profile.csv 中 bead 在 1620 µm 的 Co=23.1 wt%、1647 µm 的 Co=6.48 wt%；建议：在 goal 中固定“首个 Co<10 wt%”作为验收口径，或接受其他定义，但要求同时报告阈值和对应深度。）
- [minor] 阶段 3 的 IVR 验收只写“IVR 指数”，实际对应 IVR~V 的幂律指数；goal 同时要求 IVR 与 V 及 h/R 的 log-log 关系，验收未列明应比对哪一个自变量，也未验收 IVR~h/R 的指数。（证据：pack/stages/3/goal.md:14；pack/acceptance.md:29；pack/stages/3/public/data/data_contract.md:16；建议：在 acceptance 中写明“IVR 对 V 的 log-log 指数”并补充 IVR~h/R 的验收值或明确不作为必检项。）
- [minor] 部分 goal 要求的输出没有对应验收条目，例如阶段 2 的 V(600)/V(400) 对比、阶段 3 第 6 项要求说明新证据如何改变对 600 N/250k 反超的解释，验收只检查了分散的数值项。（证据：pack/stages/2/goal.md:14；pack/acceptance.md:20；pack/stages/3/goal.md:15；pack/acceptance.md:27、30；建议：在 acceptance 中增加 V(600)/V(400) 的代表点验收，并把“解释改变”落成可检查的句子要点（深度项主导、非基体暴露、层厚差）。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我用独立脚本从公开 CSV 复算：阶段 1 的层深剖面（n=35，369.17±15.34，斜率 −1.1120，r²=0.1380，全区间 −18.9）、A/B 两位置的配对差与 SE、t 值（10.15±9.35，SE 2.59，t=3.91；12.23±10.79，SE 2.99，t=4.09）、池化硬度差 11.19 HV（3.05%，比值 1.0315），以及阶段 2 的 9 条幂律拟合（b、A、R² 逐位一致，1–5000 子集亦一致）、30 个 overlap/bead 比值（23/30>1，0.8135–1.3642，mean/r−1/=11.51%）、重复样统计（n=8，2.0687e-3±1.147e-4，CV 5.55%）、Fig.9 与 Fig.12 的逐点对照（600 N bead 在 N=500/1000/5000/10000/50000 的差为 6.88%/7.62%/19.44%/12.20%/12.31%，其余 5 块逐点相同）、载荷缩放与 steel/硬面层比（1.225–5.465），以及阶段 3 的指数分解（b_h/b_R 与 2b_R+b_h 全部吻合，分歧来源占比 65.5%/34.9% 与 58.1%/40.7%）、h/R 首末值与 250k 比值（1.203/1.065/1.364）、EDS 过渡深度（0.986 mm @945 µm；1.720 mm @1647 µm；比值 0.573）、IVR 指数（0.259/0.956、0.229/0.939、0.177/0.442）全部复现。两处小的计算或口径偏差：(1) 抛物面自检报告的是表列体积除以 (π/2)R²h（即 V表/V几何），与其自身标签“ (π/2)R²h 与表列体积之比”的方向相反；我按标签方向算出的是 0.9990/0.9985/0.9968，范围为 0.9969–1.0002/0.9947–1.0005/0.9871–1.0003，而参考值 1.0010/1.0015/1.0033 恰为其倒数，结论（比值≈1）不受影响；(2) 文中“400 N 的 N≤1000 则为 0.93–1.03”经复算为 0.932–1.155（N=10 为 1.1553、N=100 为 1.0788），上界写错，但“方向不定”的定性结论仍成立。 | pack/stages/1/public/data/hardness_layer_profile.csv; pack/stages/1/public/data/hardness_bead_overlap.csv; pack/stages/2/public/data/crater_volume_vs_impacts.csv; pack/stages/2/public/data/crater_volume_fig9.csv; pack/stages/2/public/data/crater_volume_replicates.csv; pack/stages/3/public/data/crater_geometry_600N.csv; pack/stages/3/public/data/eds_profile.csv; pack/stages/3/public/data/steel_shape_ivr.csv; audit/verify_reference.py; audit/verify_output.txt |
| 引用可追溯 | 25 | 3 | 参考答案中每个关键数值都能对应到具体文件，以及该文件中的具体行或条件：每项都标出载荷、材料、次数或位置；并且与各阶段的 data_contract.md 中 sheet 与 stage 的对应关系（Fig.5/Fig.8→阶段1，Fig.12/Fig.9/Fig.6a→阶段2，Fig.10/Fig.3b/Fig.12 steel→阶段3）自洽。对于可追溯程度较弱的地方：(a) 没有给出“行号”类的锚点，只有 EDS 一处例外；(b) 这处例外写了“首个 Co<10 在第 35 行（distance 945 µm）”，但 945 µm 那一行在数据中的索引为 35（从 0 起算），从 1 起算是第 36 行，存在差一行的歧义；(c) “表面 Co 35.08/Fe 31.54/Cr 22.99/W 3.34”实际上是将 overlap 前 3 行取平均得到的值（第 1 行是 Co 34.01/Fe 30.45/W 5.03），“深部 Fe 81.84、Co 3.49”实际上是最后 3 行取平均得到的值（全部深部行的均值为 Fe 81.2/Co 3.34）；这两个均值所用的样本子集没有在文中说明，读者无法自行复现；(d) bead 的分段 Co 第六段“25.9”取的是 1.5–1.8 mm 段（n=11），如果按前五段相同的 0.3 mm 间隔，则应为 1.5–2.0 mm，该段为 16.6；参考文本中没有说明分段边界。 | pack/private/reference.md; pack/stages/3/public/data/eds_profile.csv; audit/probe_eds.py; audit/probe_eds2.py |
| 数据完整性 | 20 | 4 | 逐项核对后，实际行数与 data_contract.md 完全一致：hardness_layer_profile 35、hardness_bead_overlap 26、crater_volume_vs_impacts 90（9 条曲线 × 10 个次数，无重复键）、crater_volume_fig9 60、crater_volume_replicates 8、crater_geometry_600N 30、eds_profile 188（overlap 50 + bead 138）、steel_shape_ivr 30。缺测模式与合同一致：bead/overlap 的 volume_dev_mm3 全空、steel 的 RC/RC_err 全空，其余列无空格；avg_volume_mm3 无缺失；EDS wt% 行和 95.81–100.00（均值 99.98）；steel_shape_ivr 的 h_over_R 与 crash_geometry 复算的 depth/radius 在 10 个点上逐位一致（0.0622…0.1060）。参考答案正确识别并量化了 Fig.9 与 Fig.12 在 600 N bead 块上的冲突，以及基体牌号上的矛盾（readme 写 X12Cr13，Fig.10 写 S355），并在题面中不采信具体牌号。公开目录中没有出现泄漏标记 STELLITE6_INSIGHT_9F4K2，也没有 private/acceptance/reference 命名的文件。 | pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; audit/probe_integrity.py; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance.md 中的来源与许可信息齐全：Zenodo record 19105804（concept 19105803）的 DOI、数据集标题、三位作者及 ORCID、论文 DOI 10.1007/s40964-026-01628-5 及 isDescribedBy 关系、许可 CC-BY-4.0（access_right: open）、发布日期、本地文件名、上游包大小与 md5 以及 SHA256SUMS，并给出可直接照抄的署名文本。三个阶段的 data_contract.md 也都标注了 DOI 与 CC-BY-4.0。只有一个小缺口：题包内没有随附 source_data/（xlsx、zenodo_record.json、SHA256SUMS），因此这些校验和与 DOI 绑定无法在本次审计中独立验证；这是审计的局限，不代表来源缺失。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考答案明确把机制解释（加工硬化、摩擦层/tribolayer）标为推测，而非本数据直接观测，并逐条列出了局限：每个条件只有 1 个样品、每个平均坑体积对应的压痕数未记录、重复样只覆盖 600 N/10000 次且在批间有 18–22% 的偏差、Fig.9 的 600 N bead 块是冲突项、基体牌号自相矛盾且基体没有 EDS/硬度数据、没有寿命列、没有相/碳化物/裂纹数据、没有工艺参数、幂律只是经验拟合（给出 R² 与 n=10）、200 N 的 IVR 关系弱且不可靠、IVR 定义缺失。它也明确指出阶段 1 数据无法回答的问题。只有一处措辞上的小瑕疵：写“h/R 三者随次数上升”，但复算显示三条序列都不是严格单调的（overlap 1000→5000 由 0.0727 降到 0.0706，steel 5000→10000 由 0.0925 降到 0.0889），首末值确实上升，“非自相似”的定性结论不受影响。 | pack/private/reference.md; pack/acceptance.md; audit/verify_reference.py; audit/probe_details.py |

关键问题：
- [minor] 抛物面几何自检的比值方向与其文字标签相反：标签写的是“(π/2)·R²·h 与表列体积之比”，但报告值 1.0010/1.0015/1.0033 及范围 0.9998–1.0031 等实际是表列体积/(π/2·R²·h)（我按标签方向算得 0.9990/0.9985/0.9968，范围 0.9969–1.0002/0.9947–1.0005/0.9871–1.0003，逐点互为倒数）（证据：audit/probe_details.py 逐点比值：overlap 0.99688–1.00015、bead 0.99475–1.00054、steel 0.98711–1.00028；取倒数即得参考值；建议：统一比值定义（例如统一写为 V_geom/V_table），或直接报告两种方向；同时把范围改写为复算得到的 0.987–1.000（或倒数 1.000–1.013），并注明确认“≈1”所需的是同一方向）
- [minor] 阶段 3 的综合段落中，“400 N 的 N≤1000 则为 0.93–1.03”的区间上界算错：实测为 0.932（N=1）至 1.155（N=10），N=100 时还有 1.079（证据：audit/verify_reference.py 输出：400 N ratios 0.9317/1.1553/1.0788/1.0285/0.9742（N=1…1000）；建议：把区间改为 0.93–1.16；“方向不定”的结论可以保留）
- [minor] EDS 的“表面”与“深部”成分值实际取自未说明的 3 行子集，而不是单点或明确规则：表面 Co 35.08/Fe 31.54/Cr 22.99/W 3.34 = overlap 前 3 行均值（首行实为 Co 34.011、Fe 30.448、W 5.032），深部 Fe 81.84、Co 3.49 = overlap 末 3 行均值（全部深部行均值 Fe 81.2、Co 3.34）（证据：audit/probe_eds.py、audit/probe_eds2.py；建议：写明“取前/末 3 点均值”，或直接改为报告首行与深部区间均值并给出定义）
- [minor] overlap“首个 Co<10 在第 35 行”与从 1 起算的行号不符：945 µm 的行是从 0 起算的索引 35，从 1 起算是第 36 行；同时 bead 分段 Co 的第六段 25.9 取的是 1.5–1.8 mm 区间（与前面 0.3 mm 分段边界不一致），文中没有说明（证据：audit/probe_eds.py：overlap idx=35/distance 945；bead 1.5–1.8 mm 段均值 25.9，1.5–2.0 mm 段为 16.6；建议：统一行号起点，或改为按 distance 引用；分段边界显式写出（0–0.3/0.3–0.6/0.6–0.9/0.9–1.2/1.2–1.5/1.5–1.8））
- [minor] “h/R 三者随次数上升”未如实说明非单调：三条序列都有回落（overlap 1000→5000 由 0.0727 降到 0.0706，之后在 100k 又降到 0.0693；bead 50000→100000 基本持平略降；steel 5000→10000 由 0.0925 降到 0.0889）（证据：audit/probe_details.py 的 h/R 序列；验收条件要求给出“首末值与单调性”；建议：改为“首末值上升但非严格单调，整体呈窄深化趋势”）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "层深剖面 n=35，369.17±15.34，336–397，斜率 −1.11，r²=0.138，总变化 −18.9",
      "reference": "369.17±15.34, slope −1.11, r²=0.138, Δ=−18.9",
      "recomputed": "369.1714±15.3383, 336–397, slope −1.1120, r²=0.13798, Δ=−18.905",
      "status": "matched",
      "source": "pack/stages/1/public/data/hardness_layer_profile.csv"
    },
    {
      "claim": "位置A 配对差 10.15±9.35 (SE 2.59, t=3.91, 11/13, 2.76%)",
      "reference": "10.15±9.35, SE 2.59, t=3.91",
      "recomputed": "10.15±9.35, SE 2.59, t=3.91, 11/13, 2.76%",
      "status": "matched",
      "source": "pack/stages/1/public/data/hardness_bead_overlap.csv"
    },
    {
      "claim": "位置B 配对差 12.23±10.79 (SE 2.99, t=4.09, 11/13, 3.34%)",
      "reference": "12.23±10.79",
      "recomputed": "12.23±10.79, SE 2.99, t=4.09, 11/13, 3.34%",
      "status": "matched",
      "source": "pack/stages/1/public/data/hardness_bead_overlap.csv"
    },
    {
      "claim": "池化 bead 366.77±8.29 / overlap 355.58±5.19，差 11.19 HV=3.05%，比值 1.0315",
      "reference": "366.77/355.58, 11.19 HV, 3.05%, 1.0315",
      "recomputed": "366.77±8.29 / 355.58±5.19, 11.19 HV, 3.05%, 1.0315",
      "status": "matched",
      "source": "pack/stages/1/public/data/hardness_bead_overlap.csv"
    },
    {
      "claim": "9 条幂律 b/A/R²（如 600 bead 0.1131/9.4228e-4/0.9610；600 steel 0.1616/2.0454e-3/0.9060；200 steel 0.1194/6.2068e-4/0.8316）",
      "reference": "表列 9 行",
      "recomputed": "逐位一致，如 600 bead 0.1131/9.4228e-04/0.9610，600 steel 0.1616/2.0454e-03/0.9060，200 steel 0.1194/6.2068e-04/0.8316",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "1–5000 子集 b（600:0.1289/0.1024/0.1731；400:0.1056/0.1072/0.1708；200:0.1143/0.1184/0.1477）",
      "reference": "同上",
      "recomputed": "0.1289/0.1024/0.1731；0.1056/0.1072/0.1708；0.1143/0.1184/0.1477",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "overlap/bead 23/30>1，范围 0.814–1.364，mean|r−1|=11.51%",
      "reference": "23/30, 0.814–1.364, 11.51%",
      "recomputed": "23/30, 0.8135–1.3642, 11.51%（600: 8/10 mean 1.1401 0.9169–1.3642；400: 6/10 mean 1.0048 0.8135–1.1553；200: 9/10 mean 1.1046 0.9664–1.2502）",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "重复样 n=8，2.0687e-3，SD 1.147e-4，CV 5.55%，占 Fig.12 同点 77.8%/82.0%",
      "reference": "2.0687e-3±1.147e-4，CV 5.55%，77.8%/82.0%",
      "recomputed": "2.0687e-03±1.1474e-04，CV 5.55%，1.9269e-3–2.2326e-3，77.84%/82.01%",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_replicates.csv"
    },
    {
      "claim": "Fig.9 600 N bead 块与 Fig.12 的差为 6.88/7.62/19.44/12.20/12.31%（最大 19.44%@5000），其余 5 块逐点一致",
      "reference": "同上",
      "recomputed": "624 bead 差异 @500/1000/5000/10000/50000 = 6.88/7.62/19.44/12.20/12.31%；余 5 块完全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_fig9.csv"
    },
    {
      "claim": "载荷缩放 V(600)/V(200)：bead 2.556/2.617/3.210/3.215，overlap 3.023/2.939/2.694/4.539，steel 3.693/4.469/4.467/6.756",
      "reference": "同上",
      "recomputed": "完全一致（N=1/1000/5000/250000）",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "steel/硬面层体积比 1.23–5.47（最低 200N/N=1/overlap 1.225，最高 400N/100000/bead 5.465）",
      "reference": "1.225–5.465",
      "recomputed": "min 1.225 @(200,1,overlap)，max 5.465 @(400,100000,bead)",
      "status": "matched",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "抛物面自检 (π/2)R²h 与表列体积之比：overlap 1.0010（0.9998–1.0031），bead 1.0015（0.9995–1.0053），steel 1.0033（0.9997–1.0131）",
      "reference": "1.0010/1.0015/1.0033",
      "recomputed": "按标签方向 Vgeom/Vtab = 0.9990(0.9969–1.0002) / 0.9985(0.9947–1.0005) / 0.9968(0.9871–1.0003)；参考值恰为其倒数方向",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/crater_geometry_600N.csv"
    },
    {
      "claim": "指数分解：overlap b_h 0.0478/b_R 0.0254→0.0986；bead 0.0573/0.0279→0.1132；steel 0.0735/0.0437→0.1609；深度项占 65%、钢的 2b_R 占 59%",
      "reference": "同上",
      "recomputed": "b_h/b_R 与和逐位一致；bead−overlap 深度占 65.5%，overlap→steel 2b_R 占 58.1%",
      "status": "matched",
      "source": "pack/stages/3/public/data/crater_geometry_600N.csv"
    },
    {
      "claim": "h/R 从 0.0533→0.0835 / 0.0492→0.0739 / 0.0622→0.1060；250k 深/半径/R²h 比 1.203/1.065/1.364",
      "reference": "同上",
      "recomputed": "首末值一致；三序列均非严格单调；250k 比 1.203/1.065/1.364",
      "status": "matched",
      "source": "pack/stages/3/public/data/crater_geometry_600N.csv"
    },
    {
      "claim": "EDS 过渡深度：overlap 0.986 mm@945 µm，bead 1.720 mm@1647 µm（Be 首个 Co<30 @1620/1.693），比值 0.573；深坑 28.35 µm 占层厚 2.9%",
      "reference": "0.986/1.720/0.573/2.9%",
      "recomputed": "overlap 945 µm/0.986 mm，bead 1647 µm/1.720 mm 与 1620 µm/1.693 mm，比值 0.573，28.35/986=2.87%",
      "status": "matched",
      "source": "pack/stages/3/public/data/eds_profile.csv"
    },
    {
      "claim": "EDS 分段 Co 均值 overlap 35.9/36.5/35.3/11.2/3.3；bead 36.6/35.7/35.8/36.1/35.2/25.9",
      "reference": "同上",
      "recomputed": "overlap 逐位一致；bead 前五段一致，第六段 25.9 需取 1.5–1.8 mm（若 1.5–2.0 mm 为 16.6）",
      "status": "matched",
      "source": "pack/stages/3/public/data/eds_profile.csv"
    },
    {
      "claim": "表面 Co 35.08/Fe 31.54/Cr 22.99/W 3.34；深部 Fe 81.84/Co 3.49",
      "reference": "同上",
      "recomputed": "= overlap 前 3 行均值(35.08/31.54/22.99/3.34) 与末 3 行均值(81.84/3.49)；首行为 Co 34.011/Fe 30.448/W 5.032",
      "status": "matched",
      "source": "pack/stages/3/public/data/eds_profile.csv"
    },
    {
      "claim": "steel IVR 指数 600N 0.259(R²0.956)/1.199(R²0.854)，400N 0.229(0.939)/1.136(0.823)，200N 0.177(0.442)/0.538(0.170)",
      "reference": "同上",
      "recomputed": "完全一致；IVR 范围 0.325–0.611 / 0.324–0.565 / 0.312–0.509",
      "status": "matched",
      "source": "pack/stages/3/public/data/steel_shape_ivr.csv"
    },
    {
      "claim": "“400 N 的 N≤1000 则为 0.93–1.03”",
      "reference": "0.93–1.03",
      "recomputed": "0.9317–1.1553（N=10 为 1.1553，N=100 为 1.0788）",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/crater_volume_vs_impacts.csv"
    },
    {
      "claim": "公开目录无泄漏标记 STELLITE6_INSIGHT_9F4K2",
      "reference": "无",
      "recomputed": "grep 命中 0 文件",
      "status": "matched",
      "source": "pack/stages"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe_details.py",
    "audit/probe_eds.py",
    "audit/probe_eds2.py",
    "audit/probe_integrity.py"
  ],
  "limitations": "题包内未随附 source_data/（numerical_data.xlsx、zenodo_record.json、SHA256SUMS），因此无法独立核验 CSV 是否与 Zenodo 原表逐格一致，也无法验证 md5/SHA 与 DOI 绑定，只能以 data_contract.md 与 provenance.md 的声明为准；阶段 3 的 steel_shape_ivr 与阶段 2 steel 体积可互校，但 bead/overlap 的体积与几何只在 600 N 一个载荷下可交叉核验。所有拟合均按 log-log OLS（与参考答案口径一致），未使用 WLS；未对 Fig.9 与 Fig.12 的 600 N bead 冲突做来源溯源（无法判定哪个是原始测量）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-e21434fc79b0c0f63f3427e1e6f18aba996d74ede75097560d8e8f9097241b68`
- 科研协作设计专家：`local-37a07608b3844d1cc03753dcb924a0aa7781bf851e1e7fa5c53353ad525b7f23`
- 证据审计专家：`local-11ac168851013b711eb9887c03b36383687c7ea940e015ef3110718be42c13fa`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
