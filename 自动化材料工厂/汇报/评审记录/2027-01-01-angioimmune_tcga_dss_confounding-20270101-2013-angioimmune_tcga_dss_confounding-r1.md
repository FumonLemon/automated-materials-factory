# 题包评审报告：angioimmune_tcga_dss_confounding / 20270101-2013-angioimmune_tcga_dss_confounding-r1

- 轮次：r1 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:15:26+08:00 · 完成：2027-01-01T20:15:26+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | revise | 数据真实、数值可复算（簇计数、交叉表、χ²=3234.94、Cramér's V=0.511、三套样本框、事件 2,577、标准化权重分母 9,221 等均与公开 CSV 一致），假设可证伪、口径与单位基本完整；但参考答案对 H_immune 的『被拒绝』结论缺乏检验依据且与自身『未做免疫亚型内分层』的表述矛盾，另有粗 5 年死亡口径的删失偏倚、aliquo |
| 科研协作设计专家 | 80.0 | revise | 三阶段递进与可证伪设计扎实、验收数字详尽，但“三簇均 n≥10 的 20 癌种”与 LGG 簇 3 n=2 自相矛盾、敏感性标准化权重口径不一致，需修正后再放行。 |
| 证据审计专家 | 93.75 | pass | 独立脚本从三阶段公开 CSV 精确复现了参考答案的全部关键数值（阶段1分布/χ²/Cramér's V、阶段2 KM/Greenwood SE/log-rank/MH方向计数、阶段3样本框审计/MH RR/两种直接标准化），三文件无重复与空值、来源许可明确、局限陈述诚实，仅引用了题包外的复算脚本路径这一轻微追溯瑕疵。 |

- **总分：85.0 / 100**（三角色等权平均，最低角色 80.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题（泛癌 angio-immune 簇 1/2/3 的 5 年 DSS 差异是否独立于癌种构成，是否在 Thorsson 免疫亚型之外提供信息）来自 Subramanian et al. 2023（Cell Reports Medicine）的真实 TCGA 数据，是明确可证伪的因果-混杂问题；H_confound / H_independent / H_immune 三个竞争假设在阶段 1 就给出定量预测（MH RR 0.9–1.1、RR>1.3 或 <0.8、标准化差 <1–2 个百分点），并在阶段 2/3 用新增数据逐条检验，无学科硬伤。同时正确声明簇标签是表达聚类、观察性数据不能做因果，也不虚构 ICI 响应字段。少量逻辑瑕疵（H_immune 的判定依据，见 data_claim_consistency）不影响假设本身的可检验性。 | pack/task.md#研究问题与三阶段; pack/stages/1/goal.md#4 竞争假设; pack/stages/2/goal.md#5 定量判据; pack/stages/3/goal.md#5 最终判断 |
| 量纲、单位与条件 | 25 | 3 | 量纲与口径基本完整正确：dss_time_days 明确以天计，5 年用 1,825 天，dss_event=1 定义为疾病特异死亡，KM 用乘积极限+Greenwood SE，粗 5 年死亡比例明确定义为『事件≤1825 且 event=1 / 组 n』并与 KM 严格区分（粗口径与 KM 口径不同这一点在参考中被反复强调），MH RR 公式与标准化权重分母（8,160 / 9,221）写明，比例/SE/RR 小数位约定清楚。扣分点：provenance 与阶段 2 goal 把 dss_time_days 的中位数（740 天，实际是事件+删失合并的中位观察时间）称作『中位随访时间』，口径不严谨（reference 第 84 行已自行纠正但正文仍混用）；另外 5 年取 1,825 天忽略闰年（可接受但未声明），以及把 5 年内删失直接当非死亡的粗风险直接用于 MH/标准化（见 critical_issues）。 | pack/stages/2/public/data/data_contract.md#列; pack/private/reference.md#口径（第7-9行）; pack/provenance.md#已知数据缺口（第34行 中位随访 740 天）; pack/stages/2/goal.md#6 |
| 对照与可比性 | 25 | 3 | 对照与样本框处理总体扎实：三套样本框（11,069/10,167/9,691）逐层审计，9,597 匹配/94 显式排除、匹配部分簇标签 9,597/9,597 一致；Survival 缺 LAML（173 例全为簇 3）被点名并说明对簇 3 外推的影响；Thorsson 的 1,041 个 NA 免疫亚型被保留并明示；癌种内分层限制为三簇均 n≥10 的 20 癌种并点名小样本不稳定（LGG 簇 3 n=2、KIRC 簇 3 n=21）。扣分点：(a) 全帧 cluster_all_samples 是 aliquot 级而阶段 1/2 是患者级，覆盖比例 3,553/4,108 等直接用患者数对比样本数，reference 未说明同患者多 aliquot/键选择问题（阶段 3 data_contract 第 26 行已提醒）；(b) 粗 5 年死亡比较未体现 5 年时在险人数极低（实测 dss_time_days≥1825 仅约 1,628/9,691≈16.8%）带来的删失影响；(c) 宣称拒绝 H_immune 却未做免疫亚型内分层对照。 | pack/private/reference.md#阶段2 队列审计与阶段3 样本框审计（第27-28、64-66行）; pack/stages/3/public/data/data_contract.md#使用注意（第26行）; pack/stages/2/public/data/survival_dss.csv（按 dss_time_days≥1825 筛得 1,628 行）; pack/acceptance.md#阶段2（第18-21行） |
| 数据与结论一致性 | 25 | 3 | 关键数值经抽样复算与公开 CSV 一致：阶段 1 行数 10,167、簇 3,635/3,572/2,960、C1 2,416/C4 1,157/NA 1,041、3×7 交叉表行合计与列合计全部闭合且 χ²≈3235 与手算一致、Cramér's V≈0.511 复算成立（√(5314.81/(10167×2))）；阶段 2 事件 2,577、簇 3,553/3,457/2,681、LAML 缺 173 例、BRCA/UCEC/KIRC/LGG/THCA/PRAD 各簇 n 与搜索计数一致、BLCA 59/211、KIRC 簇3=21、LGG 簇3=2 一致、7 组免疫亚型观察/期望与 n 合计 9,597 和 2,547 事件自洽；阶段 3 侧表 33 癌种合计 11,069/4,108/3,868/3,093、直接标准化 20 癌种全帧权重分母 9,221 与侧表逐项求和精确吻合。未发现编造数值或答案泄漏（public/ 无 leak marker）。扣分点：H_immune 的拒绝结论依赖『C4/C6 低于簇 2』与阶段 1 χ²，这两者并不检验『免疫亚型内簇无区分度』，且 reference 同段承认未做免疫亚型内分层 MH/Cox，结论自相矛盾（见 critical_issues）；『簇 3 低约 3.5–3.8 pp』应为 3.68/3.84 pp。 | pack/private/reference.md#阶段1 交叉表（第16-20行）; pack/private/reference.md#阶段2 表与阶段3（第30-51、67-79行）; pack/stages/3/public/data/cancer_type_cluster_counts.csv; pack/stages/2/public/data/survival_dss.csv; pack/task.md#最终段（不得编造字段） |

关键问题：
- [major] 参考答案（以及验收条款）以『免疫亚型的 C4/C6 5 年 DSS 低于最差簇 2』和阶段 1 的簇×免疫亚型 χ²=3234.94 为依据判定 H_immune『被拒绝』，但 H_immune 的定义是『簇只是免疫亚型的另一种表述、免疫亚型内部不再有区分度』，边际分布比较与 χ² 只能证明两套分类不完全相同，无法检验免疫亚型内部簇是否有区分度；reference 自己也写『本包未做 Cox/免疫亚型内分层 MH，不能宣称独立预后价值已确证』，与『H_immune 被拒绝』直接冲突。（证据：pack/private/reference.md 第51行（反例 C4 0.4786/C6 0.4832 < 簇2 0.5540）、第78行（H_immune 被拒绝）、第79行（未做免疫亚型内分层 MH）；pack/acceptance.md 第22行只要求『不能把 H_immune 当成立』，第33行却要求对三假设给出支持/拒绝判定。；建议：将 H_immune 改为『证据不足以判定（未检验）』或补充免疫亚型分层内的簇对比（例如在每个 C1–C6/NA 层内计算簇 2 vs 1 的 MH RR 或含 subtype+cluster 的 Cox 模型）；在报告中明确区分『簇与免疫亚型不是同一分类（有支持）』与『簇在免疫亚型之外仍有独立预后价值（未检验）』两层结论，并同步修改 acceptance 第22、33行。）
- [minor] MH 合并 RR 与直接标准化的结局是『粗 5 年死亡比例』，把 5 年内删失者当作非死亡；而数据中 dss_time_days≥1825 的个体仅约 1,628/9,691（约 16.8%），早期删失很重，粗风险与 KM 差异极大（簇 1 KM 0.6877 vs 粗死亡 19.95%）。若删失在簇间不平衡，MH RR=1.014 与标准化差 <0.3 pp 的结论会被系统偏倚；参考只列了『未做 Cox/口径不同』，未说明这一方向性偏倚。（证据：pack/stages/2/public/data/survival_dss.csv（按 [0-9]{1,4},event,cluster 统计，dss_time_days≥1825 共 1,628 行；事件 2,577 行）、pack/private/reference.md 第8、84-85行、pack/stages/3/goal.md 第13-16行。；建议：在阶段 3 报告中显式声明该粗风险口径的删失偏倚，并用 KM/伪观测或按癌种分层的 Cox（含 cluster）做敏感性分析，确认簇 2 vs 簇 1 的 RR≈1 结论不依赖于删失假设；至少在验收/参考的局限中补上该条。）
- [minor] 样本框可比性：全帧 cluster_all_samples.csv 是 aliquot 级（11,069 条），而阶段 1（10,167 患者）与阶段 2（9,691 患者）是患者级；参考用『簇全帧 n』做分母计算生存覆盖比例（3,553/4,108≈0.87 等），但未说明同一患者可能贡献多个 aliquot、以及按 patient 还是 aliquot 连接，可能夸大分母、低估覆盖率。阶段 3 data_contract 已提示键与重复问题，但参考答案未落实。（证据：pack/stages/3/public/data/data_contract.md 第26行（aliquot 级、连接前须说明键与重复情况）；pack/private/reference.md 第64-66行（用 4,108/3,868/3,093 作覆盖率分母）。；建议：先检查幸存表 aliquot_barcode 与全帧的唯一性及患者级重复，若存在同患者多 aliquot 则改用患者级去重后的全帧簇计数重算覆盖率，并在报告中写明使用 patient_barcode 还是 aliquot_barcode 连接。）
- [minor] 『中位随访 740 天』的表述不严谨：740 天是 dss_time_days（事件+删失合并）的中位数，属于中位观察时间，不是 reverse-KM 中位随访时间；provenance 与阶段 2 goal 均把它当随访时间叙述，reference 第 84 行虽自行纠正但入库文本仍混用。（证据：pack/provenance.md 第34行（全队列中位随访 740 天）、pack/stages/2/goal.md 第18行（中位随访时间短于 5 年时…）、pack/private/reference.md 第84行（自行澄清非 reverse-KM 中位随访）。；建议：统一改为『dss_time_days 中位数 740 天（事件与删失合并的中位观察时间，非中位随访）』，或按 reverse-KM 计算真实中位随访时间后再报告。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是真正的逐层递进，并非换参数重复：阶段 1 只能做描述和关联（无生存），提出三个竞争假设与可证伪预测；阶段 2 加入 DSS 后先做总体比较，发现簇 2 最差（KM 0.5540 对 0.6877，log-rank χ²=111.37），同时用 7 组免疫亚型对照证伪 H_immune；阶段 3 用样本框审计（全样本框 11,069 相对 10,167 和 9,691；LAML 173 例 100% 簇 3 且无生存；多 902 例无免疫亚型注释）加癌种分层（MH RR 2 vs 1 = 1.014、3 vs 1 = 0.762）和直接标准化（25.25%/25.03%/21.41%）把阶段 2 的“簇 2 最差”结论翻转为“簇 2 劣势主要由癌种构成解释”。探索→假设→验证/决策的叙事完整且结论方向真实改变。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md |
| 新证据能改变下一步 | 25 | 3 | 阶段 2 新增生存数据确实改变了下一步（粗差异出现→必须做分层与标准化，且免疫亚型对照反驳 H_immune）；阶段 3 新增的全样本框确实带来新的审计信息（28/33 癌种计数不一致、全样本框多 902 例、LAML 缺失且 100% 簇 3 会影响簇 3 估计），阶段 3 goal 也明确写“本阶段新增的样本框信息应改变你的下一步”。但扣分点在于：阶段 3 最核心的 MH 合并 RR 与直接标准化其实只依赖阶段 2 的 survival_dss.csv 就能完成，新 CSV 只贡献了敏感性分析权重和样本框审计，且审计结果并未真正改变主结论的量级（MH RR 1.014 与全样本框无关），新数据对“下一步判断”的驱动力偏弱。 | pack/stages/3/goal.md; pack/task.md; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 全部数据是 1 万行以内的公开 CSV，所需方法（Pearson χ²、Cramér's V、KM+Greenwood SE、log-rank、MH 合并 RR、直接标准化）都能只用标准库或 pandas 完成，无需外部数据与工具，样本量适中，有限轮次内可产出报告、代码与证据表。扣分点在验收要求的具体数字极多（每个 χ² 到 2 位小数、KM 到 4 位小数、20 个癌种清单与方向计数、两种权重标准化），其中若干口径在题面未唯一确定（见 critical_issues），会让合规执行仍对不上验收值。 | pack/acceptance.md; pack/stages/2/goal.md; pack/stages/3/public/data/data_contract.md |
| 验收条件可检查性 | 20 | 3 | 验收条件与交付物（report.md、evidence/ 汇总表、可复现代码）对应明确，逐阶段列出可数数字、方法口径（KM/Greenwood、粗 5 年死亡=事件≤1825/组 n）、必须区分的口径（KM 与粗比例）、禁项（leak marker、个体建议），可检查性整体很强。但存在内部矛盾与口径歧义：验收把 LGG 簇 3 n=2 列在“三簇均 n≥10 的 20 癌种”内的例外，与筛选条件直接冲突（实测 survival_dss.csv 中 LGG 簇 3 仅 2 行、KIRC 簇 3 21 行，前者必然不满足 n≥10）；因此 9/20、16/20、17/20 及标准化值 n 2,539/3,196/2,425、25.25%/25.03%/21.41% 无法按陈述规则复现。 | pack/acceptance.md; pack/private/reference.md; pack/stages/2/public/data/survival_dss.csv |
| 题目区分度 | 15 | 3 | 题目高度具体：绑定单一 CC0 数据集（Subramanian et al. 2023 的 angio-immune 簇）、明确提出“三套样本框不一致 + 癌种构成混杂 vs 独立预后信号”的可证伪问题，并使用分层合并 RR 与双权重直接标准化，结论是“粗差异被构成解释、簇 3 仅有弱支持”，并非只换参数的模板题；还要求明确否认能验证论文的 ICI 响应预测，避免常见过度解读。未见与同批其他题包的清单，只能依据题面包内信息给分，故不给满分。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md |

关键问题：
- [major] 阶段 2/3 的“三簇均 n≥10 的 20 癌种”筛选规则与验收/参考答案中把 LGG 作为该集合内方向例外自相矛盾（LGG 簇 3 在 survival_dss.csv 中仅 2 例）。（证据：pack/acceptance.md 阶段 2 “三簇均 n≥10 的 20 癌种…点名方向相反/小样本例子（BLCA、KIRC 簇 3 n=21 57.1%、LGG 簇 3 n=2）”；阶段 3 同样列为 20 癌种例外；pack/private/reference.md 阶段 2 最癌种表 “LGG：…3 2/0%”；直接检索 pack/stages/2/public/data/survival_dss.csv 得到 LGG 簇 3 共 2 行、KIRC 簇 3 共 21 行。；建议：在 stages/2/goal.md 与 stages/3/goal.md 中改成可唯一复现的集合定义，并显式列出这 20 个癌种代码（或把阈值改成实际满足的规则），再按实际集合重算并同步 acceptance.md/reference.md 里的 n（2,539/3,196/2,425）、方向计数（9/20、16/20、17/20）与标准化百分比；若 LGG 确实不满足 n≥10，则删除其在 20 癌种例外清单中的出现，仅作为“被排除的小样本癌种”提及。）
- [major] 阶段 3 敏感性标准化（全帧权重）的权重口径在 goal 与参考答案不一致：goal 写“限定在生存表出现的癌种上”，参考答案实际限定在 20 个共同癌种上（分母 9,221），照 goal 字面执行会用到 32 个癌种（分母 10,896）并得到不同数值。（证据：pack/stages/3/goal.md 第 3 项 “用 cancer_type_cluster_counts.csv 的全帧癌种构成作为权重（限定在生存表出现的癌种上；报告权重分母与癌种数）”；pack/private/reference.md “敏感性：以 cancer_type_cluster_counts.csv 全帧癌种构成为权重（限定在这 20 个可用癌种，分母 9,221）：25.22% / 25.07% / 21.54%”；pack/acceptance.md 阶段 3 同值。；建议：把 stages/3/goal.md 第 3 项的敏感性权重定义明确为“限定在共同 20 癌种上，分母=这 20 个癌种的全帧 Total_n 之和（9,221）”，并在 data_contract/goal 中写出权重的公式。）
- [minor] 验收要求 log-rank χ² 精确到 2 位小数（111.37、303.77）与 χ² 3234.94/5314.81，但未规定并列（ties）处理与期望事件数算法，不同标准实现（如超几何方差 vs 事件时间近似）会有小数级差异，可能误杀正确实现。（证据：pack/acceptance.md 阶段 1/2 的 χ² 值清单；pack/private/reference.md “log-rank 用标准超几何方差 χ²”。；建议：在 stages/2/goal.md 与 acceptance.md 中写明 χ² 的计算口径与容差（例如“允许 ±0.5 的差异”或“给出公式”），或只要求报告公式与数值到 1 位小数。）
- [minor] 阶段 3 新增全样本框数据并未真正进入主结论路径：MH 分层与标准化都只用阶段 2 生存表，新 CSV 仅支撑样本框审计和敏感性权重，题面所说的“新增信息应改变下一步”驱动力偏弱。（证据：pack/stages/3/goal.md 第 1–3 项与 pack/private/reference.md 阶段 3 数值（MH RR 1.014/0.762 均只由 survival_dss.csv 得出）。；建议：可让阶段 3 新增一项真正依赖全帧数据、且能改变结论的检验（例如用全帧簇分布对 LAML 缺失做敏感性/边界分析，或给出全帧与生存表覆盖差对各簇 5 年估计的偏倚方向量化），把“新样本框→结论修正”这条链做实。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本从三阶段公开 CSV 重算了全部关键数字，逐项与参考答案一致：阶段1 10,167行/10,167唯一/33癌种，簇3635/3572/2960，免疫亚型全部计数，top10癌种，3×7交叉表全部单元格与行百分比，χ²=3234.94(df=12)，簇×癌种χ²=5314.81(df=64,Cramér's V=0.511)，≥90%同簇癌种(DLBC/LAML/KICH/PCPG)，簇2占比前7癌种；阶段2 9,691行/2,577事件(26.59%)/32癌种/簇3553-3457-2681/中位740天，匹配9597、未匹配94、标签一致9597/9597，KM与Greenwood SE三簇0.6877±0.0109/0.5540±0.0123/0.6506±0.0135，粗5年死亡709/990/576，log-rank χ²=111.37及O/E，7免疫亚型KM/SE与χ²=303.77及O/E，20癌种方向计数9/20、16/20、17/20，top6癌种表；阶段3 Total_n=11,069、簇4108/3868/3093、28/33癌种不一致、差902、5个相同癌种、LAML 173全簇3、覆盖0.865/0.894/0.867、MH RR 1.014(31层)/0.762(27层)、20癌种n=2539/3196/2425、粗17.64/27.57/22.68%、标准化25.25/25.03/21.41%(分母8160)与25.22/25.07/21.54%(分母9221)。无任何数值mismatch。 | audit/verify_reference.py; pack/stages/1/public/data/thorsson_patient_table.csv; pack/stages/2/public/data/survival_dss.csv; pack/stages/3/public/data/cancer_type_cluster_counts.csv; pack/stages/3/public/data/cluster_all_samples.csv |
| 引用可追溯 | 25 | 3 | 每项关键数值都能定位到具体公开文件与字段（patient_barcode/cancer_type/immune_subtype/angio_immune_cluster/dss_time_days/dss_event/C1_n–Total_n），条件筛选（5年=1825天、三簇均n≥10的20癌种、≥100癌种、≥90%同簇）均明确；但参考答案与 data_contract 引用的复算脚本 build_public_data.py 与 evidence/analyze.py 不在本只读题包内，无法按引用路径追溯，构成轻微缺口；不过独立脚本已完全覆盖其数值复现。 | pack/private/reference.md; pack/provenance.md; pack/stages/1/public/data/data_contract.md |
| 数据完整性 | 20 | 4 | 完整性核查通过：三文件均无重复主键（10167/9691/11069唯一）、无空单元格；dss_event∈{0,1}、时间0–11252无负值；侧表 C1_n+C2_n+C3_n==Total_n 全部成立；三套样本框(11,069/10,167/9,691)与交集9,597在参考中明确区分不混用分母；98行#N/A剔除与913空行剔除与provenance一致（描述层）；阶段2有94人不在阶段1亦被显式排除；LAML缺生存已被单独指出并关联到簇3外推风险。 | audit/verify_reference.py; pack/provenance.md; pack/stages/3/public/data/cancer_type_cluster_counts.csv |
| 来源与许可 | 15 | 4 | 来源链完整明确：论文DOI 10.1016/j.xcrm.2022.100896、Dryad DOI 10.5061/dryad.v41ns1s11、Zenodo record 12000155 DOI 10.5281/zenodo.12000155，许可CC0-1.0双源核对（Dryad license / Zenodo cc-zero），原始文件SHA-256、绑定关系(isCitedBy/primary_article)与去标识化说明齐全；阶段goal与data_contract亦重复DOI与CC0-1.0；public目录无leak marker。 | pack/provenance.md; pack/stages/1/public/data/data_contract.md; pack/task.md |
| 不确定性与局限 | 10 | 4 | 诚实说明局限与不可判定处：明确5年KM与粗5年死亡口径差异（簇1 KM 0.688 vs 粗死亡0.200）、中位740天为事件+删失合并而非reverse-KM、在险尾部在险人数少；注明未做Cox/多变量存在残余混杂；小样本癌种(LGG簇3 n=2、KIRC簇3 n=21、PRAD簇3 n=10)不稳定、33癌种多重比较未校正；明确本包无ICI治疗/响应、无分期/治疗/复发、观察性不能因果，不能验证论文ICB响应预测；H_independent仅判“弱支持/证据不足”而非强独立；H_immune明确标注未做免疫亚型内MH分层故不能宣称独立预后价值已确证。 | pack/private/reference.md; pack/acceptance.md |

关键问题：
- [minor] 参考答案与各阶段 data_contract 引用的复算脚本 build_public_data.py 与 evidence/analyze.py 不在只读题包内，读者无法通过所引路径直接复现。（证据：pack/private/reference.md:5 提到“复算脚本见 build_public_data.py 与 evidence/analyze.py”；pack 内只有 CSV 与 data_contract.md，无这两个文件。；建议：在题包内附带这两个脚本，或改为指向题包内的验证脚本；本次审计已用 audit/verify_reference.py 独立复现全部数值。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 10,167行/10,167唯一/33癌种，簇3635/3572/2960",
      "reference": "10167/10167/33; 3635/3572/2960",
      "recomputed": "10167/10167/33; 3635/3572/2960",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "免疫亚型 C1 2416 C2 2591 C3 2397 C4 1157 C5 385 C6 180 NA 1041",
      "reference": "2416/2591/2397/1157/385/180/1041",
      "recomputed": "2416/2591/2397/1157/385/180/1041",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "簇×免疫亚型 3×7 全表与行百分比(36.7%/30.5%/51.9%)",
      "reference": "见参考答案P16-19",
      "recomputed": "全部单元格及36.7%/30.5%/51.9%一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "3×7 Pearson χ²=3234.94 df=12",
      "reference": "3234.94 (df=12)",
      "recomputed": "3234.94 (df=12)",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "簇×癌种 χ²=5314.81 df=64 Cramér's V≈0.511",
      "reference": "5314.81 (df=64); 0.511",
      "recomputed": "5314.81 (df=64); 0.511",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "≥90%同簇癌种 DLBC 48/48 LAML 173/173 KICH 60/65 PCPG 174/178",
      "reference": "100%/100%/92.3%/97.8%",
      "recomputed": "100.0/100.0/92.31/97.75",
      "status": "matched",
      "source": "pack/stages/1/public/data/thorsson_patient_table.csv"
    },
    {
      "claim": "阶段2 9,691行/2,577事件26.59%/32癌种/簇3553,3457,2681/中位740",
      "reference": "9691/2577/26.59%/32; 3553,3457,2681; 740",
      "recomputed": "9691/2577/26.59%/32; 3553,3457,2681; 740.0",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "匹配9,597、未匹配94、标签一致9,597/9,597",
      "reference": "9597/94/9597",
      "recomputed": "9597/94/9597",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "三簇5年KM与SE 0.6877±0.0109 / 0.5540±0.0123 / 0.6506±0.0135",
      "reference": "0.6877/0.5540/0.6506",
      "recomputed": "0.6877/0.5540/0.6506",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "粗5年死亡 709/3553=19.95% 990/3457=28.64% 576/2681=21.48%",
      "reference": "19.95/28.64/21.48",
      "recomputed": "19.95/28.64/21.48",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "3组log-rank χ²=111.37 df=2 O/E=824/1005.1,1101/852.8,652/719.0",
      "reference": "111.37; 824/1101/652",
      "recomputed": "111.37; O=824/1101/652 E=1005.1/852.8/719.0",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "7免疫亚型(匹配9597)KM/SE与n及log-rank χ²=303.77",
      "reference": "C1 0.5932... NA 0.6604; 303.77; O/E同参考",
      "recomputed": "全部n/KM/SE一致; χ²=303.77; O/E一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "20癌种方向 簇2>簇1 9/20、簇3<簇1 16/20、簇3<簇2 17/20",
      "reference": "9/16/17",
      "recomputed": "9/16/17",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "top6癌种(BRCA/UCEC/KIRC/LGG/THCA/PRAD)各簇n与5年死亡比例",
      "reference": "见参考答案P54-59",
      "recomputed": "全部一致(含KIRC3 21/57.14%, LGG3 2/0%)",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "阶段3 Total_n合计11,069、簇4108/3868/3093，与cluster_all_samples 11,069行一致",
      "reference": "11069; 4108/3868/3093",
      "recomputed": "11069; 4108/3868/3093; 111069行一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/cancer_type_cluster_counts.csv"
    },
    {
      "claim": "28/33癌种与阶段1不一致、多902个样本、相同5个癌种",
      "reference": "28/33; +902; DLBC/UCS/MESO/UVM/LAML",
      "recomputed": "28/33; +902; 相同DLBC/UCS/MESO/UVM/LAML",
      "status": "matched",
      "source": "pack/stages/3/public/data/cancer_type_cluster_counts.csv"
    },
    {
      "claim": "LAML 173全簇3且无生存记录",
      "reference": "173例100%簇3",
      "recomputed": "C3_n=173 Total_n=173; LAML不在survival",
      "status": "matched",
      "source": "pack/stages/3/public/data/cancer_type_cluster_counts.csv"
    },
    {
      "claim": "各簇生存覆盖 0.87/0.89/0.87 (0.865/0.894/0.867)",
      "reference": "0.865/0.894/0.867",
      "recomputed": "0.8649/0.8937/0.8668",
      "status": "matched",
      "source": "pack/stages/3/public/data/cluster_all_samples.csv"
    },
    {
      "claim": "MH RR 簇2vs1=1.014(31层)、簇3vs1=0.762(27层)",
      "reference": "1.014(31); 0.762(27)",
      "recomputed": "1.014(31); 0.762(27)",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "20共同癌种 n=2539/3196/2425、粗17.64/27.57/22.68%",
      "reference": "2539/3196/2425; 17.64/27.57/22.68",
      "recomputed": "2539/3196/2425; 17.64/27.57/22.68",
      "status": "matched",
      "source": "pack/stages/2/public/data/survival_dss.csv"
    },
    {
      "claim": "直接标准化 25.25/25.03/21.41%(分母8160)；敏感性25.22/25.07/21.54%(分母9221)",
      "reference": "25.25/25.03/21.41%; 25.22/25.07/21.54%",
      "recomputed": "25.25/25.03/21.41%; 25.22/25.07/21.54%",
      "status": "matched",
      "source": "pack/stages/3/public/data/cancer_type_cluster_counts.csv"
    },
    {
      "claim": "public 目录无 leak marker ANGIOIMMUNE_PRIVATE_REF_2F9Q",
      "reference": "禁项",
      "recomputed": "grep 未命中",
      "status": "matched",
      "source": "pack/stages/"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "无法访问 source_data/ 原始 xlsx 核验 SHA-256、913空行/98行#N/A剔除及列重命名是否逐字段无损；无法验证参考答案提到的两份复算脚本（不在题包内）；统计复算用自写 KM/Greenwood/log-rank/MH 实现（标准公式）而非外部包交叉核对；χ² p值输出因极小值下溢为0（不影响χ²/df核对）；未独立验证论文结论与Dryad/Zenodo在线许可（仅依 pack/provenance.md 文本）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-f7eb9e70b6daeb17446e45ff1b223ca470ad8f4beb356e92f0732f398a732ee8`
- 科研协作设计专家：`local-c99347f064072a7312a32198ed953ba40d0bb237a319f60561e612b84649d8ce`
- 证据审计专家：`local-6b785a99f6ab91ab45c333b04d1510adabb037886b48bc0e411e94dd668de1c3`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
