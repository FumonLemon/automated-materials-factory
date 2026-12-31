# 题包评审报告：pediatric_htn_reference_standards / 20261231-2209-pediatric_htn_reference_standards-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:11:19+08:00 · 完成：2026-12-31T22:11:19+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 真实可证伪的四标准比较问题，口径与单位基本完整，对照与敏感性分母处理规范，参考答案已抽查的全部锚点（36/25 极端读数、6 行 #NULL!、四套标准分档 181/76·163/97·159/71·65/37、交叉表 101/156/1/639、665 个 999.99）均可由公开 CSV 复算，无编造与答案泄漏；仅余 Global 列“百分位/阈值”标签 |
| 科研协作设计专家 | 93.75 | pass | 三阶段递进真实、数值锚点可复算且与数据一致、题目区分度高；主要不足是阶段 3 数据 README 提前给出了审计发现，削弱了发现性，属于可改进的 minor 问题。 |
| 证据审计专家 | 100.0 | pass | 294 个可复算锚点全部由公开 CSV 逐项复现（含 kappa、Wilson CI、RR/CI/Fisher、四分位与哨兵值处理），跨阶段单元格一致、无重复、缺失与哨兵清点正确，溯源与许可齐全，局限说明诚实；仅敏感性小结有两处表述性数值/趋势偏差及若干口径未注明，均为 minor，不影响任何主结论。 |

- **总分：95.83 / 100**（三角色等权平均，最低角色 93.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题（四套儿童血压参考标准是否实质改变同一批儿童的高血压识别、重分类方向与 BMI 梯度）是文献中已有的真实方法学问题，可被公开个体的 BP_US/BP_GE/BP_Global/BP_KB 与 BMI 数据证伪。三阶段递进（质量审计→识别率/一致性/重分类→亚型/BMI 梯度/决策）逻辑自洽，未发现明显学科错误。局限从领域角度列全：横断面无结局、无 Tanner 分期、年龄集中 9–11 岁、地区样本不可外推、KB 非金标准、源数据哨兵与标签错位。可补充的一点是 KB 本地参考的 11.4% 患病率很大程度上由阈值分位定位本身决定，与 US/GE 的差距含定义性成分；但参考答案已提到参考人群/阈值不同与本地参考外推有限，不构成错误。 | pack/task.md#第 1–17 行 研究问题与三阶段设计; pack/stages/3/goal.md#第 4–5 条 决策段落与局限要求; pack/private/reference.md#阶段 3 决策结论与局限段; pack/provenance.md#用途限制：横断面、描述性/探索性 |
| 量纲、单位与条件 | 25 | 3 | 量纲主体清楚：血压 mmHg、身高 cm、体重 kg、BMI kg/m²、年龄岁；派生口径写明为第 2、3 次读数均值并与源列 sysbp/diabp 对齐（ID 6527：sysbp=(212+115)/2=163.5、diabp=(180+71)/2=125.5，一致）；极端读数阈值（>200/>120 mmHg）、哨兵值 999.99 与 #NULL! 缺失处理均明确；阶段 1 README 还主动标注源 Codebook 的 BMI 单位写法有误。但两处口径标签不严谨：SysPerc90/95/99_Global 在 README 被称作“百分位”，实际取值是绝对阈值（110/114/122 mmHg），与非 Global 标准的 0–100 百分位列混在一套命名里；BP_* 的 1–4 级在阶段 2 README 明确“源 Codebook 未逐级定义”，但全链路一律把第 4 级称作 stage 2，这是借用 AAP 2017 术语的推断，对 GE/Global/KB 三套非 AAP 参考不宜直接套用。 | pack/stages/2/public/data/README.md#第 16–18 行 Global 列描述与第 25 行『1–4 编码未逐级定义』; pack/stages/2/public/data/hypertension_children_stage2.csv#行 2：SysPerc90_Global=110、SysPerc95_Global=114、SysPerc99_Global=122; pack/private/reference.md#阶段 2 表『stage 2 (4)』与第 21 行『3 = stage 1/2 级，4 = stage 2』; pack/stages/1/public/data/README.md#第 16、24 行 单位说明与派生口径 |
| 对照与可比性 | 25 | 4 | 可比性处理扎实：四套标准施加于同一 897 行与同一派生 sysbp/diabp，无批次或样本状态差异；分类口径自洽，我逐行计数核对 BP_US=4 76 行、BP_US=3 181 行、BP_GE=4 97 行、BP_Global=4 71 行、BP_KB=4 37 行、BP_KB=3 65 行，与参考完全一致；US vs KB 交叉表 101/156/1/639 复算无误；敏感性分析明确剔除对象（第 2/3 次读数 >200/>120 的 25 行，正则计数确为 25）并给出一致新分母 n=872（232/872=26.6%、52/872=6.0%），未偷换分母；并说明 KB 非金标准、一致率高≠判别力高，指出 Prehypertension_KB 有 2 行矛盾（ID 8605 BP_KB=4 已在 stage3 CSV 核对到）应以 BP_* 派生口径为准。扣分点仅在于未显式点出同一人群导出的本地参考与外部参考比较接近同义反复、kappa 无金标准时只反映一致性而非准确性。 | pack/stages/2/public/data/hypertension_children_stage2.csv#逐行计数：交叉表 101/156/1/639，BP_US 181/76，BP_KB 37/65，BP_GE 97，BP_Global 71; pack/stages/1/public/data/hypertension_children_stage1.csv#第 2、3、10、11 行极端读数; pack/private/reference.md#极端读数敏感性（25 例，n=872）与第 48 行『一致率高≠判别力高』; pack/stages/3/public/data/hypertension_children_stage3.csv#行 10（ID 8605，BP_KB=4，Prehypertension_KB=0） |
| 数据与结论一致性 | 25 | 4 | 参考答案凡可抽查的锚点全部与 CSV 一致，未见编造：阶段 1 极端读数 36 行（正则计数 37 行含恰好 200 的 ID 5615，剔除后即 36）、第 2/3 次读数受影响 25 行（计数吻合）；阶段 2 #NULL! 6 行、四套标准分档计数与率对上（US 181+76=257=28.7%，GE 163+97=260=29.0%，Global 159+71=230=25.6%，KB 65+37=102=11.4%，最大差 17.6 个百分点、2.54 倍）；阶段 3 亚型三类之和等于各自高血压 n（257/260/230/102）且占比可复算；BMI 四分位 Q1–Q4 n=228/221/226/222 与格内计数吻合（US Q1 15/228=6.6%、Q4 33/222=14.9%、RR 2.26；KB Q4 15/222=6.8%、RR 2.57）；zwaz 999.99 恰 665 行→有效 232 例。外推严格受限：明确横断面无结局/随访/因果、14 岁以上仅 3 人、无 Tanner、地区样本、KB 非金标准、仅供方法学练习不做个体临床建议。轻微乐观处为 KB 组 Q4 vs Q1 p=0.0447 属临界且未作多重比较校正，参考仍以“CI 均不跨 1”作结。 | pack/stages/1/public/data/hypertension_children_stage1.csv#行 2、3、10、11 与极端读数计数 36/25; pack/stages/2/public/data/hypertension_children_stage2.csv#分档计数 181/76、163/97、159/71、65/37，#NULL! 6 行，交叉表 101/156/1/639; pack/stages/3/public/data/hypertension_children_stage3.csv#999.99 共 665 行；行 10（ID 8605）; pack/private/reference.md#阶段 2 表、阶段 3 亚型表与 BMI 四分位表、z 分数审计、局限段; pack/acceptance.md#第 14–41 行 必达数值清单 |

关键问题：
- [minor] 阶段 2 README 把 Global 参考的 SysPerc90/95/99_Global 描述为“百分位”，但数据值是绝对血压阈值（110/114/122… mmHg），与非 Global 标准的 0–100 百分位列共用命名体系，存在单位/量纲误读风险。（证据：pack/stages/2/public/data/README.md#第 16–18 行；pack/stages/2/public/data/hypertension_children_stage2.csv#行 2 各 Global 列为 108–125 量级数值；建议：在 stage2 README 明确 Global 三列为“对应年龄/性别组的 90/95/99 百分位血压阈值（mmHg）”，并注明其为阈值而非百分位，报告中不做百分位运算。）
- [minor] BP_* 的 1–4 级在源 Codebook 中未逐级定义（README 已承认），但题包把第 4 级一律称作 stage 2，这是借用 AAP 2017 分期的推断，对 GE/Global/KB 三套非 AAP 参考不必然成立。（证据：pack/stages/2/public/data/README.md#第 25 行；pack/private/reference.md#第 21 行；pack/acceptance.md#第 25–30、35 行；建议：统一改为中性表述“分类 4（最高级，AAP 口径下相当于 stage 2）”，并声明该映射为基于二分类标志的推断而非源 Codebook 定义。）
- [minor] 未点明 KB 本地参考由同一地区/研究人群分布导出，其高血压率接近 90th 百分位定义值（11.4%），US/GE/Global 与 KB 的差距含定义性成分；跨标准 kappa 在无金标准时只衡量一致性而非准确性。（证据：pack/stages/2/public/data/README.md#第 28 行；pack/private/reference.md#第 48 行、第 108 行；建议：在阶段 2/3 讨论补充：本地参考患病率部分由阈值分位定位决定，kappa 仅为标准间一致性度量，避免把 KB 的 11.4% 解读为真实患病率。）
- [minor] BMI Q4 vs Q1 的 KB 组 Fisher p=0.0447 属临界显著，四套标准做了四次同族检验且未作多重比较说明，参考仍以“CI 均不跨 1、p<0.05”作结，结论强度略乐观。（证据：pack/private/reference.md#第 94、96 行；pack/acceptance.md#第 38 行；建议：对 KB 组加注“边缘显著、样本量小、CI 宽（1.01–6.50）”，说明未做多重比较校正，结论只强调方向一致而非显著性一致。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段构成真实的分析递进：阶段 1 只给原始 12 列，做描述、派生与测量质量审计，并得出“原始 mmHg 无法直接分类”的结论，这直接引出阶段 2 用四套参考标准做比较；阶段 2 把问题从“测量是否可信”推进到“标准是否改变识别对象与重分类方向”；阶段 3 再推进到亚型构成、BMI 四分位梯度、z 分数与哨兵值审计及面向筛查的决策与局限。各阶段的分析对象与产出物不同，并非同一问题换参数重复。小瑕：阶段 2 任务 1 与阶段 3 任务 3–4 都带有“再次做口径核对”的色彩，审计风味略重复，但核对的列与结论差异明显（#NULL! 缺失、999.99 哨兵、标志矛盾），可以接受。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 3 | 新证据确实能驱动下一步：阶段 1 发现的 36 行极端读数与 25 例依赖极端第 2/3 次读数的个体被阶段 2 任务 5 直接承接为剔除敏感性分析；阶段 2 的 KB-vs-US 单向重分类（156 vs 1）与 kappa 与一致率差异被阶段 3 承接为亚型翻转、BMI 梯度绝对刻度与筛查资源讨论。但“发现”的空间被数据 README 提前提示削弱了：阶段 3 README 直接告知出“Prehypertension_KB 可能存在个别不一致行”、“zbmi/zwaz 标签疑似互换”、“zwaz 存在大量哨兵值 999.99”，阶段 2 README 直接给出“#NULL! 按缺失处理”。这些本是审计中会改变分析口径的发现点，被提前合成提示后，Agent 只需按列表核对就能完成，削弱了新证据改变假设的力度。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md |
| 可交互完成性 | 20 | 4 | 数据自洽且齐全：stage1 有 897 行×12 列、stage2 有 30 列、stage3 有 43 列，均在同一行序与 ID 上可衔接；卡方/kappa、Wilson CI、Fisher 精确检验、四分位与 RR 都是标准库或 pandas/scipy 可算的。所需的方法约定（sysbp 取第 2、3 次均值、四分位插值方法、极端值阈值 200/120、BMI 四分位 stage 2）均在 goal 中写明，不需外部论文或 codebook 即可完成。任务量偏大（阶段 3 单轮要出 5 组表加决策段），但分阶段交付、每阶段有明确产物清单，有限轮次内可完成。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/1/public/data/README.md |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎全部落到可复算的具体数值与行级证据：n=897、性别 449/448、首测效应 4.00 mmHg 与 602/897、36 行极端读数与 25 例敏感个体、四套标准各类计数与 Wilson CI、6 对 kappa、US-KB 交叉表 101/156/1/639、BMI 切点 15.6/17.0/19.1 与 Q1–Q4 的 n、RR 与 Fisher p、zwaz 665 行 999.99、以及两个具体 ID 的不一致行，均可由 public CSV 复算；结构产物（报告、可复现代码、证据 CSV）与结论段（筛查规模权衡、局限清单）也逐条列出。抽查一致：ID 1421 第 3 次确为 85/86，ID 8605 与 7634 确为 BP_KB=4/3 且 Prehypertension_KB=0。小瑕：部分统计口径只写“约”（CI 未写 Wilson、kappa 未写加权与否、RR CI 方法未写），依赖容差吸收差异。 | pack/acceptance.md; pack/private/reference.md; pack/stages/3/public/data/hypertension_children_stage3.csv |
| 题目区分度 | 15 | 4 | 题目绑定特定公开数据集（Zenodo 6875087，南非 Gqeberha 897 名 8–16 岁儿童）与特定分析链（四套儿童血压参考标准对同一批个体的分类分歧、单向重分类、亚型翻转、BMI 梯度），问题结构由数据本身的特有缺陷（#NULL!、999.99 哨兵、Codebook 标签错位、Prehypertension_KB 两行矛盾、极端读数）驱动，不是通用“算均值/做回归”模板，也不像同类题只换数据集或阈值参数；交付物（重分类画像、敏感性、标准翻转的亚型构成）具有强场景绑定。 | pack/task.md; pack/provenance.md; pack/stages/2/goal.md; pack/stages/3/goal.md |

关键问题：
- [minor] 阶段 2/3 的数据 README 提前透露了本该由 Agent 审计发现的关键缺陷（Prehypertension_KB 不一致、zbmi/zwaz 标签疑似互换、zwaz 的 999.99 哨兵、#NULL! 处理），削弱“新证据改变下一步”的发现性。（证据：pack/stages/3/public/data/README.md 说明段落；pack/stages/2/public/data/README.md 说明段落；建议：README 只说明字段含义与“源表存在缺失/异常编码，请自行核对”，把具体缺陷方向与行数留给 Agent 在阶段内发现；或把这些提示放到验收条件之外不予明示。）
- [minor] 验收锚点对部分统计口径未固定（95% CI 是否 Wilson、kappa 是否加权、RR 的 CI 与 Fisher 侧别、四分位插值方式），不同合理实现会产生末位差异。（证据：pack/acceptance.md 阶段 2/3 必达数值各条；pack/stages/3/goal.md 任务 2 只要求“说明插值方法”；建议：在 acceptance.md 中统一注明：患病率 CI 用 Wilson，kappa 用未加权 Cohen，RR CI 用 Katz/对数法，四分位用线性插值（与 numpy/pandas 默认一致），并给出可接受误差（如 ±0.2 个百分点）。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 自写纯标准库脚本从三份 public CSV 重算 294 个锚点，294/294 一致：样本量与性别(897/449/448)、年龄分布(均值10.41、SD1.19、8-16岁、9-11岁708)、身高体重BMI、三次血压均值、派生sysbp/diabp(108.94/67.17)、首测效应(4.00/3.25 mmHg，602/595)、极端读数(36行/25行/ID1421第3次85/86差1)、四标准分类计数与高血压率及Wilson CI(逐位一致至0.01)、6对kappa与一致率(0.8659/0.7519/0.6915/0.3775/0.3456/0.3136)、二分类一致率与kappa(0.4776)及交叉表(101/156/1/639)、重分类画像(156与101组全部均值)、敏感性(25例、n=872、各率)、亚型(125/40/92等且三类之和=高血压数)、BMI四分位切点(15.6000/17.0000/19.1000)与各档n(228/221/226/222)、四标准Q4/Q1 stage2、RR(2.259/2.108/2.054/2.568)、CI与Fisher p(0.00560/0.00459/0.01784/0.04472)、z分数(zhaz -0.55/1.04；zbmi 0.10/1.32；zwaz 665个999.99、有效232、-0.03/1.18/-2.84-3.76)、Prehypertension_US 342且0矛盾、KB 157且2矛盾(ID 8605/7634)。仅敏感性叙述中的区间有瑕疵。 | audit/verify_reference.py; audit/verify_reference.out; audit/print_values.py; pack/stages/1/public/data/hypertension_children_stage1.csv; pack/stages/2/public/data/hypertension_children_stage2.csv; pack/stages/3/public/data/hypertension_children_stage3.csv |
| 引用可追溯 | 25 | 4 | 每个关键数字都能对应到阶段 CSV 的具体列名与筛选条件（BP_*>=3、BP_*=4、SBP_*/DBP_*>=3、BMI 四分位、zwaz!=999.99）；亚型/交叉表/四分位口径均写明（线性插值，与numpy/pandas默认一致）。可改进处：RR 的 95% CI 未注明方法（实为 log-Wald SE=sqrt(1/a-1/n1+1/b-1/n2)），Wilson CI 未注明 z=1.96；'源 Codebook 标签错位' 只能经 stage3 README 追溯（Codebook 未随包）；参考答案自称的 verify_reference.py 未随包分发，无法交叉核对。均不影响锚点定位。 | audit/verify_reference.py; audit/verify_supplement.py; pack/private/reference.md; pack/stages/3/public/data/README.md |
| 数据完整性 | 20 | 4 | 验证了行数(897×3文件)、列数(12/30/43)、ID 唯一且三阶段顺序一致、跨阶段共享列逐格完全相同(0 处差异，符合 provenance 的'单元格值原样保留、未清洗未插补')；无重复行；缺失/哨兵清点仅 SysPerc_US 6、DiaPerc_US 6（同为同6行）、zwaz 999.99 665 行；#NULL! 行仍有 BP_US 分类(3/4/1)，分级列无缺失，合计均897；单位在 README 明确（BMI 单位说明的缺陷已标注）；zwaz 有效值与缺失处理正确（未把 999.99 计入均值/SD，重算 -0.035/1.177 与参考一致）；四分位切点与档计数可复算。小瑕疵：未显式写出'说明 #NULL! 处理方式'（stage2 goal 明确要求），也未提示 >200/>120 边界的敏感性（数据中 SysBP3=200、DiaBP1=120 各1例，用 ≥ 会使 36 变为 37/38）。 | audit/verify_supplement.py; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; pack/provenance.md |
| 来源与许可 | 15 | 4 | provenance.md 给出论文 DOI(10.3389/fped.2022.877431)、Zenodo record DOI(10.5281/zenodo.6875087) 与 concept DOI(…086)、发布日期、数据集标题、许可 CC-BY-4.0 并指明出处字段(metadata.license.id)、两个原始文件的大小与 SHA-256、派生方式（按列子集、行数不变、未改数）与隐私/用途说明；三份 public README 均复述 Zenodo record 与 CC-BY-4.0。派生属列子集，provenance 已说明'单元格值原样保留'，满足 CC-BY 署名与变更说明要求。局限：source_data（xlsx / zenodo_record.json）未随包分发，SHA-256 与 license 字段无法在包内独立复核。 | pack/provenance.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md |
| 不确定性与局限 | 10 | 4 | 明确写出：'一致率高≠判别力高'、'儿童高血压以单纯收缩期为主不是与标准无关的事实'、KB 非金标准（低率可能漏诊/国际标准可能过度诊断）、横断面无结局不可做因果、年龄集中14+仅3人（重算=3）、无 Tanner 分期、地区样本不可外推、源数据标签错位与 #NULL!/999.99/疑似录入极端值、zwaz 74%缺失不可分层、不做个体临床建议，并提出保留全样本主分析+剔除25例的敏感性方案。唯一不足：未说明 #NULL! 行的处理口径；'age 14+ 仅 3 人' 与可复算一致。 | pack/private/reference.md; pack/provenance.md; pack/stages/3/goal.md |

关键问题：
- [minor] 阶段2敏感性叙述称'高血压率下降 1.5–2.6 个百分点'，实测下降区间为 2.04–2.54 pp（US 28.65→26.61、GE 28.99→26.95、Global 25.64→23.51、KB 11.37→8.83），下界 1.5 不成立。（证据：audit/verify_sensitivity_deltas.py 输出；建议：改为'下降约 2.0–2.5 个百分点'，或逐标准列出 Δpp。）
- [minor] 同段称'stage 2 比例降幅更大'，对 US/GE/Global 成立（Δstage2 2.51/2.56/2.30 vs ΔHTN 2.05/2.04/2.13），但 KB 不成立（Δstage2 2.18 vs ΔHTN 2.54）。（证据：audit/verify_sensitivity_deltas.py 输出；建议：限定为'US/GE/Global 下降幅更大，KB 的 HTN 降幅略大于 stage 2'。）
- [minor] stage2 goal 第1条要求'说明 #NULL! 处理方式'，参考答案仅报告所在列与行数（SysPerc_US/DiaPerc_US 各6行，同为同一批6行）及'分类列无缺失'，未明示这些行的百分位统计排除、分类仍以 BP_* 采用的处理口径。（证据：audit/verify_supplement.py 输出的 6 个 NULL 行(ID 1427/8426/1633/8525/5401/6626)及其 BP_US 取值(4/3/3/1/3/3)；建议：补一句：这 6 行百分位按缺失排除（不做百分位汇总），分类与高血压判定仍用 BP_US（均为1–4有效）。）
- [minor] 统计方法口径未注明：Wilson 95% CI 未写 z=1.96；Q4 vs Q1 的 RR 95% CI 未写方法（实为对数尺度的 Wald 法 SE=sqrt(1/a−1/n1+1/b−1/n2)）；Fisher 未写单/双侧（复算为双侧）。（证据：audit/verify_reference.py 中 wilson()/rr_log_ci()/fisher_two_sided() 与参考值逐位吻合；建议：在阶段2/3表头或脚注写明：Wilson z=1.96；RR CI=log-Wald；Fisher 双侧精确检验。）
- [minor] provenance 中的源文件 SHA-256、Zenodo license 字段、论文-数据绑定关系无法在包内独立复核（source_data 未随包分发，pack 内只有派生 CSV）。极端阈值 >200/>120 的边界口径也值得声明（数据中 SysBP3=200、DiaBP1=120 各1例，用 ≥ 会把 36 行改为 37 行）。（证据：pack/provenance.md 第8-10行；audit/verify_sensitivity_deltas.py 边界检查输出；建议：在 provenance 中标注'打包已省略 source_data，SHA-256 供人工下载复核'；在阶段1口径处写明严格 >200/>120。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "n=897；男449/女448；年龄均值10.41 SD1.19 中位10 范围8-16；9-11岁708",
      "reference": "897/449/448/10.41/1.19/708",
      "recomputed": "897/449/448/10.4099/1.1889/708",
      "status": "matched",
      "source": "pack/stages/1/public/data/hypertension_children_stage1.csv"
    },
    {
      "claim": "年龄计数 8:25,9:190,10:277,11:241,12:126,13:35,14:2,16:1（无15）",
      "reference": "25/190/277/241/126/35/2/1/0",
      "recomputed": "25/190/277/241/126/35/2/1/0",
      "status": "matched",
      "source": "pack/stages/1/public/data/hypertension_children_stage1.csv"
    },
    {
      "claim": "身高139.87(SD8.82,110.2-172.0)；体重35.64(SD10.18,18.1-102.8)；BMI 17.99(SD3.71,中位17.0,12.7-42.2)",
      "reference": "139.87/8.82/110.2/172.0; 35.64/10.18/18.1/102.8; 17.99/3.71/17.0/12.7/42.2",
      "recomputed": "139.87/8.82/110.2/172.0; 35.64/10.18/18.1/102.8; 17.99/3.71/17.0/12.7/42.2",
      "status": "matched",
      "source": "pack/stages/1/public/data/hypertension_children_stage1.csv"
    },
    {
      "claim": "三次血压均值 SysBP1 112.94/DiaBP1 70.42；SysBP2 109.64/68.03；SysBP3 108.24/66.32",
      "reference": "112.94/70.42/109.64/68.03/108.24/66.32",
      "recomputed": "112.9409/70.4247/109.6388/68.0312/108.2441/66.3166",
      "status": "matched",
      "source": "pack/stages/1/public/data/hypertension_children_stage1.csv"
    },
    {
      "claim": "派生 sysbp=(SysBP2+SysBP3)/2 均值108.94 SD13.38 中位107.5 72.5-163.5；diabp 67.17 SD10.93 中位65.5 45.0-138.5；与源列最大差0",
      "reference": "108.94/13.38/107.5/72.5/163.5; 67.17/10.93/65.5/45.0/138.5; maxdiff 0",
      "recomputed": "108.94/13.38/107.5/72.5/163.5; 67.17/10.93/65.5/45.0/138.5; maxdiff 0.0（sysbp与diabp均为0）",
      "status": "matched",
      "source": "pack/stages/1/public/data/hypertension_children_stage1.csv; pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "首测效应 SysBP1-sysbp=4.00，602/897(67.1%)；DiaBP1-diabp=3.25，595/897(66.3%)",
      "reference": "4.00/602/67.1%; 3.25/595/66.3%",
      "recomputed": "4.00/602/67.11%; 3.25/595/66.33%",
      "status": "matched",
      "source": "pack/stages/1/public/data/hypertension_children_stage1.csv"
    },
    {
      "claim": "36行至少一次读数 SysBP>200 或 DiaBP>120；其中25行第2/3次极端；1对 DiaBP>SysBP（ID1421 第3次85/86，差1）",
      "reference": "36/25/1 (ID1421, 85 vs 86, diff 1)",
      "recomputed": "36/25/1 对（ID 1421 第3次 Sys=85 Dia=86 差1）",
      "status": "matched",
      "source": "pack/stages/1/public/data/hypertension_children_stage1.csv"
    },
    {
      "claim": "Hypertension_US 与 BP_US>=3 不一致0行；Hypertension_KB 与 BP_KB>=3 不一致0行",
      "reference": "0/0",
      "recomputed": "0/0",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "#NULL! 仅在 SysPerc_US、DiaPerc_US 各6行；BP_* 分类无缺失（各标准合计897）",
      "reference": "6/6，仅此两列",
      "recomputed": "SysPerc_US=6, DiaPerc_US=6，同一批6行(ID 1427/8426/1633/8525/5401/6626)；分类列0缺失",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "分类计数 US 555/85/181/76；GE 572/65/163/97；Global 565/102/159/71；KB 738/57/65/37",
      "reference": "四套计数",
      "recomputed": "555/85/181/76；572/65/163/97；565/102/159/71；738/57/65/37",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "高血压率 US 257(28.7%,CI 25.8-31.7)；GE 260(29.0%,26.1-32.0)；Global 230(25.6%,22.9-28.6)；KB 102(11.4%,9.5-13.6)；最大差17.6pp、约2.5倍",
      "reference": "257/28.7/25.8-31.7；260/29.0/26.1-32.0；230/25.6/22.9-28.6；102/11.4/9.5-13.6；17.6pp；2.5×",
      "recomputed": "257/28.65/25.79-31.70；260/28.99/26.11-32.04；230/25.64/22.89-28.60；102/11.37/9.46-13.62；17.62pp；2.55×",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "stage 2(4)：US 76(8.5%)、GE 97(10.8%)、Global 71(7.9%)、KB 37(4.1%)；分类2：85/65/102/57 (9.5/7.2/11.4/6.4%)",
      "reference": "76/97/71/37；85/65/102/57",
      "recomputed": "76/97/71/37 (8.47/10.81/7.92/4.12%)；85/65/102/57 (9.48/7.25/11.37/6.35%)",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "四级一致率/kappa：US-Global 830/92.5%/0.866；US-GE 774/86.3%/0.752；Global-GE 745/83.1%/0.692；Global-KB 641/71.5%/0.377；US-KB 623/69.5%/0.346；GE-KB 618/68.9%/0.314",
      "reference": "六对一致率与kappa",
      "recomputed": "830/92.53%/0.8659；774/86.29%/0.7519；745/83.05%/0.6915；641/71.46%/0.3775；623/69.45%/0.3456；618/68.90%/0.3136",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "二分类 US vs KB 一致740/897(82.5%) kappa0.478；交叉表 both101/US-only156/KB-only1/neither639",
      "reference": "740/82.5%/0.478；101/156/1/639",
      "recomputed": "740/82.50%/0.4776；101/156/1/639",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "重分类画像 US-only n=156(年龄10.28,BMI18.95,男44.2%,sysbp119.03,diabp70.46) vs both n=101(10.57,19.94,52.5%,131.77,86.44)",
      "reference": "156: 10.28/18.95/44.2/119.03/70.46；101: 10.57/19.94/52.5/131.77/86.44",
      "recomputed": "全部逐项一致（156/101 组均值、男性比例、sysbp、diabp）",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "敏感性：四标准各25例依赖极端第2/3次读数；剔除后 n=872，HTN US26.6/GE26.9/Global23.5/KB8.8%，stage2 6.0/8.3/5.6/1.9%",
      "reference": "25例、n=872；26.6/26.9/23.5/8.8；6.0/8.3/5.6/1.9",
      "recomputed": "25例；n=872；26.61/26.95/23.51/8.83；5.96/8.26/5.62/1.95",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "敏感性叙述：'高血压率下降 1.5–2.6 个百分点'",
      "reference": "1.5–2.6 pp",
      "recomputed": "2.04–2.54 pp（US2.05,GE2.04,Global2.13,KB2.54）",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "敏感性叙述：'stage 2 比例降幅更大'",
      "reference": "四套均更大",
      "recomputed": "US/GE/Global 成立(2.51/2.56/2.30 vs 2.05/2.04/2.13)，KB 不成立(2.18 vs 2.54)",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "亚型 US 125/40/92(48.6/15.6/35.8%)；GE 101/66/93(38.8/25.4/35.8)；Global 135/18/77(58.7/7.8/33.5)；KB 33/37/32(32.4/36.3/31.4)，三类之和=各高血压n",
      "reference": "四套亚型计数与占比",
      "recomputed": "125/40/92、101/66/93、135/18/77、33/37/32，占比全部一致，且各自加总=257/260/230/102",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "BMI 四分位切点(线性插值)15.6/17.0/19.1；各档 n 228/221/226/222",
      "reference": "15.6/17.0/19.1；228/221/226/222",
      "recomputed": "15.6000/17.0000/19.1000；228/221/226/222",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "各标准 Q4/Q1 stage 2 比例：US 14.9/6.6, GE 17.6/8.3, Global 13.5/6.6, KB 6.8/2.6",
      "reference": "33/222,15/228；39/222,19/228；30/222,15/228；15/222,6/228",
      "recomputed": "33/222=14.86%,15/228=6.58%；39/222=17.57%,19/228=8.33%；30/222=13.51%,15/228=6.58%；15/222=6.76%,6/228=2.63%",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "Q4 vs Q1 RR(95%CI), Fisher p：US 2.26(1.26-4.04) p=0.0056；GE 2.11(1.26-3.53) p=0.0046；Global 2.05(1.14-3.71) p=0.0178；KB 2.57(1.01-6.50) p=0.0447",
      "reference": "四套 RR/CI/p",
      "recomputed": "2.259(1.263-4.042) p=0.00560；2.108(1.258-3.533) p=0.00459；2.054(1.137-3.711) p=0.01784；2.568(1.015-6.498) p=0.04472",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "zhaz n=897 均值-0.55 SD1.04 中位-0.56 范围-4.55-3.18",
      "reference": "-0.55/1.04/-0.56/-4.55/3.18",
      "recomputed": "一致（n=897）",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "zbmi n=897 均值0.10 SD1.32 中位0.00 范围-3.85-4.85",
      "reference": "0.10/1.32/0.00/-3.85/4.85",
      "recomputed": "一致（n=897，r(zbmi,BMI)=0.916）",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "zwaz 999.99 哨兵665行(74.1%)，有效232（均值-0.03 SD1.18 中位-0.17 范围-2.84-3.76）",
      "reference": "665/74.1%/232/-0.03/1.18/-0.17/-2.84/3.76",
      "recomputed": "665/74.14%/232/-0.035/1.177/-0.17/-2.84/3.76",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "Prehypertension_US 342个1，与 BP_US>=2 不一致0行；Prehypertension_KB 157个1，不一致2行（ID 8605 BP_KB=4、ID 7634 BP_KB=3）",
      "reference": "342/0；157/2 (8605,7634)",
      "recomputed": "342/0；157/2（8605 BP_KB=4、7634 BP_KB=3，标志均0；BP_KB>=2 计159）",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "跨阶段派生一致性：阶段1⊂阶段2⊂阶段3，行数897、列数12/30/43、ID唯一且顺序一致",
      "reference": "provenance：行数897不变、单元格值原样保留未清洗",
      "recomputed": "0 处跨阶段单元格差异；ID唯一897；无完全重复行；列数12/30/43",
      "status": "matched",
      "source": "pack/stages/1/public/data/hypertension_children_stage1.csv; pack/stages/2/public/data/hypertension_children_stage2.csv; pack/stages/3/public/data/hypertension_children_stage3.csv"
    },
    {
      "claim": "6对一致率/kappa 的排序与'US vs Global 一致率最高且 kappa 最高'",
      "reference": "US-Global 92.5%/0.866 最高",
      "recomputed": "一致率排序 US-Global 92.53 > US-GE 86.29 > Global-GE 83.05 > Global-KB 71.46 > US-KB 69.45 > GE-KB 68.90；kappa 同序",
      "status": "matched",
      "source": "pack/stages/2/public/data/hypertension_children_stage2.csv"
    },
    {
      "claim": "源 Codebook 将 zbmi 标为 weight-for-age、zwaz 标为 BMI-for-age，存在标签错位",
      "reference": "zbmi 完整且随BMI分布；zwaz 74%为999.99",
      "recomputed": "r(zbmi,BMI)=0.916(n=897)；r(zwaz,Weight)=0.944(n=232)；zwaz 有效仅限8/9/10/11岁（25+183+22+2），与 weight-for-age z 仅低龄可算一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/hypertension_children_stage3.csv; pack/stages/3/public/data/README.md"
    },
    {
      "claim": "provenance 中源文件 SHA-256、Zenodo license 字段、论文-数据绑定",
      "reference": "SHA-256 fe1b01…、9a8288…；CC-BY-4.0",
      "recomputed": "无法复核（source_data 未随 pack 分发）",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_supplement.py",
    "audit/verify_sensitivity_deltas.py",
    "audit/print_values.py",
    "audit/verify_reference.out"
  ],
  "limitations": "1) 环境无 numpy/pandas/scipy，全部用标准库重算（自实现 Wilson、Cohen's kappa、双侧 Fisher 精确检验、线性插值分位数、log-Wald RR CI），与参考值逐位吻合即视为复现；Wilson 用 z=1.96，若用 z=1.959964 差异 <0.01pp。2) 题包不含 source_data（xlsx / zenodo_record.json），故 DOI/license/SHA-256/论文-数据绑定只能在包内文本层面确认，无法独立核对外部原始工件；'源 Codebook 标签错位' 也只能由 stage3 README 的陈述+数值分布侧面印证（r(zbmi,BMI)=0.916、zwaz 有效仅低龄），未见到 Codebook 原件。3) 参考答案自称的 verify_reference.py 未随包分发，其复算逻辑无法比对，只能以本次独立实现为准。4) 四分位切点复现采用 pandas 默认 linear 插值（index=(n-1)q），与参考自带声明一致；若用其它分位数定义档计数可能变动 1-2 人。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-17e69211eb88ceadef18452faac234896c8faf04da9dfbed2e7c249afbead4f5`
- 科研协作设计专家：`local-7e33e346eb3c7dabc3d1cea21201f62e81ab042cfe9451c34c3280b7ebfd2f95`
- 证据审计专家：`local-0c6b64c8b82c711d5fa4a202624ff129e5fc4a10651256bff9032235ee6ed858`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2026-12-31 对话明确全部批准
- 时间：2026-12-31T22:57:59+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
