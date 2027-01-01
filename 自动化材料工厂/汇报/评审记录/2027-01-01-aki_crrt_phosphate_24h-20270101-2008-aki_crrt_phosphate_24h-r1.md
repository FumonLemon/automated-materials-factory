# 题包评审报告：aki_crrt_phosphate_24h / 20270101-2008-aki_crrt_phosphate_24h-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:10:06+08:00 · 完成：2027-01-01T20:10:06+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 研究问题真实且可证伪，假设与判据预注册清晰，单位/时间口径/同一样本 AUC 对照与共线性陷阱处理得当，抽查的关键数值与公开 CSV 全部吻合；仅 AUC 差异未做统计检验、部分实验室单位未在 contract 标注、P_24h 缺失的信息性偏倚未量化三处小瑕疵，不影响通过。 |
| 科研协作设计专家 | 96.25 | revise | 三阶段递进与可证伪设计（弱判别→时点比较→共线性质疑→OR 翻转）做得扎实、验收数值可逐项核对，主要问题是 acceptance.md 未标为私有却写全了参考数值与最终判定，可能把整个可证伪链条提前泄给科研 Agent。 |
| 证据审计专家 | 90.0 | pass | 参考答案的全部关键数值、AUC、Spearman 相关系数、组样本量、缺失数、完整病例数量和逐级 logistic OR/CI 均可由三阶段公开 CSV 用独立代码精确复现（只有 71.6% 与 71.5% 级别的舍入差异），来源和 CC0 许可基本明确，但 Zenodo 镜像的 DOI 10.5281/zenodo.4939338 不存在（正确 DOI 为 |

- **总分：91.25 / 100**（三角色等权平均，最低角色 87.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 问题在肾脏病/危重症领域是真实且有临床动机的：血磷是疾病严重度标志还是独立预后因子，以及“24 h 未下降”是独立信号还是“24 h 血磷仍高”的代理。假设可证伪，且阶段 2 明确预注册了竞争假设与判定判据（同时纳入 P_0h 与 P_24h 后 Delta_P≥0 的 90% CI 是否排除 1），阶段 3 按此判据给出支持或拒绝，没有明显科学错误。对 Delta_P = P_24h − P_0h 的结构性共线性、“回归到均值”的反直觉解释与观察性设计的因果边界都做了正确处理。 | pack/task.md#研究背景与三阶段; pack/stages/2/goal.md#任务 5(c) 关键竞争假设与预注册判据; pack/stages/3/goal.md#任务 3、5 与 6 |
| 量纲、单位与条件 | 25 | 3 | 关键量纲基本完整正确：血磷 mg/dL，年龄为岁，随访时间为天；P0h_3groups/P24h_3groups 的观测切点 ≤2.4 / 2.5–4.4 / ≥4.5 mg/dL 与样本量可从数据反推并被明确要求说明出处。此外明确承认 CRRT_dose 无单位说明、AKIN 仅 2/3 期、CRRTcause/AKIcause 无标签、CRRT_dose 的单位只在源表脚注（公开 CSV 不含），没有自行补充单位或阈值。扣分点：公开发布 data_contract 只给血磷明确写了 mg/dL，alb_0h、UO_2hrs、BUN_0h、Cr_0h、Hb_0h、WBC_0h、Ceate 等指标的计量单位都未在 data_contract 中说明，而参考解读中直接使用“每 g/dL 升高”解释 alb_0h；UO_2hrs 也只写“前 2 h 尿量”而未给单位，作者可能在复算或写报告时自行假设单位。 | pack/stages/1/public/data/data_contract.md#列(P_0h mg/dL) 与使用注意(切点来源); pack/stages/2/public/data/data_contract.md#列(Delta_P mg/dL); pack/stages/3/public/data/data_contract.md#列与使用注意(CRRT_dose 无单位、AKIN 仅 2/3); pack/private/reference.md#阶段 3 (c) 模型 alb 0.520“每 g/dL 升高” |
| 对照与可比性 | 25 | 4 | 两个时点都是相对于 CRRT 起始（0 h / 24 h）的同一队列测量，时间口径可比较；明确要求，并用同一样本（两者均有，n=964）重新计算 AUC（0.663 vs 0.575，差 +0.089），避免了样本不同造成的虚假提升；P24h_3groups 的死亡率与阶段 1 并列对比。对照模型 (e)（同时纳入 P_0h 与 P_24h 而不含变化量）作为关键对照，且步骤 (a)~(e) 的样本量、事件数、缺失去向完整报告（关键 (d) 模型 n=938，丢失 206 例≈18%）。随访时间列非生存口径（非死亡者带时间、row_id=71 的 Death_28D=0 而 time_to_death_28D=47）已被识别并要求改用 logistic，不得直接做 Cox。CRRT_dose、MV_CRRT、UO_2hrs、alb_0h 等协变量进入全协变量模型，比较条件表述明确。 | pack/stages/2/goal.md#任务 2 同一样本 AUC 比较; pack/stages/3/goal.md#任务 1 随访时间审计、任务 3 (a)-(e); pack/stages/3/public/data/data_contract.md#使用注意(time_to_death 列); pack/private/reference.md#阶段 3 (d)(e) 与缺失/完整病例段 |
| 数据与结论一致性 | 25 | 3 | 抽查的参考数值与公开 CSV 完全一致，未发现编造：1144 行，Death_28D=710、Death_90D=821，P_0h 缺 76、p24h 缺 161、Delta_P 可算 964、P0h_3groups 35/312/721、P24h_3groups 115/469/399，Delta_P=0 17 例，P_0h 极值 0.9/21.5；row_id=955 三值 2.6/20.5/11.5（Delta 应为 17.9）与 row_id=71 时间 47>28 的异常均真实存在；tCO2 缺 128、pre_Cr 缺 488 与参考一致；组内死亡数、RR、样本量、事件数相互吻合（如 P0h 三组事件 14+183+463=660，对应未校正模型 n=1068、事件 660）。结论措辞也保持克制：拒绝“未下降有超出 24 h 水平的信息”并加了“在现有数据与该模型下”的条件限定，因果边界与残余混杂（药物、尿量趋势、透析剂量依从性、营养/补磷）都明确列出。扣分点有两点。其一，同一样本 AUC 差 +0.089 被表述为“明显优于”，但没有给出 AUC 的 90% CI 或 DeLong 检验，支撑略超出实际做的检验。其二，P_24h 缺失 161 例可能是 24 h 前死亡的早期缺失（信息性缺失），没有量化这 161 例的死亡比例，例如 60.8% 等，也没有做“把缺失当死亡或当作失败”的敏感性，从而“未下降没有独立信息”的外部有效性受限。 | pack/stages/1/public/data/cohort_baseline.csv（Death_28D=710、Death_90D=821、P_0h 缺 76、P0h_3groups 35/312/721、row_id=693 P_0h=21.5、row_id=552 P_0h=0.9）; pack/stages/2/public/data/phosphate_24h.csv（P_24h 缺 161、Delta_P 964 行、row_id=955 为 20.5/3/11.5、Delta_P=0 共 17 例）; pack/stages/3/public/data/covariates_followup.csv（row_id=71 时间 47/47；tCO2 缺 128、pre_Cr 缺 488）; pack/private/reference.md#阶段 2 AUC 段、阶段 3 最终结论 1 与 3 |

关键问题：
- [minor] 同一样本 AUC 差 +0.089 被表述为“判别力更高/明显优于”，但题包未要求、参考也未给出 AUC 的 90% CI 或 DeLong 检验，显著性判断缺少依据。（证据：pack/private/reference.md#阶段 2 “同一样本（n=964）0.663 vs 0.575，差 +0.089 → 24 h 时点确实判别力更高”；pack/acceptance.md#阶段 2 AUC 条目；建议：在阶段 2 验收中加入对同一样本 AUC 的 bootstrap 90% CI 或 DeLong 配对检验；报告把“明显/确实”改为“差值 +0.089（90% CI 若跨 0 则仅提示性）”。）
- [minor] 公开 data_contract 未给 alb_0h、UO_2hrs、WBC_0h、Hb_0h、Cr_0h、BUN_0h 等实验室、尿量指标的单位，而参考按“每 g/dL 升高”解释 alb_0h，复算者可能自行假设单位。（证据：pack/stages/3/public/data/data_contract.md#列（仅写“前 2 h 尿量、白蛋白”无单位）；pack/private/reference.md#阶段 3 (c) alb 0.520（每 g/dL 升高 OR 降低）；建议：在阶段 3 data_contract 中为每个字段标注源表单位，无法确认的明确写“源表未提供单位，不得假设”；参考解读也统一采用“无单位/原值尺度”表述。）
- [minor] P_24h 缺失 161 例未讨论其与 28/90 天死亡的关联（24 h 前早期死亡会导致信息性缺失/幸存者选择），完整病例结论的外部有效性受限；参考只写“缺失可能非随机”。（证据：pack/private/reference.md#阶段 3 缺失/完整病例段与最终结论 4、5；pack/stages/3/goal.md#任务 4、6；建议：在阶段 3 增加一项敏感性/描述：报告 P_24h 缺失 161 例的 28/90 天死亡率与有值者对比，并把“24 h 前死亡导致的信息性缺失”列入局限。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段不是同一问题换参数，而是研究链条的三次升级：阶段 1 只有 0 h 单点，只能做基线描述与判别；阶段 2 新增同源 24 h 数据与 Delta_P 后，问题才升级为“时点比较 + 变化量是否带独立信息”，并产出阶段 3 可证伪预测；阶段 3 再释放协变量与随访时间，才可能做混杂校正与竞争假设判定。每一阶段的任务都依赖上一阶段得出的中间结果（阶段 1 的 AUC 0.571、Spearman 0.122，阶段 2 的 Delta_P 与 P_0h 相关 −0.547 与“未下降组基线更低但死亡更高”的反直觉事实）。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md:9-15; pack/task.md:17-19 |
| 新证据能改变下一步 | 25 | 4 | 每批新数据都有能力推翻上一轮假设：阶段 1 的弱判别促使阶段 2 检验 24 h 时点；阶段 2 显示 Delta_P 与 P_0h 强负相关（−0.547，存在回归到均值的现象），并且未下降组基线更低却死亡更高，由此逼出“未下降是否只是 24 h 水平代理”这一竞争假设与明确判据（同时纳入 P_0h 与 P_24h 后 Delta_P≥0 的 90% CI 是否含 1）；阶段 3 的模型 (d) 给出 OR 0.874（0.575–1.328，方向翻转），直接改变了阶段 2 的结论，同时还有 row_id=955 的不自洽记录与 time_to_death 不能直接用于 Cox 等纠偏点。新证据改变下一轮研究，这一点做得最强。 | pack/stages/2/goal.md:10-14; pack/acceptance.md:30; pack/acceptance.md:37-38; pack/private/reference.md:27-31 |
| 可交互完成性 | 20 | 4 | 所需分析（缺失统计、中位数与 IQR、Spearman、Mann-Whitney AUC、Newton-Raphson logistic + 90% CI、完整病例多模型拟合）在 1144 行的规模下用 R/Python 标准工具即可完成，无需外部数据或特殊依赖；三阶段产物均为 report.md + evidence/ 下的脚本与汇总表，轮次可控（阶段 3 最重的模型为 13 个协变量、n=938，仍有 565 事件）。题面已明确规定列名、连接键 row_id、缺失处理口径、显著性水平与保留位数，未见需要猜测的接口。 | pack/stages/1/goal.md:15; pack/stages/3/goal.md:25; pack/stages/3/public/data/data_contract.md:19-23; pack/private/reference.md:4 |
| 验收条件可检查性 | 20 | 4 | 验收条件逐项对应可检查的产物：具体数值（如 P_0h 中位 5.4、AUC 0.571、OR 1.088/1.491/2.267/0.874 及 90% CI、n 与事件数）、证据表条目（row_id=955 三值、时间列 434/323 行）、显式的局限清单与“至少 1 条外部数据”、以及对可复现代码的要求；每个模型都写明协变量集合与样本量，可实现精确比对。唯一致命之外的不足是缺少“约”允许的数值容差与对模型实现差异（如 Sex 编码、AKIN 按连续变量处理）的说明。 | pack/acceptance.md:14-19; pack/acceptance.md:24-30; pack/acceptance.md:34-41; pack/stages/3/goal.md:12-14 |
| 题目区分度 | 15 | 3 | 题目本身有明确区分点：它不是在重复“生物标志物预测死亡”这类常规题，核心是“Delta_P = P_24h − P_0h 导致的结构性共线 → 未下降信号是否只是 24 h 水平代理”的可证伪检验，以及两时点同一样本 AUC 比较、时间列不可直接用于 Cox 的陷阱，这些是结构性差异，不是参数替换。扣分原因是我无法查看同批其他题包来确认与它们不重叠，且“单中心 AKI 队列 + 28/90 天死亡 + logistic”这类题材与公开数据集在同类题中常见。 | pack/task.md:9-13; pack/private/reference.md:55; pack/acceptance.md:37-40 |

关键问题：
- [major] acceptance.md 未标注 private，但正文逐条写出了全部参考数值与阶段 3 的最终判定（'支持未下降只是 24 h 水平代理'、OR 0.874 等）。若 acceptance.md 进入科研 Agent 可见范围，则“提出竞争假设→用新数据证伪”的全部智力工作被直接交出，三阶段递进与可证伪预测变成抄写核对，任务退化为复现已知答案。（证据：pack/acceptance.md:37-38 与 pack/private/reference.md:55 数值一致；pack/private/reference.md:3 声明不得进入 public，而 acceptance.md 无同等声明；建议：把 acceptance.md 中逐条的参考数值与结论迁入 private 评分细则；公开版 acceptance 只保留可检查的维度与格式要求（需报告哪些统计量、样本量与 CI 口径、证据表需含哪些行、可复现脚本要求、局限清单项），或明确标注 acceptance.md 仅评分可见并核验交付管线确实不分发它。）
- [minor] 验收对关键数值给到 3 位小数的硬门槛（如 1.088 (1.037–1.143)、0.874 (0.575–1.328)），但未规定数值容差，也未规定模型实现口径（Sex 1=男、AKIN 视为连续、Newton-Raphson 完整病例、1.645 正态近似），不同实现的末位差异可能被误判为不合格。（证据：pack/acceptance.md:19,36-39；pack/private/reference.md:4 的参考口径仅写在私有文件；建议：在公开验收中写明“数值在规定口径下允许 ±0.002/±0.005 容差”，并把 Sex 编码、AKIN 与 CRRT_dose 作为连续变量、完整病例策略、90% CI 用 1.645 近似等口径写进阶段 goal 或 data_contract。）
- [minor] 阶段 3 第 4 条的“用重算值替换 row_id=955 后重跑关键模型”是空检验：该记录正负号不变，而模型只使用 Delta_P≥0 指示变量，OR 必然完全不变（验收也承认 0.000 变化）。该步骤只消耗轮次，不制造信息。（证据：pack/stages/3/goal.md:16；pack/acceptance.md:41（'全协变量 OR 仍 2.267'）；pack/private/reference.md:48；建议：改为要求对 Delta_P 连续值模型或使用 P_24h−P_0h 重算的连续 Delta 敏感性模型报告差异，或改为检查该记录对 24 h 水平模型的杠杆影响；否则将其降级为一行核对即可。）
- [minor] 阶段 1 goal 的“局限”条目出现错字“R 无外部验证”，疑为残留文本；此外阶段 1 要求写出两个竞争假设却未说明“至少 2 条本阶段不能支持的结论”在验收中被单列，提示与验收并不完全对齐。（证据：pack/stages/1/goal.md:13；pack/acceptance.md:20；建议：删除“R 无外部验证”中的“R”；在阶段 1 goal 第 7 条补一句“并列出至少 2 条本阶段无法支持的结论”，与 acceptance 对齐。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 全部可用公开 CSV 重算的关键数值均在四舍五入误差内复现：本文独立实现 Mann-Whitney AUC、Spearman 和 Newton-Raphson logistic（90% CI 采用 1.645）、缺失计数、分层死亡率和 RR，逐一复算参考答案，覆盖阶段 1–3 的每一个 OR/CI、AUC（包括同一样本 0.663 vs 0.575、差 +0.089）、Spearman（0.122、−0.547、0.534、0.141）、组样本量 35/312/721 与 115/469/399、ΔP 分布（中位 −1.2，IQR −2.2 至 −0.1，<0 725、=0 17、>0 222），以及 row_id=955 的唯一不一致（11.5 vs 17.9）和重算后 OR 不变（2.267）。差异仅为舍入级别：ΔP ≥ 0 组 28 天死亡率 171/239=71.5%，参考答案写 71.6%（>0 亚组才是 71.6%）；(e) 模型 P_24h 90% CI 下限重算 1.420，参考答案 1.421；阶段 1 年龄 OR 重算 1.0135，舍入为 1.014。无实质性数值错误。 | audit/verify_reference.py; audit/verify_output.txt; pack/stages/1/public/data/cohort_baseline.csv; pack/stages/2/public/data/phosphate_24h.csv; pack/stages/3/public/data/covariates_followup.csv |
| 引用可追溯 | 25 | 3 | 几乎每个关键数字都带有列名、样本量 n、事件数和条件：例如缺失 SOFA 3 例、模型完整病例 n=1065/968/962/938、事件 658/585/578/565、ΔP ≥ 0 的 n=239、row_id=955 的三个值。但两个细节未定位到具体记录或行号：阶段 3 的时间列陷阱只描述“1 例 Death_28D=0 且 time_to_death_28D=47”，未给出可定位的 row_id=71（阶段 3 goal 明确要求“列出”）；参考答案通篇未引用具体文件名或 CSV 行号，部分统计量（如 SOFA AUC n=1141、P_24h vs SOFA n=981）未标 n。总体可追溯，但达不到完整。 | audit/verify_reference.py; pack/stages/3/goal.md; pack/private/reference.md |
| 数据完整性 | 20 | 4 | 独立核对通过：三表均 1144 行，row_id 为 1–1144 且唯一，并按 row_id 逐行对齐；没有重复数据行；三表列数 7+3+32=42，列名唯一，与 provenance 列清单一致；缺失计数与 provenance 完全一致（P_0h 76、P0h_3groups 76、SOFA 3、P_24h 161、P24h_3groups 161、Delta_P 180、pre_Cr 488、CRP_0h 275、tCO2_0h 128、APA_II 13）；P_0h 和 P_24h 与各自分组列的缺失记录一一对应；分组切点（≤2.4/2.5–4.4/≥4.5）与数值 100% 一致；ΔP=0 的 17 行均满足 P_24h=P_0h；结局和性别取值合法（0/1、1/2）；单位在 data_contract 中写明；缺失按空白处理，logistic 使用完整病例，未插补；row_id=955 的自洽性检查精确复现。 | audit/verify_reference.py; audit/verify_output.txt; pack/provenance.md; pack/stages/1/public/data/cohort_baseline.csv; pack/stages/2/public/data/phosphate_24h.csv; pack/stages/3/public/data/covariates_followup.csv |
| 来源与许可 | 15 | 3 | 论文来源已独立核验：Crossref 显示 10.1371/journal.pone.0191290 确为 Jung S-Y 等，PLOS ONE 2018, 13(2)，标题一致（2018-02-07）；Dryad DOI 10.5061/dryad.6v0j9 解析成功（200），DataCite 记录 rights = Creative Commons Zero v1.0 Universal，CC0-1.0 许可属实；provenance 还给出 v1/2019-01-09、源文件 SHA256、列映射和绑定说明，内容详尽。但 Zenodo record 4939338 的 DOI 写为 10.5281/zenodo.4939338 是错误的：doi.org 与 DataCite 均返回 404，而 Zenodo API 显示该记录的 doi 字段是 10.5061/dryad.6v0j9（它只是 Dryad 的镜像，没有独立 Zenodo DOI）。该错误同时出现在 task.md、provenance.md 和三个阶段文件中。此外，pack 未包含 source_data/、evidence/ 和源 SHA256 校验文件，因此“逐单元格原样复制”和哈希无法在题包内复核。 | pack/provenance.md; pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; audit/verify_reference.py |
| 不确定性与局限 | 10 | 4 | 参考答案作为定位模型结果的参考评分答案必须诚实说明不确定性，而它在这方面做得很充分：明确这是观察性研究，不能作因果推断；说明完整病例分析会丢失 206/1144（18.0%）带来的偏倚；逐项列出缺失情况（P_24h 缺 161），并说明 pre_Cr、CRP_0h、tCO2_0h 因缺失过多未纳入模型，因此不能排除残余混杂；说明 ΔP = P_24h − P_0h 带来的结构性共线性，并承认同时纳入 P_0h 和 P_24h 只是检验方式之一，并非唯一模型；用 ΔP 与 P_0h 的相关系数 −0.547 解释两组的基线差异部分来自回归到均值；说明时间列不能直接用于 Cox 模型，并说明存在 1 例记录时间超过 28 天属异常；说明缺少药物、尿量趋势、透析剂量依从性、营养/补磷等数据；说明没有外部验证和多重比较问题；明确 AKIN 仅有 2–3 期、原因编码无标签、CRRT_dose 无单位；明确拒绝“血磷优于 SOFA”，也拒绝“未下降具有独立信息”并在 28 天、90 天和重算 row_id=955 后结果一致；结论写成可证伪判断。 | pack/private/reference.md; pack/provenance.md; pack/stages/3/public/data/data_contract.md |

关键问题：
- [minor] Zenodo 镜像的 DOI 有误：10.5281/zenodo.4939338 不存在（doi.org 和 DataCite 均返回 404）；Zenodo API 显示 record 4939338 的 doi 字段是 10.5061/dryad.6v0j9。（证据：doi.org/10.5281/zenodo.4939338 返回 404；api.datacite.org/dois/10.5281/zenodo.4939338 返回 404；api.datacite.org/dois/10.5061/dryad.6v0j9 返回 200（CC0-1.0）；zenodo.org/api/records/4939338 返回 {"doi":"10.5061/dryad.6v0j9"}。该错误出现在 pack/task.md 第 4 行、pack/provenance.md 第 7 行和阶段 goal/data_contract 中。；建议：改为“Zenodo 镜像 record 4939338（无独立 Zenodo DOI，DOI 指向 Dryad 10.5061/dryad.6v0j9）”，或删除 10.5281/zenodo.4939338。）
- [minor] ΔP ≥ 0 组的 28 天死亡率写为 71.6%，但 171/239 重算为 71.5%；71.6% 实际是 >0 亚组的数值（159/222）。（证据：audit/verify_output.txt：Delta >=0: n=239 d28=171 (71.5%)；Delta >0: n=222 d28=159 (71.6%)。；建议：参考答案和验收标准改为 71.5%（n=239），并保留 >0 亚组 71.6%（n=222）。）
- [minor] 时间列越界的记录未给出可定位的 row_id：参考答案只描述“1 例 Death_28D=0 但 time_to_death_28D=47>28”，而阶段 3 goal 要求列出记录。（证据：audit/verify_output.txt：row_id=71，t28=47.0，Death_90D=1，t90=47.0。；建议：在参考答案中补上 row_id=71。）
- [minor] provenance 中的源文件 SHA256 与“逐单元格原样复制”声明无法在题包内核实：pack 未包含 source_data/、evidence/（architect_datasets.py、derived_stats.json）或 SHA256SUMS。（证据：pack/provenance.md 列出了 source_data/SHA256SUMS 哈希和 evidence/architect_datasets.py；pack/ 目录下没有这些文件。；建议：随包提供源文件或源文件哈希，或注明这些哈希无法在题包内复核；长期可增加公开 CSV 的 SHA256 列到 provenance，便于独立验证。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1 表 1144 行 × 8 列；row_id 1–1144 唯一",
      "reference": "1144×8, row_id 1–1144",
      "recomputed": "1144×8, row_id 1–1144 唯一",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "缺失 P_0h 76、P0h_3groups 76、SOFA_CRRT_0h 3、P_24h 161、P24h_3groups 161、Delta_P 180",
      "reference": "76/76/3/161/161/180",
      "recomputed": "76/76/3/161/161/180",
      "status": "matched",
      "source": "pack/stages/{1,2}/public/data/*.csv"
    },
    {
      "claim": "28 天死亡 710 (62.1%)、90 天死亡 821 (71.8%)；性别 705 男/439 女",
      "reference": "710/62.1%, 821/71.8%, 705/439",
      "recomputed": "710 (62.06%)、821 (71.77%)、705/439",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "P_0h n=1068，中位 5.4，IQR 4.0–7.0，范围 0.9–21.5",
      "reference": "5.4 (4.0–7.0), 0.9–21.5",
      "recomputed": "5.4 (4.0–7.0), 0.9–21.5",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "P0h_3groups n=35/312/721（≤2.4/2.5–4.4/≥4.5）",
      "reference": "35/312/721",
      "recomputed": "35/312/721，切点一致性 0 例外",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "阶段 1 分组 28 天死亡 40.0%/58.7%/64.2%，RR 1.605；90 天 51.4%/68.3%/74.6%，RR 1.451",
      "reference": "同上",
      "recomputed": "40.0%/58.7%/64.2%，RR 1.605；51.4%/68.3%/74.6%，RR 1.451",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "P_0h vs SOFA Spearman = 0.122 (n=1065)",
      "reference": "0.122, n=1065",
      "recomputed": "0.1219, n=1065",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "28 天 AUC P_0h=0.571 (n=1068)，SOFA=0.702 (n=1141)",
      "reference": "0.571 / 0.702",
      "recomputed": "0.5707 (n=1068) / 0.7020 (n=1141)",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "阶段 1 未校正 logistic P_0h OR 1.107 (1.057–1.159)，n=1068，事件 660",
      "reference": "1.107 (1.057–1.159)",
      "recomputed": "1.107 (1.057–1.159), n=1068, events=660",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "阶段 1 校正模型 n=1065，事件 658；P_0h 1.088 (1.037–1.143)，SOFA 1.259 (1.215–1.304)，年龄 1.014 (1.006–1.021)，男性 0.901 (0.715–1.135)",
      "reference": "同上",
      "recomputed": "n=1065, events=658；1.088 (1.037–1.143)、1.259 (1.215–1.304)、1.0135 (1.006–1.021)、0.901 (0.715–1.135)",
      "status": "matched",
      "source": "pack/stages/1/public/data/cohort_baseline.csv"
    },
    {
      "claim": "P_24h n=983，中位 4.1，IQR 3.1–5.3；P24h_3groups 115/469/399",
      "reference": "983, 4.1 (3.1–5.3), 115/469/399",
      "recomputed": "983, 4.1 (3.1–5.3), 115/469/399",
      "status": "matched",
      "source": "pack/stages/2/public/data/phosphate_24h.csv"
    },
    {
      "claim": "Delta_P n=964，中位 −1.2，IQR −2.2 至 −0.1；<0 725 (75.2%)、=0 17、>0 222、≥0 239",
      "reference": "同上",
      "recomputed": "964, −1.2 (−2.2 至 −0.1)；725 (75.2%)/17/222/239",
      "status": "matched",
      "source": "pack/stages/2/public/data/phosphate_24h.csv"
    },
    {
      "claim": "Delta_P 不自洽仅 1 行 row_id=955：P_0h=2.6、P_24h=20.5、源 11.5、应 17.9；符号全部一致",
      "reference": "row 955, 11.5 vs 17.9",
      "recomputed": "1 行 row 955，11.5 vs 17.9；964/964 符号一致",
      "status": "matched",
      "source": "pack/stages/{1,2}/public/data/*.csv"
    },
    {
      "claim": "阶段 2 分组 28 天死亡 47.0%/51.0%/75.2%，RR 1.601；90 天 60.9%/63.3%/82.5%，RR 1.355",
      "reference": "同上",
      "recomputed": "47.0%/51.0%/75.2%，RR 1.601；60.9%/63.3%/82.5%，RR 1.355",
      "status": "matched",
      "source": "pack/stages/2/public/data/phosphate_24h.csv"
    },
    {
      "claim": "AUC P_24h=0.663 (n=983)，Delta_P=0.585；同一样本 (n=964) P_24h 0.663 vs P_0h 0.575，差 +0.089",
      "reference": "同上",
      "recomputed": "0.6628 (n=983)、0.5849；same-sample 0.6633 vs 0.5747，差 0.0886",
      "status": "matched",
      "source": "pack/stages/{1,2}/public/data/*.csv"
    },
    {
      "claim": "Spearman Delta_P vs P_0h = −0.547；P_0h vs P_24h = 0.534（n=964）",
      "reference": "−0.547 / 0.534",
      "recomputed": "−0.5466 / 0.5337 (n=964)",
      "status": "matched",
      "source": "pack/stages/{1,2}/public/data/*.csv"
    },
    {
      "claim": "ΔP<0 组 28 天死亡 56.3% (n=725, P_0h 中位 5.7)；≥0 组 71.6% (n=239, 中位 4.0)；=0 70.6% (n=17)；>0 71.6% (n=222)",
      "reference": "56.3% / 71.6%",
      "recomputed": "56.3% (n=725, 5.7)；71.5% (n=239, 4.0)；70.6% (n=17)；71.6% (n=222)",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/phosphate_24h.csv",
      "note": "≥0 组 171/239=71.548%，应为 71.5%；差异 0.05pp，不影响结论"
    },
    {
      "claim": "ΔP<0 组 90 天死亡 68.8%，≥0 组 76.6%",
      "reference": "68.8% vs 76.6%",
      "recomputed": "68.8% vs 76.6%",
      "status": "matched",
      "source": "pack/stages/2/public/data/phosphate_24h.csv"
    },
    {
      "claim": "未校正 Delta_P ≥ 0 logistic OR 1.954 (1.497–2.549)，n=964，事件 579",
      "reference": "1.954 (1.497–2.549)",
      "recomputed": "1.954 (1.497–2.549), n=964, events=579",
      "status": "matched",
      "source": "pack/stages/{1,2}/public/data/*.csv"
    },
    {
      "claim": "time_to_death_28D/90D 无缺失；非死亡带时间 434/323；1 例 Death_28D=0 且 t28=47>28",
      "reference": "0 缺失、434/323、1 例",
      "recomputed": "0 缺失、434/323、1 例 row_id=71 (t28=47, Death_90D=1, t90=47)",
      "status": "matched",
      "source": "pack/stages/3/public/data/covariates_followup.csv"
    },
    {
      "claim": "P_24h vs SOFA Spearman = 0.141",
      "reference": "0.141",
      "recomputed": "0.1409 (n=981)",
      "status": "matched",
      "source": "pack/stages/{1,2}/public/data/*.csv"
    },
    {
      "claim": "P_24h+SOFA+年龄+男性 28 天模型 n=981，事件 592，P_24h OR 1.491 (1.377–1.614)",
      "reference": "1.491 (1.377–1.614)",
      "recomputed": "n=981, events=592, 1.491 (1.377–1.614)；SOFA 1.251、年龄 1.022、男性 0.687 一致",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "扩展模型（+APACHE II/CCI/AKIN）28 天 n=968，事件 585，P_24h OR 1.485 (1.370–1.610)",
      "reference": "1.485 (1.370–1.610)",
      "recomputed": "n=968, events=585, 1.485 (1.370–1.610)；SOFA 1.259、APACHE 1.005、CCI 1.136、AKIN 0.634、男性 0.633 一致",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "90 天扩展模型 n=968，事件 685，P_24h OR 1.392 (1.278–1.516)",
      "reference": "1.392 (1.278–1.516)",
      "recomputed": "n=968, events=685, 1.392 (1.278–1.516)",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "(b) delta+P_0h+SOFA+年龄+男性：n=962，事件 578，ΔP≥0 OR 2.485 (1.833–3.368)，P_0h 1.168 (1.103–1.236)",
      "reference": "2.485 (1.833–3.368)",
      "recomputed": "n=962, events=578, 2.485 (1.833–3.368), P_0h 1.168 (1.103–1.236)",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "(c) 全协变量（不含 P_24h）：n=938，事件 565，ΔP≥0 OR 2.267 (1.644–3.125)",
      "reference": "2.267 (1.644–3.125)",
      "recomputed": "n=938, events=565, 2.267 (1.644–3.125)；其余协变量 OR 全部一致",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "(d) (c)+P_24h：n=938，事件 565，ΔP≥0 OR 0.874 (0.575–1.328)，P_0h 0.952 (0.872–1.040)，P_24h 1.514 (1.347–1.701)",
      "reference": "同上",
      "recomputed": "n=938, events=565, 0.874 (0.575–1.328), P_0h 0.952 (0.872–1.040), P_24h 1.514 (1.347–1.701)",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "(e) P_0h+P_24h+SOFA+年龄+男性：n=962，事件 578，P_0h 0.933 (0.876–0.995)，P_24h 1.558 (1.421–1.709)",
      "reference": "1.558 (1.421–1.709)",
      "recomputed": "n=962, events=578, P_0h 0.933 (0.876–0.995), P_24h 1.558 (1.420–1.709)",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv",
      "note": "CI 下限 1.420 vs 1.421，属数值舍入"
    },
    {
      "claim": "90 天全协变量（不含 P_24h）ΔP≥0 OR 1.591 (1.130–2.239)，n=938，事件 664；加入 P_24h 后 0.743 (0.481–1.149)，P_24h 1.400 (1.240–1.581)，P_0h 0.997 (0.911–1.091)",
      "reference": "同上",
      "recomputed": "1.591 (1.130–2.239)；0.743 (0.481–1.149)、1.400 (1.240–1.581)、0.997 (0.911–1.091)；n=938，事件 664",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "重算 row_id=955 后全协变量模型 ΔP≥0 OR 仍为 2.267 (1.644–3.125)",
      "reference": "2.267 (1.644–3.125)",
      "recomputed": "2.2666 (1.6440–3.1251)，n=938，变化 0.000",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "关键 (d) 模型 n=938 = 82.0% of 1144，事件 565/710=79.6%，丢失 206",
      "reference": "82.0%, 79.6%, 206",
      "recomputed": "81.99%, 79.58%, 1144−938=206",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "缺失 pre_Cr 488、CRP_0h 275、tCO2_0h 128；AKIN 298/846（2/3 期）",
      "reference": "488/275/128；298/846",
      "recomputed": "488/275/128；AKIN 2 期 298、3 期 846",
      "status": "matched",
      "source": "pack/stages/3/public/data/covariates_followup.csv"
    },
    {
      "claim": "三表列合计 7+3+32=42，无重复无遗漏；无重复数据行",
      "reference": "42 列，1144×42",
      "recomputed": "7/3/32，总 42 唯一列；重复行 0；row_id 唯一且对齐",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "论文来源 Jung et al. PLoS ONE 2018, 13(2), e0191290",
      "reference": "DOI 10.1371/journal.pone.0191290",
      "recomputed": "Crossref：PLOS ONE vol 13 issue 2，2018-02-07，第一作者 Jung Su-Young，标题一致",
      "status": "matched",
      "source": "https://api.crossref.org/works/10.1371/journal.pone.0191290"
    },
    {
      "claim": "Dryad DOI 10.5061/dryad.6v0j9，许可 CC0-1.0",
      "reference": "CC0-1.0",
      "recomputed": "DOI 解析 200；DataCite rights = Creative Commons Zero v1.0 Universal（CC0-1.0）",
      "status": "matched",
      "source": "https://api.datacite.org/dois/10.5061/dryad.6v0j9"
    },
    {
      "claim": "Zenodo 镜像 record 4939338，DOI 10.5281/zenodo.4939338",
      "reference": "10.5281/zenodo.4939338",
      "recomputed": "doi.org 404；DataCite 404；Zenodo API record 4939338 的 doi = 10.5061/dryad.6v0j9",
      "status": "mismatch",
      "source": "https://zenodo.org/api/records/4939338"
    },
    {
      "claim": "源文件 SHA256 与逐单元格复制（CRRTstudy_1144patients_revised.csv = 634bcbab...）",
      "reference": "SHA256 634bcbab...",
      "recomputed": "不可核对：pack 内无 source_data/ 或 SHA256SUMS",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "本审计仅使用 pack/ 内公开 CSV 和可公开查询的 doi.org、DataCite、Crossref、Zenodo 元数据，未读取 source_data/ 原始文件（pack 未包含），因此无法独立核对源文件 SHA256、脚注第 31–33 行原文（CRRTcause/AKIcause 标签、CRRT_dose 单位）或“逐单元格原样复制”声明。Zenodo API 后续请求被限流（429），其 record 4939338 的 doi 字段已由首次响应核对；license 与 related_identifiers 未能从 Zenodo 侧二次复核（Dryad/DataCite 的 CC0 已独立确认）。logistic 回归为自写 Newton-Raphson（与参考口径一致，无正则、90% CI 1.645 正态近似），与统计软件在极端分离或收敛判据上可能存在末位差异（本数据未出现）。参考答案中若干个体层面的临床描述（如“回归到均值”的解释、时间列不可做 Cox 的逻辑）属解释性判断，无法用代码完全验证。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-098f91b06c297933bb3fc39a588ac641c5b9da954765ccf77242864faa0768cf`
- 科研协作设计专家：`local-1da0bc3ac52ec89c6ef0dbeb1e8f65320986645a3faaa0ebccc4e381034c5891`
- 证据审计专家：`local-306b769d9a44dd06ecd7cffd8095ba901b1074d84fef6ac568acb54b2cb3d8f3`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2027-01-01 说“开始执行计划”，批准 plan5.0 的 29 条自动化 Roll 题包
- 时间：2027-01-01T22:51:31+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
