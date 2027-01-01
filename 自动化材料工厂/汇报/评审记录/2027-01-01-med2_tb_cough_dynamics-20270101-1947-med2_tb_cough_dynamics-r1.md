# 题包评审报告：med2_tb_cough_dynamics / 20270101-1947-med2_tb_cough_dynamics-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:48:26+08:00 · 完成：2027-01-01T19:48:26+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 研究问题真实、量纲与条件交代清楚、对照与稳健性设计扎实、参考答案数值均与公开 CSV 可复算结果一致且外推限制充分，主要可改进点是 0.7 阈值跨单位复用、24h 记录实为 ≥23.5h 的表述，以及核心脱耦比较仅用不可复算的作者 coughconversion 标志且未做替代口径敏感性。 |
| 科研协作设计专家 | 93.75 | pass | 这是一个三阶段递进自然、验收高度可核对且带数据集特有陷阱的科研协作题；主要瑕疵是数据字典提前写明了关键陷阱，削弱了科研发现属性，另有少量验收表述对公开产物不友好。 |
| 证据审计专家 | 100.0 | pass | 参考答案全部关键数值、趋势、分层与转换定义均可由公开CSV独立复现，引用可追溯且来源许可和局限说明完整，未发现阻断性或实质性问题。 |

- **总分：93.75 / 100**（三角色等权平均，最低角色 87.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：咳嗽频率随抗结核治疗是否与痰菌（MODS 培养/涂片）转阴同步，直接服务于“咳嗽能否作为个体传染性/转阴替代指标”这一临床与传播控制问题。三阶段设计（轨迹→同日痰检匹配→24h 记录与基线稳健性）逐步排除记录时长、昼夜节律与随访选择等混杂，并主动把作者 coughconversion 标志与逐行 low_cough 定义的矛盾作为关键陷阱，科学上没有明显错误。培养报阳天数 dias_mods 越长=菌量越低、低咳嗽阈值 cough_rate≤0.7 coughs/h 的设定均符合领域惯例。 | pack/task.md#L1-L9; pack/stages/1/goal.md#L7-L9; pack/stages/2/goal.md#L8-L10; pack/stages/1/public/data/data_dictionary.md#L18-L31 |
| 量纲、单位与条件 | 25 | 3 | 核心量纲基本正确且条件完整：cough_rate（coughs/h）、epoch_rate（epochs/h）、totalhours（1–24h 非恒为 24）、dias_mods（报阳天数）以及 day0cough 单位是 epochs/h 而 cough_rate 是 coughs/h 的单位差异均被明确点出；温度/浓度类单位在本数据中不适用，时间条件（target_day 匹配窗、60 天随访上限）有交代。扣分点：阶段 3 将低咳嗽阈值 0.7 直接用于 epochs_per_hour/epoch_rate 的 >0.7 比例（pack/private/reference.md#L60-L63、pack/private/verify_output.json stage3.complete24_restriction/24hour_vs_sputum），而 low_cough≤0.7 原本定义在 coughs/h 尺度，epochs 与 coughs 计数口径不同，该阈值跨单位复用未加说明；另外 24hour.csv 实为 ≥23.5h（23.51–24h）记录，词典已注明但参考答案统称“完整 24 h”。 | pack/stages/1/public/data/data_dictionary.md#L15-L20; pack/stages/3/public/data/data_dictionary.md#L20-L31; pack/private/reference.md#L59-L65; pack/private/verify_output.json |
| 对照与可比性 | 25 | 4 | 对照与可比性处理得当：跨表比较统一按作者构造的 target_day 匹配窗（0=第−3～0天、3/7=±2天、4/21/30/45/60=±5天）而非精确同日，避免 cough_day 与 sputum_day 错配；统一限定在 totalhours==24 的完整记录内重做阳性 vs 阴性比较，方向不变；另用独立 24 小时数据集（267 次记录，与同日 epoch_rate 平均绝对差 0.0225）复现阳性>阴性；并报告 day21/30/45/60 样本量与完整 24h 比例（0.06/0.03/0.00/0.09），揭示了晚期随访选择与短记录混杂。基线特征、治疗前 day0cough 缺失（26/64）也已列出。唯一不足是未把 24hour.csv 的 ≥23.5h 纳入标准与“完整 24 h”表述严格区分。 | pack/stages/2/public/data/data_dictionary.md#L19-L28; pack/stages/3/goal.md#L7-L10; pack/private/reference.md#L59-L65; pack/private/verify_output.json |
| 数据与结论一致性 | 25 | 3 | 参考答案的数值全部可由公开 CSV 复算并彼此一致（我抽查 verify_output.json 与关键原始行：809/661/148、轨迹、ρ=−0.372、早期 NEGATIVO 7 行来自 7 例不同受试者、24hour 中 hour_of_day_num=31/32 均标注 “7-8 AM” 的编码错误确实存在），外推限制（单队列 n=64、两家医院、HIV 阴性、无接触者数据不估传播率、观察性非因果、右删失）陈述完整，未见过度外推。扣分点：核心“咳嗽转阴 vs 培养转阴不同步”结论建立在 n=20 对、ρ=0.125、且大量 60/60 右删失配对的极小样本上，参考答案未提示该相关功效极低（只对 age-day0cough 提示了功效低）；同时该比较只用作者 coughconversion 标志，而 pack 自己说明该标志无法由 codebook 的“连续两次 ≤0.7”复算（复算中位 3.5 天 vs 作者 30 天），却未在 first-low/two-consec 口径下重跑跨指标比较作为敏感性，结论对口径的依赖被低估。 | pack/private/reference.md#L42-L47; pack/private/reference.md#L23-L27; pack/private/verify_output.json stage2.cough_vs_culture; pack/stages/1/public/data/data_dictionary.md#L28-L31 |

关键问题：
- [major] 跨指标“咳嗽转阴 vs 培养转阴不同步”的检验（n=20，ρ=0.125，中位差 0）仅基于作者 coughconversion 标志，而该标志与 pack 自述的 codebook 定义（连续两次 cough_rate≤0.7 的第一次）不符（复算中位 3.5 天 vs 作者 30 天），且未在 first-low/two-consec 口径下重做跨指标比较；核心脱耦结论对口径高度敏感。（证据：pack/private/reference.md#L23-L27、#L42-L47；pack/private/verify_output.json stage1.conversion_definitions 与 stage2.cough_vs_culture；建议：在阶段 2 要求对 n=20 的配对比较补充第一口径（first-low，n=50）和/或两次连续口径的敏感性结果，并明确指出各口径下“不同步”结论是否保持；报告中同时给出该相关在 n=20 下的功效/置信区间说明。）
- [minor] 阶段 3 把 low_cough 的 0.7 阈值直接套到 epochs_per_hour / epoch_rate 上报告“>0.7 比例”，但 0.7 是 coughs/h 尺度的阈值，epochs 与 coughs 计数单位不同，两者不可直接等价比较。（证据：pack/private/reference.md#L60-L63；pack/stages/3/goal.md#L9；pack/private/verify_output.json stage3.24hour_vs_sputum；建议：在任务说明与参考答案中注明 0.7 阈值仅对 coughs/h 有效，epochs/h 层的 >0.7 比例仅作描述性对照，或改用基于 epochs/h 单独校准的阈值并说明校准依据。）
- [minor] 24hour.csv 纳入标准为记录时长 ≥23.5 小时（23.51–24h），而参考答案通篇称“完整 24 小时记录”；词典虽注明，但报告口径未统一说明。（证据：pack/stages/3/public/data/data_dictionary.md#L20-L21；pack/private/reference.md#L49-L63；建议：统一表述为“≥23.5 小时（接近完整 24h）记录”，并说明按小时均值归一化后不影响 epoch_rate 与日均值的可比性。）
- [minor] “咳嗽转阴与培养转阴几乎不相关/不同步”所依据的 n=20 配对样本存在大量 60/60 右删失配对（pairs 中 7 例为 60/60），参考答案未提示由此带来的估计偏倚与检验功效不足。（证据：pack/private/verify_output.json stage2.cough_vs_culture.pairs 与 spearman=0.125；pack/private/reference.md#L46；建议：在阶段 2 结论处补充：60 天右删失主要影响原本更晚转阴者，n=20 下 ρ=0.125 几乎无检验功效，不宜把“无相关”读作“已排除同步”，并可用删失敏感的表述限定结论。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段角色划分清楚，递进自然：阶段 1 只用咳嗽表建立治疗日轨迹，并处理“咳嗽转阴”定义口径不一致；阶段 2 加入同日痰检，把问题推进到“咳嗽是否跟随痰菌转阴”的假设检验与脱耦判断；阶段 3 再引入逐小时与基线数据，检验阶段 2 的脱耦结论是否受记录时长、昼夜节律和随访选择影响。三阶段承担的是测量/口径 → 关联/假设 → 稳健性与机制解释的不同任务，不是同一统计换成不同参数重复三遍。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 3 | 新增证据确实能推动下一步：阶段 1 发现 coughconversion 与逐行 low_cough 复算有 42 例不一致，这为阶段 2 统一采用 *conversion 口径并做敏感性分析提供理由；阶段 2 又暴露出早期已转阴者 n=7、咳嗽率 4.13 与阳性者的 4.49 几乎相同，以及两转阴天 Spearman 仅 0.125，这些结果构成阶段 3 稳健性检验的直接动机（记录时长、完整 24 h 限制、独立 24 小时样本）。不足在于，各阶段 data_dictionary.md 的“已知数据特性”已把主要陷阱（coughconversion 不一致、totalhours≠24、hour_of_day_num 的 32 标签误写、%24 换算）提前说明；阶段 2/3 的不少要求因此变成按已给出的提示自查，而非从新证据中自行追问或纠偏，削弱了“新证据改变下一轮研究”的科研意味。 | pack/stages/1/public/data/data_dictionary.md; pack/stages/2/public/data/data_dictionary.md; pack/stages/3/public/data/data_dictionary.md; pack/stages/1/goal.md; pack/stages/3/goal.md |
| 可交互完成性 | 20 | 4 | 每个阶段的产物都是明确的数值表和报告段落，所需数据和字段齐全（809 行日级表、6408 行小时表、64 行基线表），并且要求均由公开 CSV 复算，没有外部数据依赖。关键的匹配约定也有说明：按 target_day 匹配、用 %24 映射钟点、day0cough 与 cough_rate 单位不同，因此一个能用 pandas/scipy 的 Agent 在有限轮次内即可完成全部脚本与汇总表。阶段 3 的五个子问题量偏大，但彼此共用同一批数据、一次加载即可完成，不构成阻塞。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/2/public/data/data_dictionary.md; pack/stages/3/public/data/data_dictionary.md |
| 验收条件可检查性 | 20 | 4 | acceptance.md 给出的几乎全是可机器核对的硬条件：具体行数、样本量、均值/中位、Spearman 及容差（如 −0.37±0.02、−0.18±0.03、0.125±0.02）、三类转阴定义的中位天、峰谷值与钟点、三阶段证据表与可复现代码、引用 Dryad/Zenodo 与 CC0-1.0，以及必须覆盖的局限清单，逐项映射到 report.md、evidence/ 下的表格与代码。可以逐条判定通过与不通过。 | pack/acceptance.md; pack/provenance.md; pack/private/reference.md |
| 题目区分度 | 15 | 4 | 题目绑定在具体可核查的个体级 TB 咳嗽监测数据（Proaño 2017，Dryad/Zenodo），包含多个本数据集特有、难以靠通用模板处理的问题：作者 coughconversion 标志与逐行 low_cough 复算不一致、target_day 匹配窗而非精确同日、totalhours 记录时长 confounding、hour_of_day_num 32 的文字标签误写与跨午夜 %24 编码、day0cough 与 cough_rate 单位不同。核心研究问题是“咳嗽转阴与痰菌转阴是否同步”，不像通用统计练习；即使同批有呼吸/临床监测类题目，这些特定陷阱也提供了符号层面的区分度。 | pack/task.md; pack/provenance.md; pack/stages/1/goal.md; pack/stages/2/public/data/data_dictionary.md; pack/stages/3/public/data/data_dictionary.md |

关键问题：
- [minor] 验收条目要求“未把 private/reference.md 标记或私有文件内容写进公开提交”，这暴露了私有文件的存在与命名，并且对从未见过私有文件的科研 Agent 是不可执行、也不可自证的检查项。（证据：pack/acceptance.md 第 39 行；pack/private/reference.md 第 3 行含 TB_COUGH_PRIVATE_REF_Q4X7M2 标记；建议：改为面向公开产物的表述，例如“报告只引用 stages/*/public/data/ 与论文/数据来源，不包含任何未公开的来源标记或内部文件路径”；由评审侧检查标记是否泄漏，不写进公开验收。）
- [minor] 三份 data_dictionary.md 的“已知数据特性”提前点名了核心陷阱，并把阶段 1 的解释性目标写成“要求你把两者都算出来并报告差异”，使本应由新证据触发的追问变成照提示执行的清单，可能让不同质量的 Agent 都拿到相同的正确方向。（证据：pack/stages/1/public/data/data_dictionary.md 第 28–31 行；pack/stages/3/public/data/data_dictionary.md 第 25–28 行；建议：数据字典只保留编码/单位/缺失等必要事实（如字段定义、%24 编码规则、NA 语义），把“coughconversion 与 low_cough 不一致”“32 号标签误写”“记录时长短”等发现留给分析者自行报告；如担心过难，可在 goal.md 中只提示“检查存在口径或编码不一致”，不给出结论。）
- [minor] 各阶段的数值容差对计算细节较敏感（如 Spearman ±0.02、target_day 聚合方式、Spearman 的并列秩处理、day0cough 多次记录取均值），若 Agent 采用略有不同的秩处理或分组边界，可能在容差边缘被判错，而 goal.md 未明确这些细节。（证据：pack/acceptance.md 第 13、21、23、32 行；pack/stages/2/goal.md 第 4 条；pack/stages/3/public/data/data_dictionary.md 第 18 行；建议：在 goal.md 或数据字典中明确技术细节（如缺省 Spearman 用平均秩、day0cough 取均值、分箱左闭右开），或把接受区间写进 acceptance（如“无并列时 ±0.02，含并列时 ±0.03”）。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本从三阶段公开 CSV 重算 198 项检查，0 项失败：行数/列数、缺失值、totalhours 分布、各治疗日均值/中位、Spearman、三种转阴定义、培养分层、24 小时节律、完整 24 h 稳健性、基线统计等均与参考答案一致（仅按显示精度四舍五入）。 | audit/verify_reference.py; audit/audit_results.json; pack/stages/1/public/data/coughsperday_stage1.csv; pack/stages/2/public/data/coughsperday_stage2.csv; pack/stages/3/public/data/24hour.csv; pack/stages/3/public/data/participants.csv |
| 引用可追溯 | 25 | 4 | 所有关键数值均可定位到具体阶段文件、字段、分层条件或时间窗（如 target_day<=7、mods2、totalhours==24、hour_of_day_num%24、treatment_day 分箱）；虽未逐条给CSV行号，但条件与字段足以用代码唯一定位并复算。 | pack/private/reference.md; pack/stages/1/public/data/data_dictionary.md; pack/stages/2/public/data/data_dictionary.md; pack/stages/3/public/data/data_dictionary.md; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 核实了主键唯一性、阶段1/2共享列逐格一致、参与者ID集合一致、NA语义一致、cough_rate/epoch_rate与计数除以totalhours一致、转换标志无1→0、24hour每记录恰24个唯一小时且epochs_per_hour之和等于epochs_per_day、记录长度在23.5–24h、SHA-256与provenance一致。 | audit/verify_reference.py; audit/audit_results.json; pack/provenance.md; pack/stages/3/public/data/24hour.csv |
| 来源与许可 | 15 | 4 | 论文DOI、Dryad DOI（v1及日期）、Zenodo record/DOI、CC0-1.0、原始文件SHA-256与派生说明均明确；四个公开CSV的SHA-256已逐一复核匹配。 | pack/provenance.md; pack/task.md; audit/verify_reference.py |
| 不确定性与局限 | 10 | 4 | 明确列出单队列n=64、晚期样本小且记录短、coughconversion口径不透明且与low_cough不一致、右删失、无接触者数据、无因果机制、day0cough缺失38/64、观察性数据不能个体外推；对n=7早期阴性、n=20配对和n=26相关均提示小样本局限，未把缺失当零或混淆coughs/epochs单位。 | pack/private/reference.md; pack/stages/1/public/data/data_dictionary.md; pack/stages/3/public/data/data_dictionary.md; audit/verify_reference.py |

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1为809行×12列、64例；cough_rate有效661行、NA 148行",
      "reference": "809×12；64例；661有效/148 NA",
      "recomputed": "809×12；64例；661有效/148 NA",
      "status": "matched",
      "source": "pack/stages/1/public/data/coughsperday_stage1.csv"
    },
    {
      "claim": "totalhours（n=661）min 1、max 24、median 21；<24h 486行、≤12h 173行、=24h 175行",
      "reference": "1/24/21；486/173/175",
      "recomputed": "1/24/21；486/173/175",
      "status": "matched",
      "source": "pack/stages/1/public/data/coughsperday_stage1.csv"
    },
    {
      "claim": "low_cough==1与cough_rate<=0.7在661/661行一致",
      "reference": "661/661",
      "recomputed": "661/661，无例外",
      "status": "matched",
      "source": "pack/stages/1/public/data/coughsperday_stage1.csv"
    },
    {
      "claim": "day0/3/7/14/21/30/45/60的cough_rate均值与中位",
      "reference": "7.647/4.586/2.089/1.923/1.140/1.452/2.379/2.196；中位4.386/1.640/1.142/1.000/0.079/0.362/1.000/0.235",
      "recomputed": "均值7.647/4.586/2.089/1.923/1.140/1.452/2.379/2.196；中位4.386/1.640/1.142/1.000/0.079/0.362/1.000/0.235",
      "status": "matched",
      "source": "pack/stages/1/public/data/coughsperday_stage1.csv"
    },
    {
      "claim": "第0天→14天均值下降约75%",
      "reference": "约75%",
      "recomputed": "74.9%",
      "status": "matched",
      "source": "pack/stages/1/public/data/coughsperday_stage1.csv"
    },
    {
      "claim": "target_day-cough_rate、target_day-totalhours、totalhours-cough_rate的Spearman",
      "reference": "-0.372、-0.193、0.178",
      "recomputed": "-0.3724、-0.1928、0.1776",
      "status": "matched",
      "source": "pack/stages/1/public/data/coughsperday_stage1.csv"
    },
    {
      "claim": "三种咳嗽转阴定义：flag n=27/中位30/范围3–60；first-low n=50/中位4/范围0–60；两次连续n=38/中位3.5/范围0–30；不一致42/64；无flag但有low=1为24例",
      "reference": "27/30/3–60；50/4/0–60；38/3.5/0–30；42；24",
      "recomputed": "27/30/3–60；50/4/0–60；38/3.5/0–30；42；24",
      "status": "matched",
      "source": "pack/stages/1/public/data/coughsperday_stage1.csv"
    },
    {
      "claim": "mods2计数：POSITIVO 252、NEGATIVO 132、Indeterminado 42、无痰检383；有效cough_rate分别为173/77/28",
      "reference": "252/132/42/383；173/77/28",
      "recomputed": "252/132/42/383；173/77/28",
      "status": "matched",
      "source": "pack/stages/2/public/data/coughsperday_stage2.csv"
    },
    {
      "claim": "培养分层cough_rate：POSITIVO均值3.707中位1.714、>0.7比例0.676；NEGATIVO均值1.516中位0.125、>0.7比例0.338；Indeterminado均值1.417；阳性均值约2.4倍",
      "reference": "3.707/1.714/0.676；1.516/0.125/0.338；1.417；约2.4倍",
      "recomputed": "3.707/1.714/0.676；1.516/0.125/0.338；1.417；2.445倍",
      "status": "matched",
      "source": "pack/stages/2/public/data/coughsperday_stage2.csv"
    },
    {
      "claim": "早期target_day<=7：POSITIVO n=117均值4.493中位2.458比例0.701；NEGATIVO n=7均值4.134中位2.250比例0.714",
      "reference": "117/4.493/2.458/0.701；7/4.134/2.250/0.714",
      "recomputed": "117/4.493/2.458/0.701；7/4.134/2.250/0.714",
      "status": "matched",
      "source": "pack/stages/2/public/data/coughsperday_stage2.csv"
    },
    {
      "claim": "阳性样本dias_mods与cough_rate的Spearman：全阳性n=173为-0.176；<=7天n=117为-0.062",
      "reference": "173/-0.176；117/-0.062",
      "recomputed": "173/-0.1759；117/-0.0618",
      "status": "matched",
      "source": "pack/stages/2/public/data/coughsperday_stage2.csv"
    },
    {
      "claim": "转阴天：modsconversion n=53中位30范围3–77；aurconversion n=51中位21范围0–77；coughconversion n=27中位30范围3–60；77天来自>60天行",
      "reference": "53/30/3–77；51/21/0–77；27/30/3–60",
      "recomputed": "53/30/3–77；51/21/0–77；27/30/3–60；77来自target_day>60",
      "status": "matched",
      "source": "pack/stages/2/public/data/coughsperday_stage2.csv"
    },
    {
      "claim": "同时有培养与咳嗽转阴n=20；咳嗽更早5、同日6、更晚9；中位差0；Spearman 0.125",
      "reference": "20；5/6/9；0；0.125",
      "recomputed": "20；5/6/9；0；0.125",
      "status": "matched",
      "source": "pack/stages/2/public/data/coughsperday_stage2.csv"
    },
    {
      "claim": "24hour为6408行×10列、55例、267次记录、每记录24行；discovery 4272行、validation 2136行",
      "reference": "6408×10；55；267；24；4272/2136",
      "recomputed": "6408×10；55；267；全部24行；4272/2136",
      "status": "matched",
      "source": "pack/stages/3/public/data/24hour.csv"
    },
    {
      "claim": "昼夜节律峰值14点均值2.296 epochs/h（4.738 coughs/h），低谷22点0.554（1.240），差1.742约4.1倍；13点1.858、1点1.064、2点0.914；各小时中位数为0；hour_of_day_num=32标签误写7-8 AM",
      "reference": "14/2.296/4.738；22/0.554/1.240；1.742；4.1倍；1.858/1.064/0.914；中位全0；32标签7-8 AM",
      "recomputed": "全部一致；32与31标签均为7-8 AM",
      "status": "matched",
      "source": "pack/stages/3/public/data/24hour.csv"
    },
    {
      "claim": "治疗期分层epochs/h均值：0–3为2.613（64次/1536小时）、4–14为1.300（171次/4104小时）、15+为0.191（29次/696小时）",
      "reference": "2.613/64/1536；1.300/171/4104；0.191/29/696",
      "recomputed": "2.613/64/1536；1.300/171/4104；0.191/29/696",
      "status": "matched",
      "source": "pack/stages/3/public/data/24hour.csv"
    },
    {
      "claim": "完整24h限制175行；POSITIVO n=44 cough_rate均值3.816中位2.062比例0.750 epoch均值1.743；NEGATIVO n=8均值1.281中位0.229比例0.375 epoch均值0.641",
      "reference": "175；44/3.816/2.062/0.750/1.743；8/1.281/0.229/0.375/0.641",
      "recomputed": "175；44/3.816/2.062/0.750/1.743；8/1.281/0.229/0.375/0.641",
      "status": "matched",
      "source": "pack/stages/2/public/data/coughsperday_stage2.csv"
    },
    {
      "claim": "24小时记录267次全部匹配同日epoch_rate，平均绝对差0.0225；同日mods2分层POSITIVO n=69均值1.748比例0.638、NEGATIVO n=11均值0.602比例0.364",
      "reference": "267/0.0225；69/1.748/0.638；11/0.602/0.364",
      "recomputed": "267/0.0225；69/1.748/0.638；11/0.602/0.364",
      "status": "matched",
      "source": "pack/stages/3/public/data/24hour.csv"
    },
    {
      "claim": "day21/30/45/60记录时长均值15.64/15.81/12.89/14.91h，完整24h比例0.06/0.03/0.00/0.09，n=36/32/9/23",
      "reference": "15.64/15.81/12.89/14.91；0.06/0.03/0.00/0.09；36/32/9/23",
      "recomputed": "15.64/15.81/12.89/14.91；0.06/0.03/0.00/0.09；36/32/9/23",
      "status": "matched",
      "source": "pack/stages/2/public/data/coughsperday_stage2.csv"
    },
    {
      "claim": "participants：64行；age中位32（18–78）；男44/女20；prior_TB 19/44/1；首次涂片0:19、666:5、1:19、2:8、3:13；医院57/7；ingresmes NA 9；day0cough n=26中位2.364范围0.0001–11.10；与age Spearman -0.222",
      "reference": "64；32（18–78）；44/20；19/44/1；19/5/19/8/13；57/7；9；26/2.364/0.0001–11.10；-0.222",
      "recomputed": "64；32（18–78）；44/20；19/44/1；19/5/19/8/13；57/7；9；26/2.364/0.0001–11.0953；-0.2223",
      "status": "matched",
      "source": "pack/stages/3/public/data/participants.csv"
    },
    {
      "claim": "provenance列出的四个公开CSV SHA-256",
      "reference": "stage1 77008b...16fa6；stage2 d2afb5...e75153；24hour 85405e...7950f；participants 5b8cce...100aa",
      "recomputed": "四个哈希全部一致",
      "status": "matched",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "审计仅依据pack/内公开CSV、数据字典与provenance；未联网重新获取Dryad/Zenodo元数据或论文正文，因此DOI、版本与CC0许可的核验以provenance记录及本地文件哈希为准；未包含原始未截取coughsperday.csv源码数据，仅核对provenance中公开文件的哈希与派生一致性；未独立拟合论文统计模型。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-901875ede134bd0ef566e2174d889a66b6e8ce7af02187e66d4280a370982327`
- 科研协作设计专家：`local-f2dfcb24eb14c2e084491114fae40d4d96f6aa465a3b29d3ee5be367ce6d8f3f`
- 证据审计专家：`local-e89b4030d84257cff35dcfd3e058e293fe719c0b6b7e39d8812899326adf88a6`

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
