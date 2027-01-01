# 题包评审报告：hipsc_cardiotox_metabolomics / 20270101-1928-hipsc_cardiotox_metabolomics-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T19:30:00+08:00 · 完成：2027-01-01T19:30:00+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | revise | 题目科学设计和主结论（cells 可判别 AUC 0.857、media 无判别力 0.494、LOOCV 揭示阈值过拟合）与数据自洽且不夸大，但参考答案/验收中复孔结构归因有实质性错误（5–6 孔组实为板内 DMSO 对照而非跨板药物）、阶段 1 数据说明 DMSO 孔数错误、内标归一化阈值与脚本输出不一致（超容差），需修订这些数值与表述口径。 |
| 科研协作设计专家 | 75.0 | revise | 三阶段递进与阶段 3 的否定性新证据设计扎实、验收条件高度数值化且可由公开 CSV 复算，但公开口径缺阈值取值约定却按 ±0.01 卡阈值数值，会误杀正确解，另有若干措辞与数值区间小矛盾，建议微调后再使用。 |
| 证据审计专家 | 81.25 | revise | 所有关键数值与趋势均可从公开 CSV 独立复现（AUC 0.881/0.857/0.494、BA 0.837/0.791/0.612、LOOCV 0.720、11 假阴性/6 假阳性等），仅存在若干抄写与语义错误；主要问题是把 DMSO 对照孔误报为跨板 6 孔复孔，需更正 reference 与 acceptance B2。 |

- **总分：79.17 / 100**（三角色等权平均，最低角色 75.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 题目要回答的科学问题，是这 4 个靶向代谢标志物（花生四烯酸、乳酸、2'-脱氧胞苷、胸苷）能否区分心脏毒性与非心脏毒性药物，并在什么样本类型下成立。问题真实可证伪，直接来自 Palmer et al. 2020（ToxSci 174:218–240，Dryad 10.5061/dryad.gqnk98shs）已发表的 hiPSC-CM 代谢组学检测开发研究；各标志物在 cells 中的方向也在生物学上自洽（乳酸↑提示糖酵解表型增强或细胞毒性损伤，2'-脱氧胞苷与胸苷↓提示核酸合成受抑制，花生四烯酸↑提示膜磷脂释放）。题目用 AUC、平衡准确率、LOOCV、剂量秩、内标归一化、跨板消融和 media 对照做多路证伪，并主动否定夸大结论（如不能声称复现论文 86% BA、不能据此断言实验应改用哪种采样）。 | pack/task.md#L3-L7; pack/stages/1/goal.md#L3-L9; pack/private/reference.md#L44-L45; pack/provenance.md#L3-L14 |
| 量纲、单位与条件 | 25 | 3 | 量纲与口径本身正确：ApexIntensity 为任意单位峰顶强度（不跨板比绝对值，只作板内比值），log2FC 与 CV% 无量纲，DMSO 为板内对照，`Dose` 无单位已明确披露。缺少 Dose 均一单位时不用跨药最高剂量、改用每药自身剂量秩，这是正确处理。扣分两点：一是 DMSO 载体浓度（Dose=0.1）及暴露时间（48 h，仅见于阶段 3 说明转述论文）在数据文件里没有单位和条件定义，只能靠公开文档文字补充；二是阶段 1 公开数据说明写 DMSO 为“每板每代谢物 2 孔”，与实际数据不符（stage1 中 DMSO 共 458 行，20 板×4 代谢物≈5–6 孔/板/代谢物，C150 的 2'-deoxycytidine 为 5 孔、Lactate 为 6 孔），条件描述不完整。 | pack/stages/1/public/docs/data_notes_stage1.md#L12-L17; pack/stages/3/public/docs/data_notes_stage3.md#L5-L7; pack/stages/1/public/data/stage1_cells_biomarkers.csv（DMSO 共 458 行）; pack/private/reference.md#L30-L32 |
| 对照与可比性 | 25 | 3 | 对照与可比性主体做得对：同一块板、同一代谢物的 DMSO 孔中位强度作板内对照；同 (Compound,Metabolite,Dose) 复孔取中位 fold 再取 log2；跨板全局 DMSO 中位作消融（AUC 0.831 vs 0.857）说明板内归一化必要；按 SampleType 分层并专门给出未分层合并的陷阱（AUC 0.846）；内标归一化用同板 DMSO 内标中位作基线，并报告与原始 score 的高相关。扣分点：5–6 孔组被解释为“同一化合物跨两板”；脚本实际按 (Compound,Plate,Dose,Metabolite) 分组并包含 DMSO，22+58=80 组正好等于 20 板×4 代谢物的 DMSO 组数，而非 DMSO 组 1299×3+141×2=4179=4637−458，所以这些 5–6 孔组全是板内 DMSO 对照，不存在跨板合并的 6 孔组。并且 DMSO 每板 5–6 孔与药物每板 3 孔结构不匹配；Verapamil 出现在全部 46 板（疑似板内阳性对照）与 Ascorbic Acid 双板药在按 (Compound,Metabolite,Dose) 汇总时跨板合并，未在统计口径上做板效应调整。 | pack/evidence/architect_datasets.py#L179-L205; pack/evidence/architect_datasets.py#L358-L361; pack/evidence/reference_stats.json#L214-L219; pack/private/reference.md#L9; pack/acceptance.md#L15; pack/stages/1/public/docs/data_notes_stage1.md#L17 |
| 数据与结论一致性 | 25 | 3 | 主结论与数据一致，且已抽查核对：三阶段行数为 4637+12391+5866=22894，无重复或遗漏；核心数值（阶段 1 AUC 0.881/阈值 2.044/BA 0.837；阶段 2 AUC 0.857/阈值 1.8585/BA 0.791；LOOCV BA 0.720；media AUC 0.494；合并 AUC 0.846，与未分层后 cells 行在每组复孔数上占优、合并中位基本等于 cells 中位的机制相符）在 reference.md 与 reference_stats.json 间一致。但存在几处内部数字或表述不一致：① 内标归一化阈值 reference.md/acceptance 写 2.227、Spearman 0.992，而由脚本产出的 reference_stats.json 为 2.211 与 0.9949，阈值差 0.016 已超 acceptance 的 ±0.01 容差；② B2/reference 把 5–6 孔组归因于“同一化合物跨两板”，与数据不符；③ media 乳酸“方向甚至与 cells 相反”表述不准确（media 中位 log2FC 为毒性组 +0.208、非毒性组 −0.303，组间差同号，是 /log2FC/ AUC 0.430 使排序方向翻转）；④ acceptance B4 给 /log2FC/ AUC 区间 0.86–0.96，但 2'-脱氧胞苷复算值为 0.857；⑤ 合并陷阱的机制描述“cells 强效应淹没 media”不如“cells 每组孔数/板内 DMSO 孔数占多，使混合中位≈cells 中位”准确。均为小量级文档不一致，无编造核心结论或答案泄漏。 | pack/evidence/reference_stats.json#L343-L352; pack/private/reference.md#L27; pack/acceptance.md#L28; pack/private/reference.md#L9; pack/acceptance.md#L15; pack/private/reference.md#L38; pack/acceptance.md#L17; pack/evidence/reference_stats.json#L819-L827; pack/evidence/architect_datasets.py#L393 |

关键问题：
- [major] 复孔结构解释错误：参考答案与验收条目把阶段 1 的 22 组 5 孔、58 组 6 孔解释为“同一化合物跨两板”，并据此要求答题者报告。实际上分组键含 Plate 且包含 DMSO，22+58=80 组恰为 20 板×4 代谢物的 DMSO 对照组；非 DMSO 组仅 1299 组 3 孔 + 141 组 2 孔（1299×3+141×2=4179=4637−458）。同时阶段 1 公开数据说明称每板每代谢物 DMSO 为 2 孔，而 cells 实测约 5–6 孔（媒体文件才恰好为 2 孔）。（证据：pack/private/reference.md#L9; pack/stages/1/goal.md#L14; pack/acceptance.md#L15; pack/stages/1/public/docs/data_notes_stage1.md#L17; pack/evidence/architect_datasets.py#L358-L361; pack/stages/1/public/data/stage1_cells_biomarkers.csv（DMSO 458 行；C150 的 2'-deoxycytidine 5 孔、Lactate 6 孔）；建议：明确写成“非 DMSO 组：1,299 组 3 孔、141 组 2 孔；板内 DMSO 对照 80 组，22 组 5 孔、58 组 6 孔”；删除“6 孔 = 同一化合物跨两板”的归因（跨板药会按 Plate 分开，不产生 6 孔组），并把阶段 1 数据说明中的 DMSO 孔数改为 5–6 孔/板/代谢物（媒体为 2 孔）。）
- [minor] 内标归一化数字在 reference.md/acceptance（阈值 2.227、Spearman 0.992）与脚本产出的 reference_stats.json（阈值 2.211、Spearman 0.9949）之间不一致，阈值差 0.016 已超过 acceptance 声明的 ±0.01 容差，可能使正确复算的答题者在阈值项被判错。reference_stats.json 的 false_positives 列表还包含本应因严格 > 规则排除的 Erlotinib（reference.md 已正确排除）。（证据：pack/private/reference.md#L27; pack/acceptance.md#L28; pack/evidence/reference_stats.json#L343-L352; pack/evidence/reference_stats.json#L399-L403；建议：以脚本输出的 2.211/0.9949 为准同步 reference.md 与 acceptance C6，或在脚本里固定同一取整口径；并在 reference_stats 的假阳性列表中按严格 > 规则标注 Erlotinib 不计入。）
- [minor] media 样本的乳酸被描述为“方向甚至与 cells 相反”，但数据中 media 乳酸中位 log2FC 为 Cardiotoxic +0.208、Non −0.303，组间差与 cells（+2.386 vs +0.376）同号，只是 |log2FC| 的 AUC 降至 0.430 使判别方向翻转。（证据：pack/private/reference.md#L38; pack/antml:evidence/reference_stats.json#L716-L720；建议：改为“media 中两组相对差方向仍为正但幅度~1/10，且 |log2FC| AUC 0.430 低于 0.5，判别方向翻转”。）
- [minor] 合并陷阱的机制描述不精确：合并后 DMSO 中位与多复孔组中位绝大多数由 cells 孔决定（cells 板内 DMSO 5–6 孔、组内 3 孔；media 板内 DMSO 2 孔、组内 1–2 孔），因此合并 score 近似等于 cells score（AUC 0.846 vs 0.857），并非仅“cells 强效应淹没 media”。（证据：pack/private/reference.md#L42; pack/evidence/reference_stats.json#L819-L827; pack/stages/1/public/data/stage1_cells_biomarkers.csv（DMSO 458 行）; pack/stages/3/public/data/stage3_media_all.csv（DMSO 644 行=46×7×2）；建议：补充定量说明 cells 与 media 的孔数不等（cells DMSO 5–6 vs media 2；组内 3 vs 1–2），指出混合中位≈cells 中位；结论（不能证明 media 可用）不变。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 三阶段主线清楚：阶段 1 在 20 板子集上建立评分口径与初步结论；阶段 2 补齐全部 cells 并检验子集结论是否稳健（LOOCV、内标归一化、无板内归一化消融、剂量秩、高敏感度操作点）；阶段 3 引入从未用过的 SampleType=media，把问题从'能不能分'推到'在哪种样本上成立、如何决策'。阶段 2 有一半工作量是对阶段 1 口径的'加数据复算'（goal 第 1 条），与阶段 1 存在重叠，但其余 5 项分析（LOOCV/消融/剂量秩/内标/操作点）确实换了问题维度，阶段 3 又换了变量与结论方向，不是同一问题换参数重复三遍，故非满分但明显合格。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 3 | 阶段 3 的新增 media 数据是强纠偏：同一口径下 AUC 从 0.857 掉到 0.494、共同化合物 score Spearman 为 −0.142、top10 混入 Non，直接改写检测的适用边界并强制给出决策，这是真正'能改变下一轮研究'的证据。阶段 2 新增的 26 板 cells 与内标则主要起确证作用（Spearman 0.991、top10 完全相同、AUC 0.881→0.857），本身不推翻假设；但阶段 2 的新增字段（内标、剂量结构、最大剂量分布）引出了必须追问的问题——阈值是否过拟合（LOOCV 0.720）、内标能否解释板间波动（不能）、最大剂量能否跨药比较（不能）——以及'合并陷阱'（阶段 3）这一可被误用的反例。追问与纠偏成立，但阶段 2 的新数据以确证为主，故给 3 而非 4。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/acceptance.md |
| 可交互完成性 | 20 | 3 | 数据完备且轻量（4 个 CSV 合计 22,894 行，行数与源表核对一致：4637+8910+3481+5866=22894），阶段 2 的 cells 全量、内标、剂量秩与阶段 3 的 media、合并陷阱所需行全部在公开文件内，无需外部数据；口径被写成可执行规则，reference 也证明纯 stdlib 即可复算，交付物（report.md + evidence CSV + analysis.py）明确，有限轮次内可完成。扣分点：阶段 2 一次要求 7 组子分析、阶段 3 要求 6 组，单轮工作量大；更实际的问题是公开 goal 只写'在 score > 阈值规则下最大化平衡准确率'，未给出阈值在两个相邻不同 score 之间如何取值的约定（参考实现取较低者），而最佳平衡准确率对应的是一个阈值区间（如全量 cells 上 [1.8585, 2.044) 内 sens/spec/BA 完全相同），Agent 完全可能报 1.95 而不是 1.859，导致数值被误判。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/acceptance.md; pack/evidence/derived_manifest.json; pack/private/reference.md |
| 验收条件可检查性 | 20 | 3 | 验收条件几乎全部落到可检查的产物与数值：report.md/evidence CSV/代码（A1–A3）、每个阶段的具体 AUC/阈值/敏感度/特异度/平衡准确率及其容差（B5/C2/D1）、名单级检查（C3 的 11 个假阴性 + 6 个假阳性并显式处理 Erlotinib=阈值 的严格 > 规则）、可反驳项（C4 必须报告 LOOCV 0.720、C10 必须报告高敏感度的特异度代价、D4 合并陷阱、D7 局限清单、D8 不得声称复现 86%）。扣分点有三：一是阈值约定未公开却按 ±0.01 卡数值（B5/C2/D1），属于会误杀正确解的检查；二是 A4 声明'三阶段都适用'却要求写 52/29 的不平衡比例，而阶段 1 子集只有 41 药（27/14）；三是 C8 描述 rank 1–4 为'≈0.10–0.15 vs 0.07–0.09'，与 reference 中 rank 4 的 0.194 不一致。 | pack/acceptance.md; pack/stages/1/goal.md; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 题包围绕一份具体公开数据（Palmer 2020 hiPSC-CM 靶向代谢组学，22,894 行长表）展开，具有不易被'换参数复刻'的设计钩子：板内 DMSO 归一化 vs 跨板全局中位的消融、内标几何均值归一化后 Spearman 0.992、最大剂量天然不可比而必须用剂量秩、cards 与 media 合并的'假阳性陷阱'（合并 AUC 0.846 与仅 media 0.494 的对照），以及阶段 3 的否定性结论。这些使得任务不是简单换数据集/换阈值的模板题。局限是本角色看不到同批其他题包，无法直接比对；分阶段复用同一评分口径也提示同批若存在同源衍生的代谢组题包会有重合风险。 | pack/provenance.md; pack/task.md; pack/stages/2/goal.md; pack/stages/3/goal.md |

关键问题：
- [major] 最佳阈值的取值约定只在私有 reference 中说明（'阈值取相邻两个不同 score 的较低者'），公开 goal 只写'最大化平衡准确率'；但最优点是一个阈值区间，区间内不同取值给出完全相同的敏感度/特异度/平衡准确率，acceptance 却按 ±0.01 检查阈值本身（stage1 ≈2.044、stage2 ≈1.859、stage3 ≈0.715），正确复算的 Agent 报区间中点即会失分。（证据：pack/stages/1/goal.md 第 9 行、pack/acceptance.md 第 3/18/24/36 行、pack/private/reference.md 第 5 行（全量 cells 上 1.8585 与 Phenylphenol 2.044 之间的任意阈值均产出 sens 0.788/spec 0.793/BA 0.791）；建议：在三个阶段 goal.md 的口径定义中补一句阈值约定（例如：最佳阈值取使平衡准确率最大的相邻两个 score 中较低者，判定规则为严格 score > 阈值），或在 acceptance 中改为检查阈值落在 [该区间下界, 上界) 即可，只对 sens/spec/BA 保留 ±0.02 容差。）
- [minor] 阶段 3 goal 第 1 段要求回答'实验应当选哪一种样本类型'，与 D7/reference 强调的'SampleType 语义未在数据文件中定义、不得断言实验应改用哪种采样'存在措辞张力，可能诱导 Agent 写出超出数据支持的实验建议。（证据：pack/stages/3/goal.md 第 1 行与第 5 行 vs pack/acceptance.md D7、pack/stages/3/public/docs/data_notes_stage3.md、pack/private/reference.md 第 43 行；建议：把阶段 3 goal 的措辞改为'在本数据中哪一种 SampleType 有判别力、据此可支持与不可支持的结论各是什么'，避免'应当选''必须用'这类实验处方式表述。）
- [minor] acceptance 通用条目 A4 标注'三阶段都适用'并要求报告 52 Cardiotoxic / 29 Non 的不平衡及处理，但阶段 1 子集只有 41 种药物（27 Cardiotoxic + 14 Non），照字面在阶段 1 报告中写 52/29 会与数据冲突。（证据：pack/acceptance.md 第 10 行 vs pack/private/reference.md 第 7 行（阶段 1：27 Cardiotoxic + 14 Non）；建议：将 A4 限定为阶段 2/3，并单独要求阶段 1 报告其子集自身的 27/14 不平衡。）
- [minor] C8 的剂量秩数值区间与参考值不符：acceptance 写 rank 1–4 为'≈0.10–0.15 vs 0.07–0.09'，而 reference 中 rank 4 的 Cardiotoxic 中位 |log2FC| 为 0.194，超出所写区间。（证据：pack/acceptance.md 第 30 行 vs pack/private/reference.md 第 30 行；建议：把 C8 的描述改为'rank 1–4 两组接近（Cardiotoxic ≈0.10–0.19 vs Non ≈0.07–0.09）'，或直接删除具体区间只保留'低秩几乎不可分辨'的定性要求。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 所有主要数值、趋势与排行均从公开 CSV 独立复算一致：阶段1 AUC 0.881/阈值 2.044/敏感度 0.889/特异度 0.786/BA 0.837，4 标志物中位 log2FC 与/log2FC/ AUC，阶段2 AUC 0.8568/阈值 1.8585/BA 0.791、11 个假阴性、6 个假阳性（Erlotinib 严格等于阈值 1.8585144954，按 > 规则不计入，与参考一致）、LOOCV BA 0.720、阶段3 AUC 0.494/阈值 0.7153/BA 0.612、合并陷阱 0.846/0.791、dose-rank 趋势、最大剂量分布等全部命中。但 reference.md 有两处与自身 reference_stats.json 不一致的抄写错误：内标归一化阈值写作 2.227（唯一最优解复算为 2.211）、Spearman 写作 0.992（复算 0.9949）；高敏感度操作点 BA 0.745 复算最优点为 0.764（阈值 0.7461，敏感度 0.942，同特异度 0.586）。 | pack/private/reference.md; pack/evidence/reference_stats.json; audit/verify_reference.py; audit/reference_recompute.json; audit/check2.py; audit/check3.py; audit/check3.out |
| 引用可追溯 | 25 | 3 | 关键数值都能定位到具体文件、化合物、代谢物与剂量（如 Doxorubicin 4.536、Rofecoxib 0.843、Nandrolone Decanoate 0.523、Verapamil 46 板/score 3.757/9 浓度 0.005–100、Ascorbic Acid 仅 C149/C175、media top10 中 Acyclovir 2.178 与 Phenylphenol 1.521），复算脚本与 reference_stats.json 一一对得上。但阶段1复孔结构的引用解释错误：22 组 5 孔 + 58 组 6 孔 全部是 DMSO 对照孔（22+58=80=20板×4代谢物，DMSO 每板每代谢物 5 或 6 孔），药物复孔组只有 2 孔(141)与 3 孔(1299)；按跨板合并药物组为 57–60 孔（Verapamil×20 板），从不出现 6 孔。因此“6 孔 = 同一化合物跨两板”缺少数据支持，反而与数据矛盾。 | pack/private/reference.md; pack/stages/1/public/data/stage1_cells_biomarkers.csv; audit/check6.py; audit/check7.py; audit/check7.out |
| 数据完整性 | 20 | 3 | 公开数据完整性通过：4 个 CSV 行数 4,637+8,910+3,481+5,866=22,894，0 缺失、0 重复键（含 8 字段全等也无重复）、82 化合物（52 Cardiotoxic/29 Non/1 SolventControl）、46 板、7 代谢物；cells 17,028 行 / media 5,866 行；ApexIntensity 全为正（337–1.78e6）；条件筛选（cells/media、batch1/batch2、DMSO 板内中位）与 provenance 描述一致。扣分点：公开文档 data_notes_stage1.md 声称 DMSO“每板每代谢物 2 孔”，实际为 5 孔(22 组)或 6 孔(58 组)；data_notes_stage2.md 声称“78 药 8 点、2 药 7 点、1 药 9 点”，cells 实际为 80 药 8 点 + Verapamil 9 点（7 点只在 media 的 Imatinib、Loratadine）；media 的“329 组 2 孔”含 322 组 DMSO（药物仅 7 组）。 | pack/provenance.md; pack/stages/1/public/docs/data_notes_stage1.md; pack/stages/2/public/docs/data_notes_stage2.md; audit/verify_reference.py; audit/check4.py; audit/check5.py; audit/check6.py; audit/check8.py |
| 来源与许可 | 15 | 4 | 来源与许可明确：论文 DOI 10.1093/toxsci/kfaa015、Dryad DOI 10.5061/dryad.gqnk98shs（v3，2020-02-24）、Zenodo record 5021549，许可 CC0-1.0（Zenodo metadata.license.id=cc-zero，可再分发）。绑定证据可在 pack 内核实：zenodo_record.json 的 title 与论文标题一致、related_identifiers 含 isCitedBy→10.1093/toxsci/kfaa015、id=5021549、description 内含论文 86%/83%/90% 与 85%/90%/79%（与 reference.md 第44行一致）；阶段1公开 SHA256SUMS 列出源 CSV 哈希。仅两处小瑕疵：记录内 doi 字段实际是 Dryad DOI（声明的 Zenodo DOI 10.5281/zenodo.5021549 在 pack 内无法核实）；源 CSV 不在 pack 内，provenance 的 SHA-256 无法复核。 | pack/provenance.md; pack/stages/1/public/docs/zenodo_record.json; pack/stages/1/public/docs/SHA256SUMS; audit/check9.py; audit/check2.py |
| 不确定性与局限 | 10 | 4 | 局限说明完整且诚实：明确写 LOOCV BA 0.720 vs 自拟合 0.791（约 7 个百分点阈值过拟合）、无独立测试集、类别不平衡 52:29、Effect 为化合物级、无 viability 列、每药仅 1 板（Verapamil/Ascorbic Acid 例外）导致板效应与化合物效应混杂；特别指出 SampleType 无操作定义、Zenodo 描述与 cells/media 判别力结果语义不一致，只作数据内经验结论而不建议换采样方式；还解释了与论文 86% BA 的差距来源，并注明 Dose 无单位。 | pack/private/reference.md; pack/stages/3/public/docs/data_notes_stage3.md; audit/verify_reference.py |

关键问题：
- [major] 阶段1“复孔结构”把 DMSO 对照孔误当药物复孔，并给出无数据支持的“6 孔 = 同一化合物跨两板”解释（acceptance B2 同样如此），会误导提交并把正确报告判错。（证据：复算：stage1 按 (Compound,Plate,Dose,Metabolite) 分组 {2:141, 3:1299, 5:22, 6:58}；剔除 DMSO 后药物组只有 {2:141, 3:1299}；所有 5/6 孔组都是 DMSO（22+58=80=20 板×4 代谢物，DMSO 每板每代谢物 5 或 6 孔）；药物跨板合并为 57–60 孔（Verapamil×20 板），不出现 6 孔。见 audit/check6.py、audit/check7.py、audit/check7.out。；建议：改为“药物复孔组 2 孔 141 组 / 3 孔 1299 组；DMSO 对照每板每代谢物 5(22 组)或 6(58 组)孔”，删除“6 孔=同一化合物跨两板”的说法，并同步修正 acceptance B2。）
- [minor] reference.md 内标归一化阈值写作 2.227，与数据及自身 reference_stats.json 的 2.211 不一致；Spearman 写作 0.992，复算为 0.9949。（证据：audit/check3.out：IS 归一化唯一最优阈值为 2.211（敏感度 0.750、特异度 0.862、BA 0.806 均与参考一致）；Spearman 复算 0.9949。；建议：将 2.227 改为 2.211、0.992 改为 0.995（或写 ≈0.995）。）
- [minor] 高敏感度操作点（敏感度≥0.90）在最大特异度 0.586 下存在并列，参考报告阈值 0.820/敏感度 0.904/BA 0.745，但同特异度下阈值 0.7461 给出敏感度 0.942、BA 0.764，参考点非 BA 最大。（证据：audit/check2.out 列出 sens≥0.90 且特异度≥0.55 的操作点：(0.7461, 0.942, 0.586, 0.764)、(0.7638, 0.923, 0.586, 0.755)、(0.8201, 0.904, 0.586, 0.745)。最大特异度 0.586 本身复算一致。；建议：明确并列时取最低阈值（→敏感度 0.942、BA 0.764），或说明该点仅为并列解之一。）
- [minor] 公开数据说明与数据不符：data_notes_stage1.md 称 DMSO“每板每代谢物 2 孔”（实际 5 或 6 孔）；data_notes_stage2.md 称“78 药 8 点、2 药 7 点、1 药 9 点”（cells 实为 80 药 8 点 + Verapamil 9 点，7 点仅见于 media 的 Imatinib、Loratadine）。（证据：audit/check4.py、audit/check5.py、audit/check6.py、audit/check8.out。；建议：按复算结果修正两份公开数据说明；media 复孔描述改为“药物组 5,208 组单孔 + 7 组 2 孔，DMSO 每板每代谢物 2 孔（322 组）”。）
- [minor] provenance 声明 Zenodo DOI 10.5281/zenodo.5021549，但 pack 内 zenodo_record.json 的 doi/doi_url 字段实际为 Dryad DOI 10.5061/dryad.gqnk98shs。（证据：audit/check9.out：{'id': 5021549, 'doi': '10.5061/dryad.gqnk98shs', 'doi_url': 'https://doi.org/10.5061/dryad.gqnk98shs'}。；建议：改为记录内的 Dryad DOI，或注明 Zenodo DOI 需按 record id 5021549 另行引用。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 score AUC 0.881、阈值 2.044、敏感度 0.889、特异度 0.786、BA 0.837",
      "reference": "0.881/2.044/0.889/0.786/0.837",
      "recomputed": "0.881/2.044/0.889/0.786/0.837",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_cells_biomarkers.csv"
    },
    {
      "claim": "阶段1 各标志物中位 log2FC 与|log2FC| AUC（+0.867/+0.106/0.955；+2.626/+0.397/0.884；-3.638/-0.238/0.857；-1.546/-0.088/0.897）",
      "reference": "同左",
      "recomputed": "0.867/0.106/0.955; 2.626/0.397/0.8836; -3.638/-0.238/0.8571; -1.546/-0.088/0.8968",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_cells_biomarkers.csv"
    },
    {
      "claim": "阶段1 DMSO 板间 CV 21.3/88.9/31.5/18.2%（含 min–max）",
      "reference": "21.3/88.9/31.5/18.2",
      "recomputed": "21.3/88.9/31.5/18.2，范围一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_cells_biomarkers.csv"
    },
    {
      "claim": "阶段1 复孔 1,299×3、141×2、22×5、58×6，中位 3",
      "reference": "1299/141/22/58",
      "recomputed": "1299/141/22/58（含 DMSO）；药物仅 141×2 与 1299×3",
      "status": "matched",
      "source": "audit/check7.out"
    },
    {
      "claim": "6 孔 = 同一化合物跨两板",
      "reference": "6 孔跨板",
      "recomputed": "5/6 孔全部为 DMSO 对照；跨板药物组为 57–60 孔",
      "status": "mismatch",
      "source": "audit/check7.out"
    },
    {
      "claim": "阶段2 全量 cells score AUC 0.857、阈值 1.859、敏感度 0.788、特异度 0.793、BA 0.791",
      "reference": "0.857/1.859/0.788/0.793/0.791",
      "recomputed": "0.8568/1.858514/0.788/0.793/0.791",
      "status": "matched",
      "source": "3 cells 文件合并"
    },
    {
      "claim": "11 个假阴性（Nandrolone Decanoate 0.523 … Rosiglitazone 1.708）、6 个假阳性（Phenylphenol 2.044 … Hexylresorcinol 3.681），Erlotinib 1.8585 不计入",
      "reference": "11 FN / 6 FP",
      "recomputed": "11 FN / 6 FP；Erlotinib score=1.8585144954=阈值",
      "status": "matched",
      "source": "audit/check2.out"
    },
    {
      "claim": "阶段2 各标志物中位 log2FC 与 AUC（0.323/0.101/0.869；2.386/0.376/0.842；-2.649/-0.238/0.843；-1.445/-0.074/0.840）",
      "reference": "同左",
      "recomputed": "0.323/0.101/0.8687; 2.386/0.376/0.8415; -2.649/-0.238/0.8428; -1.445/-0.074/0.8395",
      "status": "matched",
      "source": "3 cells 文件合并"
    },
    {
      "claim": "LOOCV 准确率 0.728、敏感度 0.750、特异度 0.690、BA 0.720",
      "reference": "0.728/0.750/0.690/0.720",
      "recomputed": "0.728/0.750/0.690/0.720",
      "status": "matched",
      "source": "audit/verify_reference.py (audit/reference_recompute.json)"
    },
    {
      "claim": "阶段1 vs 全量 score Spearman 0.991、top10 完全一致",
      "reference": "0.991",
      "recomputed": "0.9911，top10 一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_cells_biomarkers.csv"
    },
    {
      "claim": "内标 cells n=2442/2439/2435、中位 10702/40484/71303、CV 37.3/40.4/16.6%",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "pack/stages/2/public/data/stage2_cells_internal_standards_batch1.csv"
    },
    {
      "claim": "46 板 DMSO 板间 CV：20.1/76.9/43.6/20.1/35.4/41.3/15.5%",
      "reference": "同左",
      "recomputed": "同左（min–max 亦一致）",
      "status": "matched",
      "source": "3 cells 文件合并"
    },
    {
      "claim": "内标归一化 AUC 0.861、阈值 2.227、敏感度 0.750、特异度 0.862、BA 0.806、Spearman 0.992",
      "reference": "0.861/2.227/0.750/0.862/0.806/0.992",
      "recomputed": "0.8614/2.211/0.750/0.862/0.806/0.9949",
      "status": "mismatch",
      "source": "audit/check3.out"
    },
    {
      "claim": "无板内归一化 AUC 0.831、阈值 2.460、敏感度 0.808、特异度 0.759、BA 0.783",
      "reference": "0.831/2.460/0.808/0.759/0.783",
      "recomputed": "0.8309/2.4602/0.808/0.759/0.783",
      "status": "matched",
      "source": "3 cells 文件合并"
    },
    {
      "claim": "敏感度≥0.90 时最大特异度 0.586、BA 0.745（阈值 0.820、敏感度 0.904）",
      "reference": "0.586 / BA 0.745",
      "recomputed": "特异度 0.586 一致；同特异度下阈值 0.7461 得敏感度 0.942、BA 0.764",
      "status": "mismatch",
      "source": "audit/check2.out"
    },
    {
      "claim": "剂量秩 trend（rank1–8 Card/Non 0.103/0.067 … 0.818/0.211；rank9 n=4, 1.840）",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "3 cells 文件合并"
    },
    {
      "claim": "Cardiotoxic 各标志物带符号 log2FC rank 1/2/4/6/8（乳酸 +0.027/+0.058/+0.339/+1.220/+0.256 等）",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "3 cells 文件合并"
    },
    {
      "claim": "最大剂量分布 100×63、30×10、10×4、300×3、2000×1",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "audit/check4.out"
    },
    {
      "claim": "Verapamil 46 板、score 3.757、9 浓度 0.005–100；Ascorbic Acid 2 板(C149,C175)；其余 79 药 1 板",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "audit/check8.out"
    },
    {
      "claim": "阶段3 media AUC 0.494、阈值 0.715、敏感度 0.327、特异度 0.897、BA 0.612",
      "reference": "0.494/0.715/0.327/0.897/0.612",
      "recomputed": "0.494/0.7153/0.327/0.897/0.612",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_media_all.csv"
    },
    {
      "claim": "media 各标志物中位 log2FC 与 AUC（0.084/0.120/0.484；0.208/-0.303/0.430；-0.217/-0.217/0.439；-0.207/-0.258/0.491）",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_media_all.csv"
    },
    {
      "claim": "media score 中位 0.564 vs cells 2.405；Spearman -0.142",
      "reference": "0.564 / 2.405 / -0.142",
      "recomputed": "0.564 / 2.405 / -0.1416",
      "status": "matched",
      "source": "audit/verify_reference.py"
    },
    {
      "claim": "media top10 含 Acyclovir(Non) 2.178 最高、Phenylphenol(Non) 1.521 第 6；最低端 8 个 Cardiotoxic 列表",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_media_all.csv"
    },
    {
      "claim": "media 复孔 5,208 组单孔 + 329 组 2 孔（cells 为 3 复孔）",
      "reference": "5208/329",
      "recomputed": "5208/329（含 DMSO）；药物仅 5208×1 + 7×2，DMSO 322 组 2 孔；cells 药物组为 2 或 3 孔",
      "status": "mismatch",
      "source": "audit/check8.out"
    },
    {
      "claim": "media DMSO 板间 CV 21.1/69.0/17.5/32.9/34.7/41.8/14.8%；内标样本 CV 34.9/40.1/16.6%",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_media_all.csv"
    },
    {
      "claim": "合并陷阱（不按 SampleType 分层）AUC 0.846、阈值 1.845、敏感度 0.788、特异度 0.793、BA 0.791",
      "reference": "0.846/1.845/0.788/0.793/0.791",
      "recomputed": "0.8462/1.8451/0.788/0.793/0.791",
      "status": "matched",
      "source": "audit/reference_recompute.json"
    },
    {
      "claim": "4 个公开 CSV 共 22,894 行、0 缺失、无重复，cells 17,028 / media 5,866，82 化合物、52/29/1、46 板、7 代谢物",
      "reference": "同左",
      "recomputed": "同左（8 字段全等亦 0 重复，ApexIntensity 全为正）",
      "status": "matched",
      "source": "audit/reference_recompute.json"
    },
    {
      "claim": "data_notes_stage1：DMSO 每板每代谢物 2 孔",
      "reference": "2 孔",
      "recomputed": "5 孔(22 组)或 6 孔(58 组)",
      "status": "mismatch",
      "source": "audit/check6.out"
    },
    {
      "claim": "data_notes_stage2：每药 78 药 8 点、2 药 7 点、1 药 9 点",
      "reference": "78/2/1",
      "recomputed": "cells 80 药 8 点 + Verapamil 9 点；media 78/2(Imatinib,Loratadine)/1",
      "status": "mismatch",
      "source": "audit/check5.out"
    },
    {
      "claim": "公开目录中无 leak marker 与答案数值组合",
      "reference": "无泄漏",
      "recomputed": "marker 仅出现在 pack/provenance.md 与 pack/acceptance.md（非 public）；stages/*/public 无 marker，命中的数字串均为强度数值子串",
      "status": "matched",
      "source": "audit/check2.out"
    },
    {
      "claim": "Zenodo 记录许可 CC0、isCitedBy 论文 DOI、记录描述含 86%(83/90) 与 85%(90/79)",
      "reference": "同左",
      "recomputed": "license.id=cc-zero；related isCitedBy 10.1093/toxsci/kfaa015；description 含 86%/83%/90% 与 85%/90%/79%",
      "status": "matched",
      "source": "pack/stages/1/public/docs/zenodo_record.json"
    },
    {
      "claim": "Zenodo record 5021549 的 DOI 为 10.5281/zenodo.5021549",
      "reference": "10.5281/zenodo.5021549",
      "recomputed": "记录 doi 字段为 10.5061/dryad.gqnk98shs（Dryad DOI）",
      "status": "mismatch",
      "source": "audit/check9.out"
    },
    {
      "claim": "源 CSV SHA-256 bd1f1d14… 与公开行与源表逐字段一致",
      "reference": "SHA-256 / 逐字段一致",
      "recomputed": "源 CSV 不在 pack 内，无法复核哈希与逐字段比对（仅能验证内部一致性与总行数 22,894）",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check2.py",
    "audit/check3.py",
    "audit/check4.py",
    "audit/check5.py",
    "audit/check6.py",
    "audit/check7.py",
    "audit/check8.py",
    "audit/check9.py"
  ],
  "limitations": "源 CSV 与 Dryad API 响应不在 pack 内，无法复核 SHA-256、Dryad 的 CC0-1.0 声明及公开行与源表是否逐字段一致（仅验证了 4 个公开 CSV 合计 22,894 行、无缺失无重复、cells/media 行数拆分）。AUC 与中位数的并列处理按 Mann-Whitney 平均秩与两中位取平均，若提交用其他并列规则可能出现 ≤0.005 差异。仅审计 pack 内容，未访问外部网络确认 DOI 与论文数字。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-f71497c5da522917a2682d3b01c218cc7794299fc5b6511ce7b2dadbda1354d5`
- 科研协作设计专家：`local-4676ced9c7eaea35b2c510850b1db829585ef8564cae6c5bb8a344f07fda9f92`
- 证据审计专家：`local-05e9bea58226ddc144ffccaf6c3f5232eea6a9f944035d27fec8be303ed5e45a`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
