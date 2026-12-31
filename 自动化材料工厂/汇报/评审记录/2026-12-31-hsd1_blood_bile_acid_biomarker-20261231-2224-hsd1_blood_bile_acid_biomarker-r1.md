# 题包评审报告：hsd1_blood_bile_acid_biomarker / 20261231-2224-hsd1_blood_bile_acid_biomarker-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2026-12-31T22:27:33+08:00 · 完成：2026-12-31T22:27:33+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 68.75 | revise | 数据来源与参考答案扎实，数值经抽查与公开 CSV 一致且反证意识强；但题面对 11β-HSD1 与 7-氧代石胆酸的底物/产物关系写反并自相矛盾，加之下限值 0.04 的作用、胆汁酸单位缺失和尿样本量/基质口径与公开表不一致，需修订后再用。 |
| 科研协作设计专家 | 90.0 | pass | 三阶段从横断面到配对干预再到独立复现+绝对浓度分解+暴露–反应，递进真实且证据能推翻中段结论，验收数字可复算；主要缺点是 goal 过早透露结论、略偏填空题，以及个别 p 值实现的容忍范围未写清。 |
| 证据审计专家 | 93.75 | pass | 参考答案全部核心数值、配对口径、联表与审计发现均可由公开 CSV 独立复现（约 60 项核对，绝大多数逐位吻合），仅有两处轻微 p 值口径差异和一处受试者编号范围笔误，无编造或不可追溯引用。 |

- **总分：84.17 / 100**（三角色等权平均，最低角色 68.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 2 | 核心问题真实且可证伪（血浆 GUDCA/G7oxoLCA 比值能否检测 11β-HSD1 药理抑制、相对绝对值与尿读数的位置、是否会被误读为剂量-反应），三阶段递进设计合理，且明确埋了辛普森/分组混杂与“比值优于绝对值”的反证点。但机制叙述有明显学科错误且自相矛盾：11β-HSD1 的经典反应是把 7-氧代胆汁酸（7oxoLCA）还原为 7α/7β-羟基胆汁酸（CDCA、UDCA），因此 G7oxoLCA 是酶反应的底物，GUDCA 才是产物；任务文档把 G7oxoLCA 说成“11β-HSD1 作用的产物类胆汁酸”，又把比值称为“底物/产物比值”，并推导“抑制剂使产物升高故比值下降”——按它自己的说法（产物升高）比值应当上升，逻辑与生化方向双重不符。结论方向（比值下降）恰好正确，但机制解释把专家会立刻指出的错误固化进了题面。 | pack/task.md#L5（“G7oxoLCA 是 11β-HSD1 作用的产物类胆汁酸，抑制剂使其升高，故‘底物/产物’比值应当下降”）; pack/stages/1/public/data/README.md#L32（较谨慎的表述：“G7oxoLCA 是 11β-HSD1 作用相关的氧代胆汁酸，抑制剂预期使其升高”，与 task.md 不一致）; pack/private/reference.md#L142-L154（比值下降由 G7oxoLCA 升高驱动；GCDCA/G7oxoLCA 作为“产物/底物”同向下降，正说明 G7oxoLCA 是底物） |
| 量纲、单位与条件 | 25 | 3 | 干预条件完整：队列 A 健康男性、20 mg prednisolone qd + 400 mg AZD4017（或安慰剂）bid × 7 天、NCT 编号、晨采血、Visit.2/Visit.4 明确；队列 B 女性 IIH、400 mg bid × 12 周、Pre/Post 明确；药物浓度列标注为 `AZD4017 uM`，并明确 `0.05` = LLOD/2 替换值、Active 12 周范围 115.76–483.51 µM（与 CSV 逐行核对一致）。扣分点：胆汁酸绝对浓度（GCDCA/GUDCA/G7oxoLCA）在所有公开 README 中均未给单位，仅写“单位按原表”，而比值分析、暴露-反应与 AUC 都以“绝对浓度”为核心卖点，无单位则该分解的物理含义不完整；另外 G7oxoLCA 的最小值恰为 0.04 且在大量行中重复出现（队列 A 血清基线 15 个 Active 中 6 个为 0.04，队列 B 基线多个 0.04/0.05），明显是量测下限/两位小数截断值，但 README 与参考答案都未像对待 AZD4017 `0.05` 那样注明，导致“+1525% / +2344%”这类百分比变化的量纲基础不清。 | pack/stages/3/public/data/README.md#L20-L23,L38-L41,L47（胆汁酸浓度“单位按原表”，仅 `AZD4017 uM` 标注 µM 与 LLOD/2）; pack/stages/3/public/data/cohort_a_serum_abs.csv#L16-L30（G7oxoLCA 连续多行为 0.04）; pack/stages/3/public/data/cohort_b_plasma.csv#L2,L7,L10,L14,L17,L45（G7oxoLCA 0.04 基线多例）; pack/stages/2/public/data/README.md#L19-L21（剂量、频次、疗程、NCT 号完整） |
| 对照与可比性 | 25 | 3 | 对照与可比性设计总体到位：随机双盲安慰剂对照、按 Participant 个体前后配对、臂内 Wilcoxon + 组间 Mann-Whitney 同时给出、尿 cortisol/cortisone 作为特异性阴性对照、明确禁止 60 行/56 行当独立样本、禁止两队列合并；审计项（S19/S102 单次访视、S05 Serum 异常基质、`ID` 非受试者键、T16 缺失、`Pre-Teatment` 拼写、AZD4017 与原始 4_5 表 2.38 倍单位差异）都写明。扣分点：S05 的基线样本是 Serum、12 周样本是 Plasma，却被纳入 Placebo 可配对 n=12 的配对变化里——同一对配对内部基质不一致，参考答案只要求“标注”而未做排除或敏感性分析；此外同一组尿值 363/60/67/0.35/1.67/0.17 同时出现在队列 B 的 S05 基线、S22 基线与 S22 12 周（原表缺失值填补特征），公开表无空值而参考答案却报尿液检验 n=14/n=11，说明填补/缺失口径未被识别，配对可比性存在未言明的不对称。两队列基质（血清 vs 血浆）、人群与背景治疗（是否并用 prednisolone）差异已有声明，可接受。 | pack/stages/3/public/data/cohort_b_plasma.csv#L26,L34,L46（S22 Pre、S05 基线、S22 Post 尿栏数值完全相同）; pack/stages/3/public/data/cohort_b_plasma.csv#L34 与 #L46（S05 基线 Sample Type=Serum，12 周为 Plasma）; pack/private/reference.md#L102-L105,L124-L125（S05 仅标注；尿比值 Wilcoxon 标 n=14/n=11）; pack/acceptance.md#L9,L32-L33（禁止合并、要求审计单次访视与基质异常） |
| 数据与结论一致性 | 25 | 3 | 参考答案数值与公开 CSV 实测高度一致：抽查验证队列 A 基线 Active 均值 491.62/Placebo 642.60（逐行求和复算无误）、基线中位 455.4 与极值 121.57/2200.03 匹配、队列 B GUDCA 基线与终点分布、队列 A 血清 G7oxoLCA 均值 0.127→3.249、Active 中位百分比 +2343.75%、Active 12 周 AZD4017 中位 232.53 与范围 161.04–408.53 均可复算；结论克制且有反证意识（否定“比值优于绝对浓度”“剂量-反应”“所有 X/G7oxoLCA 比值均复现”“血替代尿”），并交代人群/样本量/无临床终点等外推边界。扣分点：G7oxoLCA 基线 0.04 下限使 +1525%/+2344% 的百分比变化对分母极度敏感且未被声明，属把被截断数据当连续实测值汇报；队列 A 血清 GUDCA Active 中位 +73%（p=0.055）与 task.md 中“GUDCA 基本不变”的措辞略有落差（组间 p=0.43 成立，但臂内趋势不该忽略）；另尿液检验 n=14/n=11 与公开表 15/12 全无缺失不符。未发现编造或答案泄漏（内部标记放在 private/reference.md 属正常，不进入公开阶段）。 | pack/stages/1/public/data/cohort_a_baseline.csv#L2-L31（可复算 Active/Placebo 基线均值、中位与极值）; pack/stages/3/public/data/cohort_a_serum_abs.csv#L16-L30,L45-L59（G7oxoLCA 0.04 基线 → 中位百分比 +2343.75% 的分母来源）; pack/private/reference.md#L135-L142,L158-L165（数值复算一致；暴露-反应组内 r≈0 的描述与 CSV 一致）; pack/task.md#L16（“GUDCA 基本不变” vs 队列 A 血清 Active +73%） |

关键问题：
- [major] 机制叙述把底物/产物写反：G7oxoLCA 是 11β-HSD1 还原反应的底物（7-氧代-LCA → CDCA/UDCA），GUDCA 才是产物，比值 GUDCA/G7oxoLCA 是产物/底物；task.md 却称 G7oxoLCA 为“11β-HSD1 作用的产物类胆汁酸”并把比值叫“底物/产物”，还据此推出“产物升高→比值下降”，逻辑与生化方向同时矛盾。（证据：pack/task.md#L5；对照 pack/stages/1/public/data/README.md#L32 与 pack/private/reference.md#L142-L154（GCDCA/G7oxoLCA 与 GUDCA/G7oxoLCA 同向下降，正说明 G7oxoLCA 是共同底物）；建议：改写为：11β-HSD1 将 7-氧代石胆酸（G7oxoLCA）还原为 CDCA/UDCA；抑制后底物 G7oxoLCA 蓄积，故产物/底物比值（GUDCA/G7oxoLCA、GCDCA/G7oxoLCA）下降。）
- [minor] G7oxoLCA 绝对浓度存在明显下限/截断值 0.04（大量行精确重复），但公开 README 与参考答案只把 AZD4017 的 0.05 标为 LLOD/2，未标注 G7oxoLCA 的 0.04；据此计算的中位百分比变化（+1525%/+2344%）与部分基线比值被截断值主导。（证据：pack/stages/3/public/data/cohort_a_serum_abs.csv#L16-L30（6/15 Active 基线为 0.04）；pack/stages/3/public/data/cohort_b_plasma.csv#L2,L7,L10,L14,L17；pack/private/reference.md#L120,L135；建议：在 stages/3/public/data/README.md 注明 0.04 为 LLOD/2 或最低可报值，并在参考答案中以绝对变化/AUC 为主、把百分比变化标为对截断敏感的描述量。）
- [minor] 胆汁酸绝对浓度单位缺失（README 仅写“单位按原表”），无法核对绝对浓度与暴露-反应分析的量纲；同时未说明 28_2 与 4_5 表间 µg/mL 与 µM 的换算关系对绝对浓度的影响。（证据：pack/stages/3/public/data/README.md#L20,L38,L47；pack/provenance.md#L37；建议：补上原表胆汁酸浓度单位（µmol/L 或 ng/mL），或明确说明只做表内相对比较并给出不可跨表比较的理由。）
- [minor] 队列 B 尿比值检验样本量与公开表不符（参考报 Active n=14 / Placebo n=11，公开 CSV 无缺失应为 15/12），且原表存在整行重复的尿值（363/60/67/0.35/1.67/0.17 出现在 S05 基线、S22 基线与 S22 12 周），提示原表做了缺失填补；S05 的 Serum 基线也被纳入 Placebo 配对并用于比值/浓度变化。（证据：pack/stages/3/public/data/cohort_b_plasma.csv#L10,L26,L34,L46；pack/private/reference.md#L102-L105,L124-L125；建议：更正 n 并说明原表缺失填补；对 S05（Serum 基线↔Plasma 终点）做排除的敏感性分析或将其从配对分析中剔除。）
- [minor] README 与部分说明称队列 A 受试者代码为 T01–T30，实际 CSV 标签为 T01–T32 且有缺号（无 T24、T27），与“30 人、随机 15/15”并存时会产生核对歧义。（证据：pack/stages/1/public/data/README.md#L9,L25；pack/stages/1/public/data/cohort_a_baseline.csv#L2-L31；建议：改为“受试者代码 T01–T32（30 个唯一值，含缺号）”，消除行数与标签区间不一致。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是真正的认识论递进而非换参数重复：阶段 1 只有横断面分布与相关，明确只能回答“相关多强、随机化是否均衡”；阶段 2 引入同一个体的前后配对，把问题从“横断面相关”升级为“能否检测干预效应与特异性”；阶段 3 再加独立队列复现、绝对浓度分解（分子 GUDCA vs 分母 G7oxoLCA）、AUC 判别力比较与暴露–反应，问题层层不同（分布→效应→机制归因与判别/剂量解释）。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 3 | 新增数据确实能推翻前面看似成立的结论：阶段 2 看似支持血比值，阶段 3 用 G7oxoLCA 绝对浓度 AUC 更高、队列 B 的 GCDCA/G7oxoLCA 比值不显著、合并相关为分组混杂（Active 组内 r≈0）来纠偏，属于真正会让研究者改假设的“反差证据”。扣分点是提法过于“填空化”：阶段 2 goal 已预先告知“组间分离会制造相关”，阶段 3 goal 直接点名要否定“比值优于绝对浓度”“剂量–反应”“第二条比值也显著”，研究者被直接指点结论，主动追问与自查的空间被压缩。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 全部数据以 CSV 公开给到，列含义、配对键（Name）、审计陷阱线索（单次访视、S05 Serum、Pre-Teatment、ID 非受试者键、T16 缺失）在 README 中说明；所需统计（中位/IQR、Spearman、Wilcoxon 精确、Mann-Whitney、AUC 胜率、按 Name 联表）都能用通用 Python 工具在有限轮次内完成，产物定义（报告、代码、证据 CSV）清晰。审计陷阱多但都有可判定答案，不依赖额外数据或外部工具。 | pack/stages/3/public/data/README.md; pack/stages/3/goal.md; pack/stages/2/public/data/README.md |
| 验收条件可检查性 | 20 | 4 | 验收清单把结论落成可核对的数字、样本量、方法、口径与否定性断言（如阶段 2 中位 −459.9/−95.1%、15/15，组间 p≈0.015；阶段 3 G7oxoLCA AUC 0.96/0.98 vs 比值 0.83/0.81、合并 r≈−0.74/组内 r≈0、GCDCA 比值 p≈0.13 不得宣称复现），并单列“越界/关键错误”判定，能直接对应报告段落、证据 CSV 行与代码输出。仅两处小瑕：阶段 3 条目里“Wilson/Mann-Whitney”疑为 Wilcoxon 笔误；“≈” 未说明精确/渐近 p 与并列处理允许的偏差带，严格实现可能落在容忍边缘。 | pack/acceptance.md; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 具体内容高度特异（11β-HSD1 抑制剂 AZD4017 的血 GUDCA/G7oxoLCA 候选标志物、两独立队列、绝对浓度分解、暴露饱和与辛普森悖论），与常见“估计组间效应”类题不同，且以否定性结论（比值不比绝对值优、无剂量–反应）收尾。但“基线→配对→独立队列+审计陷阱（单次访视、基质异常、联表键、漏受试者）”的结构模板在同批题包中可能被复用，区分度主要靠数据集而非任务范式，故给 3 分。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md |

关键问题：
- [minor] 各阶段 goal 预先把待否定的结论写明（如“为什么合并两组后相关变强不能当作有效性证据”“数据是否支持比值比绝对浓度更好”），把科研追问变成填空，削弱多轮协作中真发现–纠偏的体验（证据：pack/stages/2/goal.md 第 4/5 步；pack/stages/3/goal.md 第 4/5/6 步；建议：把结论性提示改为中性要求（如“比较基线与终点相关并解释差异来源”“比较各指标判别力并给出你的解释”），把判定保留在 acceptance 中）
- [minor] acceptance 中“Wilson/Mann-Whitney”疑为笔误（应为 Wilcoxon 符号秩），且阶段 3 多处关键 p 值（0.0031、5e−05、0.0037）依赖精确置换与并列处理，验收未说明允许的精确/渐近差异范围（证据：pack/acceptance.md 第 34 行；pack/private/reference.md 第 127/140 行给出精确与渐近两套 p；建议：明确写“Wilcoxon 符号秩（精确）”，并注明组间/臂内 p 允许精确与并列校正渐近两种实现（以效应方向与显著性判定为准））

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用纯标准库脚本从公开 CSV 重算：阶段1分布（均值、标准差、中位数、Q1、Q3、极值）逐位吻合，Spearman r/p 全部吻合；阶段2、阶段3的配对均值、变化中位数、中位百分比变化、应答者计数、臂内 Wilcoxon 精确 p、组间 MWU 的 U 与 p、AUC、暴露相关和浓度描述量绝大多数与参考值逐位一致（如 15/15、−95.06%、0.0145、0.8278、0.9810、−0.7413、9.7e−6、287.385、244.02、115.76–483.51）。仅队列 B 的 G7oxoLCA 组间 MWU p（参考值 5.1e−5，重算并列校正并连续性校正为 5.62e−5，不做连续性校正为 4.77e−5）和两处标注为“渐近/渐近+连续性校正”的 p 存在末位口径差异（0.130 对 0.1367、0.000208 对 0.000226），不影响方向与显著性。 | pack/stages/1/public/data/cohort_a_baseline.csv; pack/stages/2/public/data/cohort_a_paired.csv; pack/stages/3/public/data/cohort_b_plasma.csv; pack/stages/3/public/data/cohort_a_serum_abs.csv; audit/verify_reference.py; audit/verify_output.txt |
| 引用可追溯 | 25 | 3 | 引用高度具体且可逐条核对：每阶段给出文件、列名、配对 n、特定样本（S05 为 Serum、S19/S102 仅基线、T16 对应 JTserum31/32）、拼写 Pre-Teatment、LLOD/2 的 0.05、ID 非受试者键等，全部核实成立；Treatment/Group/Visit 计数逐一吻合。唯一错误是阶段 1 审计条目写 Participant 为 T01–T30，实际为 T01–T32 且缺 T24、T27（README 同样误写），属轻微标识符范围错误，不影响按人配对。 | pack/private/reference.md:13; pack/stages/1/public/data/cohort_a_baseline.csv; pack/stages/3/public/data/cohort_b_plasma.csv; pack/stages/3/public/data/cohort_a_serum_abs.csv; audit/verify_output.txt |
| 数据完整性 | 20 | 4 | 行×列（30×27、60×27、56×20、58×18）、缺失、重复与唯一键全部符合 provenance：四文件均无一空单元格、无一重复行；阶段1文件是阶段2 Visit.2 子集且 0 单元格差异；阶段2与队列A血清表比值列按 Name 一致（最大相对偏差 3.4e−4，两位小数舍入）；ID/Name 唯一性、58/58 可联接、29 人（15/14）、T16 缺失、0.05 为 LLOD/2 替换值（12 周 Placebo 12/12、基线 29/29）均核实。补充观察：用两位小数绝对浓度重算 GUDCA/G7oxoLCA 比值与比值列最大相对偏差 11.8%（低值舍入），参考稿未声称可重建，建议注明。 | pack/provenance.md; pack/stages/3/public/data/README.md; pack/stages/2/public/data/README.md; audit/verify_reference.py; audit/verify_output.txt |
| 来源与许可 | 15 | 4 | DOI 10.1111/bph.16251、Zenodo 8403032（10.5281/zenodo.8403032）、发布日期 2023-09-23、CC-BY-4.0 许可、数据-论文派生关系、源文件名前缀、SHA256SUMS 完整性说明与派生操作均明确；已知口径差异（metadata n=29 与表 30 人、Pre-Teatment 拼写、Serum 单样本、S19/S102、T16 缺失、AZD4017 uM 与 4_5.csv 单位量级差约 2.38 倍）在 provenance.md 逐条列出。涉及 Zenodo/许可/校验和的原始证据无法在 pack 内回查，但文档自身一致完整。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/README.md; pack/stages/3/public/data/README.md |
| 不确定性与局限 | 10 | 4 | 不确定性表述准确克制：明确 p 值仅作描述性证据、未做多重校正、样本量小（配对 12–15）、两队列人群/性别/干预时长不同不可合并、终点相关升高由组间分离造成不能当作替代性证据、0.05 为 LLOD/2 非实测、暴露范围上方效应可能饱和、不能推断剂量–反应、无临床终点与长期安全性、需外部证据；对 S05、S19、S102、T16、单位与拼写不一致均标注。 | pack/private/reference.md:88-93; pack/private/reference.md:156-175; pack/provenance.md |

关键问题：
- [minor] 阶段 1 审计条目写受试者代码为 T01–T30，实际基线表含 30 名受试者但代码为 T01–T32 且缺 T24、T27（证据：cohort_a_baseline.csv Participant 唯一值：T01–T23、T25、T26、T28–T32（30 个）；reference.md:13 与 stages/1/public/data/README.md:9 均写 T01–T30；建议：改为“30 名受试者，代码 T01–T32（缺 T24、T27）”或只写“30 个唯一 Participant”）
- [minor] 并列值情形下组间 Mann-Whitney p 值的计算口径不一致，部分无法精确复现：队列 B G7oxoLCA 参考 p=5.1e−05，重算为 5.62e−05（并列校正+连续性校正）或 4.77e−05（无连续性）；队列 B GCDCA/G7oxoLCA 的 0.130 与队列 A 血清 GCDCA/G7oxoLCA 的 0.000208 对应不做连续性校正（0.1367、0.000226 为连续性校正），与文中其他处“渐近+连续性校正”标注不一致（证据：audit/verify_output.txt: MWU change G7oxoLCA (B) asym_p=5.62419e-05 ties=True；MWU change GCDCA.G7oxoLCA.ratio (B) asym_p=0.136686（无连续性≈0.130）；血清 GCDCA asym_p=0.000226128，精确 6.81548e-05 与参考 6.82e−05 吻合；建议：在方法说明统一注明并列与连续性处理规则；或统一报告置换/精确 p）
- [minor] 公开比值列与用两位小数绝对浓度相除的结果最大相对偏差 11.8%（低值舍入），读者若自行重建比值会出现分歧（证据：audit/verify_output.txt: cohort_b/cohort_a_serum ratio vs GUDCA/G7oxoLCA max_rel_dev=0.118；建议：在数据说明或报告中注明：比值列来自原始未舍入数据，不应由表中两位小数浓度重算）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1：30 行、30 人、全部 Visit.2、Active/Placebo 各 15、比值列无缺失无非正值",
      "reference": "30/30/Visit.2/15-15/无缺失",
      "recomputed": "30/30/Visit.2/15-15/missing=0 nonpos=0",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段1 分布：GUDCA 比值均值 567.109、SD 424.913、中位 455.375、Q1 300.292、Q3 675.164、极值 121.5692–2200.0274；GCDCA 均值 4063.570；尿 aTHF 比值 0.943/0.305/0.894/0.737/1.150/0.4777–1.8639",
      "reference": "见 reference 表",
      "recomputed": "567.109010/424.913487/455.375429/300.291963/675.163815/121.569185–2200.027376；4063.570169；0.943208/0.305415/0.893764/0.737089/1.149668/0.477736–1.863856",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段1 Spearman：0.3815(p=0.0375)、0.2681(p=0.1521)、0.5671(p=0.00108)，n=30",
      "reference": "0.3815/0.0375；0.2681/0.1521；0.5671/0.00108",
      "recomputed": "0.3815/0.03749；0.2681/0.1521；0.5671/0.001084",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段1 基线 MWU：GUDCA U=107 p=0.8381；GCDCA U=118 p=0.8381；尿 U=80 p=0.1873",
      "reference": "107/0.8381；118/0.8381；80/0.1873",
      "recomputed": "U1=107 p=0.838135；U1=118（U_min=107）p=0.838135；U1=80 p=0.187268",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段1 受试者代码 T01–T30",
      "reference": "T01–T30",
      "recomputed": "T01–T23,T25,T26,T28–T32（30 个；缺 T24、T27）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/cohort_a_baseline.csv"
    },
    {
      "claim": "阶段2：60 行、30 人每人 2 访视、无缺失；Active/Placebo 各 15",
      "reference": "60/30/2/none/15-15",
      "recomputed": "60/30/2 visits each/0 empty cells/15-15",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段2 配对：GUDCA 比值 Active 均值 491.622→29.353、中位变化 −459.925、−95.06%、15/15、Wilcoxon p=6.1e−05；Placebo 642.596→539.964、−104.335、−21.80%、4/15、p=0.5995",
      "reference": "同左",
      "recomputed": "491.622/29.3525/−459.925/−95.0601%/15-15/6.10352e−05；642.596/539.964/−104.335/−21.8023%/4-15/0.599487",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段2 其余配对：GCDCA 比值 Active −3014.53/−91.08%/15/15；尿 aTHF Active −0.751/−91.95%/15/15，Placebo +0.061/+12.69%/0/15；尿 THF/THE Active −90.85%、Placebo p=0.3303；Cortisol/Cortisone Active p=0.5995、Placebo p=0.3591、组间 p=0.1736",
      "reference": "同左",
      "recomputed": "−3014.53/−91.0812%/15-15；−0.751/−91.9524%/15-15，+0.06062/+12.6896%/0-15；−90.8486%、0.330261；0.599487/0.359131/0.173609",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段2 组间变化 MWU：U=54 p=0.0145；U=32 p≈0.0009（精确 0.00048）；U=0 p≈3.4e−06（精确 1.3e−08）；U=13 p≈4.0e−05（精确 4.8e−06）；U=79 p=0.1736",
      "reference": "同左",
      "recomputed": "54/0.0145192 exact；32/0.000905849 asym，0.000478141 exact；0/3.39182e−06 asym，1.28935e−08 exact；13/4.01997e−05 asym，4.80926e−06 exact；79/0.173609",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "阶段2 相关：基线 0.3815(0.0375)、终点 0.8340(≈1e−8)、全 60 行 0.6965(6.4e−10)",
      "reference": "同左",
      "recomputed": "0.3815/0.03749 n=30；0.8340/1.035e−08 n=30；0.6965/6.409e−10 n=60",
      "status": "matched",
      "source": "pack/stages/2/public/data/cohort_a_paired.csv"
    },
    {
      "claim": "队列 B 审计：56 行×20 列、29 人、Treatment 32/24、Group 17/15/12/12、Plasma 55+Serum 1（S05 Placebo Pre）、Time 29 Pre-Teatment/27 Post、Visit 29/27、S19/S102 仅基线、可配对 27（15/12）",
      "reference": "同左",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 A 血清表审计：58 行×18 列、58 唯一 Name/ID（ID 每行唯一）、全 Serum、Visit 29/29、Group 15/15/14/14、Treatment 30/28、按 Name 58/58 联接 29 人（15/14）、T16 缺",
      "reference": "同左",
      "recomputed": "全部一致；缺 JTserum31/32 属 T16",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "队列 B 复现：GUDCA 比值 Active −508.14/−95.41%/15-15/p=6.1e−05，Placebo −61.73/−2.42%/1-12/p=0.7334；组间 U=31 p=0.0031",
      "reference": "同左",
      "recomputed": "−508.14/−95.4053%/15-15/6.10352e−05；−61.73/−2.42068%/1-12/0.733398；U1=31 exact 0.00309436",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 B G7oxoLCA Active +2.16/+1525%、p=6.1e−05，组间 U=173 p=5.1e−05；GUDCA 组间 U=74 p=0.456；GCDCA 比值组间 p=0.130（渐近；精确 0.1385）；尿比值 U=10.5 p=0.0001",
      "reference": "同左",
      "recomputed": "+2.16/+1525%/6.10352e−05；U1=173 asym 5.62419e−05（并列，无连续性 4.77e−05）；U1=74 exact 0.455864；U1=59 精确 0.138536，渐近连续性 0.136686；U1=10.5 asym 1.15266e−04",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 A 血清：G7oxoLCA Active +2.30/+2343.75%/p=6.1e−05，Placebo +0.055/+42.78%/p=0.5328，组间 U=206 p≈1e−05；GUDCA Active +20.59/+73.12%/p=0.0554，Placebo p=0.9515，组间 U=124 p=0.425；比值 U=40 p=0.0037；GCDCA 比值 U=20 p=0.000208（精确 6.82e−05）",
      "reference": "同左",
      "recomputed": "+2.3/+2343.75%/6.10352e−05；+0.055/+42.7778%/0.532837；U1=206 asym 1.13934e−05；+20.59/+73.116%/0.0553589；0.951538；U1=124 exact 0.425262；U1=40 exact 0.00370442；U1=20 exact 6.81548e−05，渐近连续性 0.000226128",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "AUC：队列 B G7oxoLCA 0.9611、尿 0.9417、GUDCA 比值 0.8278、GCDCA 比值 0.6722、GUDCA 0.4111；队列 A 血清 0.9810/0.8095/0.9048/0.5905",
      "reference": "同左",
      "recomputed": "0.9611/0.9417/0.8278/0.6722/0.4111；0.9810/0.8095/0.9048/0.5905",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "暴露–反应：合并 12 周 r=−0.7413 p=9.7e−06 n=27；Active r=−0.0036 p=0.990 n=15；Active 浓度 vs G7oxoLCA r=0.0857 p=0.761；Placebo 12 周 0.05 12/12；基线 0.05 29/29；Active 浓度 287.385/122.099/244.02/196.745/393.025/115.76–483.51",
      "reference": "同左",
      "recomputed": "−0.7413/9.718e−06/27；−0.0036/0.9899/15；0.0857/0.7613/15；12/12；29/29；287.4/122.1/244.02/196.7/393.0/115.76–483.51",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "队列 A 血清 Visit.4：Active 浓度中位 232.53（n=15，161.04–408.53），Active 内 r=0.1643(p=0.558)/r=0.425(p=0.114)，全部 V4 r=−0.7719(p=9.4e−07)",
      "reference": "同左",
      "recomputed": "232.53（15，161.04–408.53）；0.1643/0.5585；0.4250/0.1143；−0.7719/9.423e−07",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_a_serum_abs.csv"
    },
    {
      "claim": "队列 B 基线血–尿相关 r≈−0.39",
      "reference": "−0.39",
      "recomputed": "−0.3945 p=0.03418 n=29",
      "status": "matched",
      "source": "pack/stages/3/public/data/cohort_b_plasma.csv"
    },
    {
      "claim": "阶段1 文件是阶段2 的 Visit.2 子集（值未改）；阶段2 与血清表比值列按 Name 一致",
      "reference": "provenance 派生说明",
      "recomputed": "0 个单元格差异；max rel dev 3.4e−4",
      "status": "matched",
      "source": "pack/provenance.md"
    },
    {
      "claim": "AZD4017 uM 与原始 4_5.csv 的 µg/mL 列量级差约 2.38 倍；source_card/SHA256SUMS/Zenodo 元数据",
      "reference": "provenance.md",
      "recomputed": "pack 内不含 source_data/，无法重算",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "只用纯标准库（csv/math/itertools）实现秩、Spearman 及 t 分布 p、Wilcoxon 精确符号翻转枚举、Mann-Whitney 精确 DP（与暴力枚举在 3 组小样本上交叉验证通过）和置换检验，故方法约定差异（Wilcoxon 与 MWU 的双侧定义、并列时是否连续性校正）会影响 p 值末位；未用 scipy/pandas 做第三方交叉验证。含并列的 MWU（G7oxoLCA 与尿比值）只能给渐近 p，无法精确复现参考的 5.1e−5。pack 不含 source_data/、来源卡与 Zenodo JSON，DOI/许可/校验和与 4_5.csv 量级差等来源声明仅能核对 pack 内部文档一致性。输出见 audit/verify_output.txt。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-328093742b33aebf3272a7be4fe417e2266e9bb3cef599cd849e1154da1647b0`
- 科研协作设计专家：`local-338657ab3cff9f2ca06ff749bf0445892b2508bdd4aff0e49aec845446a8ce8b`
- 证据审计专家：`local-395fe4ec0872adbbb04883aba4cc02c7e6f89be87647bbd898c7dc94324edd66`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
