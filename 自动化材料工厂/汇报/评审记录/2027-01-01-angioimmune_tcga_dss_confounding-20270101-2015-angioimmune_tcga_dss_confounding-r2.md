# 题包评审报告：angioimmune_tcga_dss_confounding / 20270101-2015-angioimmune_tcga_dss_confounding-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:17:52+08:00 · 完成：2027-01-01T20:17:52+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | pass | 假设设计、样本框审计与口径区分到位，抽查的几十个数值与公开 CSV 完全吻合，无编造或外推；仅存时间原点未定义、`.cr` 语义为推断、以及粗死亡端点支撑核心结论略偏乐观三处 minor 问题。 |
| 科研协作设计专家 | 90.0 | pass | 三阶段递进自然，新证据确实迫使假设翻转（阶段 2 的簇 2 劣势被阶段 3 的 MH RR 1.014 与样本框审计解释掉）；数据与工具足以在有限轮次内复算，验收项具体可查且与公开 CSV 一致（簇 3,635/3,572/2,960、事件 2,577、全帧 11,069 均已核对）；扣分在阶段 2/3 验收条目的重复，以及部分数值缺少容差和引用失效路径。 |
| 证据审计专家 | 100.0 | pass | 参考答案的全部关键数值、趋势与样本框审计结果均可由公开 CSV 独立复算，数据完整性无异常，来源许可与局限说明充分；仅有一处 C6 亚型内比较未标簇号的轻微表述瑕疵。 |

- **总分：90.42 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：泛癌 angio-immune 簇与 5 年 DSS 的关联是否被癌种构成混杂、是否在 Thorsson 免疫亚型之外独立。三个相互竞争的假设（H_confound / H_independent / H_immune）互相排斥，并且各自配套了下一步可检验的定量判据（MH RR 0.9–1.1 与标准化差 <1–2 pp、RR>1.3 或 <0.8、亚型内差异消失），符合领域内正确的推断逻辑。题包明确说明本包无 ICI 治疗或响应数据、不能复现论文的 ICB 预测结论（pack/task.md 末段、pack/private/reference.md 第 79 行），避免了对论文主题的外推错误。未发现明显科学错误：无生存的阶段 1 不得估计生存；簇标签为表达聚类，不得作因果解释；以标准 7 组 Thorsson 亚型（含 NA）对照合理。 | pack/task.md#研究问题与三阶段; pack/stages/1/goal.md#4; pack/private/reference.md#L75-L79; pack/acceptance.md#阶段1 |
| 量纲、单位与条件 | 25 | 3 | 单位与口径基本完整且一致：5 年 = 1,825 天、DSS 时间以天计、KM 用乘积限 + Greenwood SE、5 年粗死亡比例定义为 事件≤1825/组 n，并反复强调 KM 与粗比例两个口径不可混用（reference L8、L84；acceptance 通用第 3 条），各分母 11,069/10,167/9,691/9,597 全文区分清楚；中位 740 天已正确标注为“事件+删失合并的中位观察时间，非 reverse-KM 中位随访”（provenance L34、stage 2 goal 任务 1）。两处不足：(1) 全套文件均未定义 DSS 时间的起点（诊断、手术、采样？），5 年切点在生存分析中依赖时间原点，属于条件描述缺口；(2) 阶段 2 goal 把源列名 `DSS.time.cr` 直接解读为“作者已做竞争风险处理”，该语义来自列名推断而非题包内可核验的 README 引用，应标为假设。1,825 天未计闰日（1,826 天）为惯例性近似，影响可忽略。 | pack/stages/2/goal.md#1; pack/stages/2/public/data/data_contract.md#L14-L15; pack/private/reference.md#L8; pack/provenance.md#L34; pack/stages/2/goal.md#3 |
| 对照与可比性 | 25 | 3 | 对照与可比性处理扎实：三套样本框逐一审计（全帧 11,069 / 含亚型 10,167 / 可解析生存 9,691 / 交集 9,597），并指出 94 人未匹配须显式排除而非当作 NA；识别 LAML 173 例 100% 属簇 3 且无生存记录，因而簇 3 估计不含白血病（reference L66、stage 3 goal 任务 1），这是容易漏掉的关键不可比因素；NA 免疫亚型 1,041 行单独成组保留；分层合并以癌种为层、直接标准化限定于三簇均 n≥10 的共同 20 癌种并做全帧 Total_n 权重敏感性分析，组间比较条件明确；癌种内小样本（LGG 簇 3 n=2、KIRC 簇 3 n=21、PRAD 簇 3 n=10）被点名剔除或标注不稳定。不足：同为亚型内簇间差异只做粗比例描述，未做正式检验（题包已自承，reference L78）；跨帧覆盖比以 aliquot 为分母、阶段 1/2 为患者级，仅以近似口径说明（provenance L35）；癌种内分层的年龄/分期/治疗不可调整，且簇与免疫亚型都强依赖癌种，未讨论二者在癌种内的联合结构。 | pack/stages/3/goal.md#1; pack/private/reference.md#L64-L74; pack/provenance.md#L29-L35; pack/acceptance.md#阶段2 |
| 数据与结论一致性 | 25 | 3 | 抽查核对全部吻合：stage 1 BRCA=1,085、ACC+KIRP+BLCA=771（预期 78+285+408）、KICH+PCPG+DLBC+LAML=464（预期 65+178+48+173）、KICH/PCPG 簇 1=234（预期 60+174）、LIHC 286/368=77.7%；跨表内部一致（簇合计 3,635/3,572/2,960 与 10,167 行、3×7 交叉表行/列合计、亚型合计 10,167 均闭合）；stage 2 事件数计数=2,577、无 LAML、BRCA 簇 1=455/簇 2=386、UCEC 簇 1=183、KIRC 簇 3=21、PRAD 簇 3=10，与参考逐项一致；log-rank 观察/期望合计均等于 2,577/2,547；`dss_time_days>=1825` 约 1,632/9,691=16.8% 与计数 1,661（含 1800–1824 段）相容。结论上限控制得当：明确无法验证论文的 ICI 响应预测、说明 MH/标准化并非因果调整、承认 CH 端点偏倚。扣分点：核心推断（MH RR(2v1)=1.014 → H_confound 获支持）建立在把 5 年内删失者当作非死亡的粗二分类端点之上，而全队列仅 16.8% 有 ≥5 年随访（粗死亡 19.95% 对应 1−KM=31.2%，偏倚量级不小），题包虽在 reference L86 与 acceptance 中自陈该风险并要求“KM/Cox 口径确认”，但总结论仍以支持口吻给出；属披露充分的证据强度偏乐观，而非编造或无数据支持。 | pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv; pack/stages/3/public/data/cancer_type_cluster_counts.csv; pack/private/reference.md#L84-L88; pack/acceptance.md#阶段3 |

关键问题：
- [minor] DSS 时间原点（诊断时间、手术时间或采样时间）在全部 goal/data_contract/provenance 中均未定义，5 年切点依赖该原点（证据：pack/stages/2/public/data/data_contract.md#L14 只写“疾病特异生存时间（天）”；pack/stages/1/goal.md 与 pack/task.md 均未提及时间起点；建议：在 stage 2 data_contract 与 goal 中补一句时间原点（如 TCGA 的 days from diagnosis）或显式声明“题包不提供时间原点，5 年切点按源列原值解释”，并写入局限）
- [minor] 阶段 2 goal 将列名后缀 `.cr` 直接断言为“作者已做竞争风险处理”，该语义无题包内可核验来源，属未标注的推断（证据：pack/stages/2/goal.md#第 3 段；pack/stages/2/public/data/data_contract.md#L14；建议：改为“列名自带 .cr 后缀，常见含义为 competing-risks 处理；本包未提供其处理细节，仅按原列数值使用”，并列为局限）
- [minor] 以粗 5 年死亡（删失当非死亡，仅 16.8% 有 ≥5 年随访）作为 MH 分层与直接标准化的主端点，据此给出“H_confound 获支持”的总结论，证据强度略高于该估计量的稳健性（证据：pack/private/reference.md#L76（H_confound 获支持）与 #L86（自陈删失偏倚、需 KM/Cox 确认）；pack/acceptance.md#阶段3 局限末句；建议：把该结论显式降级为“在粗 5 年死亡口径下 H_confound 获支持；因早期删失很重，结论需癌种分层 KM/Cox 确认”，并在验收条件中要求报告 1−KM 与粗死亡在分层后方向是否一致）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段有明确的推进逻辑，并非同一问题换参数：阶段 1 不含生存数据，因此只能建立簇与癌种、免疫亚型的关联，并提出竞争假设；阶段 2 首次引入 DSS 时间、事件，用 KM、log-rank、免疫亚型对照和癌种内方向统计把假设量化为可检验判据；阶段 3 再加入全样本框（11,069 个 aliquot 与 33 个癌种的侧表），做三套样本框审计、Mantel-Haenszel 合并 RR 与两种权重的直接标准化，最后回到主问题的可证伪裁决。唯一重复之处是阶段 2 与阶段 3 都要求统计同样三个方向计数（簇 2 高于簇 1 9/20、簇 3 低于簇 1 16/20、簇 3 低于簇 2 17/20），以及同样那些例外癌种清单，阶段 3 在这一点上没有引入新证据。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增资料都会强迫研究者改变结论或补充证据，而不仅仅是补充图表：阶段 1 的结论是簇 2 占比高的癌种不同，这会预判阶段 2 出现混杂；阶段 2 的粗比较显示簇 2 的 5 年 DSS 最差（KM 0.5540 对 0.6877，log-rank χ²=111.37），但 7 组免疫亚型对照中 C4 的 0.4786 与 C6 的 0.4832 低于最差的簇 2，这直接推翻“簇只是免疫亚型换名”的简单判断，并把 H_immune 检验推到亚型内分层。阶段 3 的新样本框数据（阶段 1 的 10,167 行、阶段 2 的 9,691 行、全帧 11,069 行三套并存；LAML 的 173 例 100% 落在簇 3 且无生存记录；全帧比阶段 1 多 902 例）把阶段 2 的粗结论翻转为 MH RR（2 vs 1）1.014、标准化后差 0.22 个百分点，从而支持 H_confound；同时要求说明簇 3 的估计不含白血病，以及删失-簇相关可能带来的偏倚。这正是新证据改变下一步决策的设计。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/acceptance.md |
| 可交互完成性 | 20 | 3 | 数据和工具都能满足要求：三份公开 CSV 都只有几千到一万余行，任务说明给出了 MH 合并 RR 公式、5 年窗口、权重定义与分层纳入规则，pack/scripts/analyze.py 提供只使用标准库的参考实现（手写 KM+Greenwood、超几何方差 log-rank、χ²、MH、直接标准化），Agent 可在有限轮次内完成复算并写出报告、代码和 CSV。但单阶段的交付负担较重：每阶段都要同时产出 report.md、evidence 汇总表、可复现代码，并核对数十个精确数值（阶段 2 还要有 7 组 log-rank 的观察/期望、6 大癌种内表、20 个癌种的清单），在有限轮次内出错并返工的成本不低。 | pack/scripts/analyze.py; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 3 | 验收项高度可检查：逐条给出可核对的行数、样本量、χ² 与 df、KM/SE（4 位小数）、粗 5 年死亡比例、MH RR（3 位小数）、标准化百分比、方向计数分母，并分别对 χ² 给出 ±1/±0.5 的容差；同时列出了必须出现的结论性判断（χ² 不能证明独立、H_immune 不得凭边际 χ² 判为拒绝）、必须覆盖的局限清单、必须有复算脚本，以及禁项（leak marker 不出现在 public/ 中、不得给出个体临床建议）。扣分点有二：一是 KM S(1825) 与标准化比例都给了精确值，却没有说明容差，而 1825 的边界取法（<= 或 <）与并列顺序会让实现出现微小差异；二是第 35 行验收项指向不存在的路径 `task_candidate/scripts/...`（本包实际在 `pack/scripts/` 下），而且检查的是题包自身是否带脚本，而不是解答交付物，解答者无法控制这一点。 | pack/acceptance.md; pack/provenance.md; pack/private/reference.md |
| 题目区分度 | 15 | 4 | 题目不是泛癌生存比较的通用模板：它绑定 Subramanian 2023 的 angio-immune 三簇标签，核心张力是簇与癌种的强关联（Cramér's V≈0.511、LAML 173/173 全为簇 3、DLBC 48/48 全为簇 3），以及三套样本框互不一致（全帧 11,069 行、带免疫亚型注释 10,167 行、可解析生存 9,691 行，其中生存表缺 LAML 且 94 人未匹配），因此落在“簇间差异是真实信号还是癌种构成混杂”的方法学争点上；交付物还专门要求说明本包无法验证论文的 ICI 响应预测。这种混杂审计与全帧覆盖审计的组合与只比较参数的其他题包区分度足够。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md; pack/private/reference.md |

关键问题：
- [minor] 阶段 2 与阶段 3 的验收条件重复要求同样的癌种内方向计数与例外癌种清单（9/20、16/20、17/20 以及 BLCA/KIRC/ESCA/PAAD/TGCT），阶段 3 没有产生新判断。（证据：pack/acceptance.md 第 23 行与第 32 行内容近乎重复；建议：阶段 3 改为只要求复查并更新方向计数（例如说明这些计数如何支持或反驳阶段 2 的初步判断），或改成使用全帧分母下的异质性检查。）
- [minor] KM S(1825) 与直接标准化比例给到了 4 位和 2 位小数的精确值，却没有给出容差；同时 1825 边界取法与并列时间处理方式都不明确，容易把正确实现误判为不达标。（证据：pack/acceptance.md 第 19、21、31 行（KM/标准化值无 ± 容差），第 20、21 行对 χ² 与 log-rank 明确给出 ±0.5 容差；建议：写明 1825 天边界的取法（<=1825），并给 KM 值与标准化比例加 ±0.002、±0.1 个百分点容差。）
- [minor] 验收项引用了不存在的路径，而且评价对象是题包而不是解答。（证据：pack/acceptance.md 第 35 行“题包内提供复算脚本副本（`task_candidate/scripts/build_public_data.py`、`scripts/analyze.py`）”，本包实际路径为 pack/scripts/；建议：改为“解答需在 evidence/ 下提交可复算脚本”，并删除对不存在的 `task_candidate/` 路径的引用。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用独立脚本从三阶段公开 CSV 重算，阶段 1 的行数/簇计数/免疫亚型计数/top-10/3×7 交叉表与 χ²、3×33 χ² 与 Cramér's V，阶段 2 的队列审计/匹配数/KM 与 Greenwood SE/粗 5 年死亡/log-rank，阶段 3 的全帧计数/覆盖比例/MH RR/直接标准化/方向计数均与参考答案一致。 | pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv; pack/stages/3/public/data/cancer_type_cluster_counts.csv; pack/stages/3/public/data/cluster_all_samples.csv; audit/verify_reference.py; audit/verify_output.json |
| 引用可追溯 | 25 | 4 | 每个关键数值均能对应到明确阶段的数据文件、字段口径、筛选条件（如三簇均 n≥10 的 20 癌种、匹配 9,597 人、5 年=1,825 天）及样本量；阶段 1/2/3 的引用文件与分组条件清晰。仅 C6 亚型内表述未标簇号，属轻微表述问题，不影响可追溯性。 | pack/private/reference.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 公开 CSV 无空字段、无重复患者或 aliquot、簇标签/免疫亚型/事件取值均合法、无负生存时间、无癌种错配；side table 的 Total_n 与三簇之和一致、prop 与计数一致；生存表 9,691 个 aliquot 全部存在于全帧且簇标签全部一致。三套样本框差异与 provenance 描述完全一致。 | pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv; pack/stages/3/public/data/cancer_type_cluster_counts.csv; pack/stages/3/public/data/cluster_all_samples.csv; audit/verify_output.json |
| 来源与许可 | 15 | 4 | provenance 明确给出论文 DOI、Dryad DOI、Zenodo record/DOI、CC0-1.0 许可、源文件 SHA-256、派生规则与已知数据缺口；派生关系与公开 CSV 的规模、字段一致。许可与来源信息完整明确。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考答案明确区分 KM 与粗 5 年死亡，说明 5 年时在险人数少、早期删失可能造成偏倚、三套样本框不可混用、LAML 无生存、样本量小的癌种不稳定、未做 Cox/多变量和亚型内正式检验、无 ICI 治疗/响应数据、不能作因果推断，并给出 H_confound/H_independent/H_immune 的证据强弱与所需后续证据。 | pack/private/reference.md; pack/acceptance.md; pack/stages/2/goal.md; pack/stages/3/goal.md; audit/verify_output.json |

关键问题：
- [minor] 阶段 2 免疫亚型内 C6 的表述只写“C6：36.1% vs 39.1%”；独立复算显示 36.14% 为簇 2、39.13% 为簇 1，而簇 3 为 29.55%。数值本身可复现，但未标簇号，且与验收条件要求的“C6 簇 3 29.5% vs 簇 1 39.1%”示例不一致，读者可能误读。（证据：pack/private/reference.md 第78行；audit/verify_output.json 中 stage2.immune_within_cluster_crude_pct.C6：簇1=39.1304%、簇2=36.1446%、簇3=29.5455%；建议：在该句明确标注簇号，并补充“C6 簇 3 29.55% vs 簇 1 39.13%”作为验收要求的示例。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1：10,167 行、10,167 唯一患者、33 癌种",
      "reference": "10,167 / 10,167 / 33",
      "recomputed": "10,167 / 10,167 / 33",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "阶段 1 簇计数为 3,635 / 3,572 / 2,960",
      "reference": "3,635 / 3,572 / 2,960",
      "recomputed": "3,635 / 3,572 / 2,960",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "阶段 1 免疫亚型计数 C1–C6/NA 为 2,416/2,591/2,397/1,157/385/180/1,041",
      "reference": "2,416 / 2,591 / 2,397 / 1,157 / 385 / 180 / 1,041",
      "recomputed": "2,416 / 2,591 / 2,397 / 1,157 / 385 / 180 / 1,041",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "阶段 1 top-10 癌种及样本数",
      "reference": "BRCA 1,085、UCEC 541、HNSC 516、KIRC 515、LGG 514、LUAD 511、THCA 501、PRAD 494、LUSC 487、SKCM 469",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "3×7 簇×免疫亚型交叉表与 χ²=3234.94（df=12）",
      "reference": "χ²=3234.94，df=12；簇 1 C3 36.7%，簇 2 C1 30.5%，簇 3 C2 51.9%",
      "recomputed": "χ²=3234.9424，df=12；36.699%、30.543%、51.926%",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "簇×癌种 3×33 χ²=5314.81（df=64），Cramér's V≈0.511",
      "reference": "5314.81，df=64，V≈0.511",
      "recomputed": "5314.8122，df=64，V=0.51125",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "≥90% 样本落在同一簇的癌种",
      "reference": "DLBC 簇3 48/48、LAML 簇3 173/173、KICH 簇1 60/65、PCPG 簇1 174/178",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "阶段 1 簇 2 占比最高的 ≥100 癌种",
      "reference": "LIHC 77.7%、KIRP 63.5%、PAAD 62.1%、ESCA 54.9%、BLCA 53.2%、OV 45.5%、UCEC 43.8%",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "阶段 2 队列：9,691 行、9,691 唯一患者、事件 2,577（26.59%）、32 癌种、簇 n=3,553/3,457/2,681、中位时间 740 天、缺 LAML",
      "reference": "9,691；2,577（26.59%）；32；3,553/3,457/2,681；740；缺 LAML",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "与阶段 1 按 patient_barcode 匹配 9,597、未匹配 94、簇标签一致 9,597/9,597",
      "reference": "9,597 / 94 / 9,597",
      "recomputed": "9,597 / 94 / 9,597",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "按簇 5 年 KM S(1825) 与 Greenwood SE",
      "reference": "簇1 0.6877/0.0109；簇2 0.5540/0.0123；簇3 0.6506/0.0135",
      "recomputed": "0.68771/0.01086；0.55402/0.01226；0.65064/0.01347",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "按簇粗 5 年死亡比例",
      "reference": "簇1 709/3,553=19.95%；簇2 990/3,457=28.64%；簇3 576/2,681=21.48%",
      "recomputed": "709/3,553=19.955%；990/3,457=28.638%；576/2,681=21.485%",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "3 组 log-rank χ²=111.37、df=2，观察/期望 824/1005.1、1101/852.8、652/719.0",
      "reference": "111.37；824/1005.1、1101/852.8、652/719.0",
      "recomputed": "111.374；824/1005.1、1101/852.8、652/719.0",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "7 组免疫亚型 5 年 KM/SE 与 n",
      "reference": "C1 2300/0.5932/0.0150；C2 2453/0.5866/0.0143；C3 2354/0.7600/0.0131；C4 1120/0.4786/0.0226；C5 378/0.7697/0.0359；C6 173/0.4832/0.0522；NA 819/0.6604/0.0206",
      "recomputed": "完全一致（四舍五入到 4 位）",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "7 组免疫亚型 log-rank χ²=303.77（df=6）及观察/期望",
      "reference": "303.77；655/546.8、718/626.0、369/683.6、393/244.3、62/102.2、69/43.4、281/300.7",
      "recomputed": "303.765；完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "亚型内粗 5 年死亡 C6 比较",
      "reference": "C6：36.1% vs 39.1%（未标簇号）",
      "recomputed": "簇2 36.145% vs 簇1 39.130%（簇3 29.545%）",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "20 个三簇均 n≥10 癌种方向计数",
      "reference": "簇2>簇1 9/20；簇3<簇1 16/20；簇3<簇2 17/20",
      "recomputed": "9/20；16/20；17/20",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "6 个最大癌种的簇 n 与 5 年死亡比例",
      "reference": "BRCA 455/8.35%、386/9.84%、234/5.56%；UCEC 183/17.49%、236/14.41%、110/10.00%；KIRC 303/22.44%、198/31.31%、21/57.14%；LGG 451/17.74%、53/24.53%、2/0%；THCA 345/2.32%、114/1.75%、40/0%；PRAD 411/0.97%、74/1.35%、10/0%",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "dss_time_days≥1825 者 1,632/9,691=16.8%",
      "reference": "1,632/9,691=16.8%",
      "recomputed": "1,632/9,691=16.84%",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "阶段 3 侧表 33 行、Total_n 合计 11,069、簇合计 4,108/3,868/3,093",
      "reference": "33；11,069；4,108/3,868/3,093",
      "recomputed": "33；11,069；4,108/3,868/3,093",
      "status": "matched",
      "source": "pack/stages/3/public/data/cancer_type_cluster_counts.csv"
    },
    {
      "claim": "cluster_all_samples.csv 11,069 行、11,069 唯一 aliquot、簇计数一致",
      "reference": "11,069；4,108/3,868/3,093",
      "recomputed": "11,069；11,069；4,108/3,868/3,093",
      "status": "matched",
      "source": "pack/stages/3/public/data/cluster_all_samples.csv"
    },
    {
      "claim": "与阶段 1 比较：28/33 癌种不一致、全帧多 902 个样本、相同 5 个癌种",
      "reference": "28/33；902；DLBC 48、UCS 57、MESO 87、UVM 80、LAML 173",
      "recomputed": "28/33；902；完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/3/public/data/cancer_type_cluster_counts.csv"
    },
    {
      "claim": "阶段 2 完全缺失生存记录的癌种及簇覆盖比例",
      "reference": "LAML；簇1 0.865、簇2 0.894、簇3 0.867",
      "recomputed": "LAML；0.86490、0.89374、0.86680",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv; pack/stages/3/public/data/cancer_type_cluster_counts.csv"
    },
    {
      "claim": "MH 合并 RR 簇2 vs 1 = 1.014（31 层）、簇3 vs 1 = 0.762（27 层）",
      "reference": "1.014（31）；0.762（27）",
      "recomputed": "1.01430（31）；0.76216（27）",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "主直接标准化：20 癌种，簇 n=2,539/3,196/2,425，粗 17.64%/27.57%/22.68%，标准化 25.25%/25.03%/21.41%",
      "reference": "20；2,539/3,196/2,425；17.64/27.57/22.68；25.25/25.03/21.41",
      "recomputed": "20；2,539/3,196/2,425；17.645/27.566/22.680；25.250/25.031/21.413",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "敏感性直接标准化：全帧 Total_n 权重、限定 20 癌种、分母 9,221，结果 25.22%/25.07%/21.54%",
      "reference": "9,221；25.22/25.07/21.54",
      "recomputed": "9,221；25.216/25.067/21.535",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv; pack/stages/3/public/data/cancer_type_cluster_counts.csv"
    },
    {
      "claim": "数据完整性：无空字段/重复/非法标签，侧表合计与比例一致，生存 aliquot 全部在全帧且簇一致",
      "reference": "provenance 与 data_contract 口述",
      "recomputed": "stage1 空字段 0；stage2 空字段 0、唯一 aliquot 9,691；stages total 与 prop 不一致 0；生存 aliquot 在完整帧 9,691/9,691、簇一致 9,691/9,691",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv; pack/stages/3/public/data/cancer_type_cluster_counts.csv; pack/stages/3/public/data/cluster_all_samples.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "本次审计仅依据 pack/ 内公开数据与 provenance 文本；由于 source_data/ 原始 xlsx/README/Zenodo metadata 未随只读题包副本提供，无法独立核对 SHA-256、Dryad/Zenodo 许可字段与 DOI 元数据。KM/log-rank、MH RR 与直接标准化为独立标准实现复算，但未额外使用外部生存分析库交叉验证，也未重算 Cox/多变量模型或免疫亚型内正式检验。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-b1c9876fc4d168a5a34b37033325eb2874e79ded07e337ae89a4e236d5df51aa`
- 科研协作设计专家：`local-669b4b005caabc75ab800a165f9dfad914052a4a22f38d245cd45b52ebd7dc89`
- 证据审计专家：`local-fd4236fe4676357d66228575a5badaf82359721458b049107be5f02dd5796fd2`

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
