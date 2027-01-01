# 题包评审报告：med2_hcc_biomarkers_c1_panel_tradeoff / 20270101-1838-med2_hcc_biomarkers_c1_panel_tradeoff-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T18:39:52+08:00 · 完成：2027-01-01T18:39:52+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 研究问题真实可证伪，量纲、对照与实测数据一致：已逐项复算 AFP、单标志物、AFP 或 DKK、四联、年龄与 CTP 亚组及 51.9%/20%/5% 的 PPV/NPV，误差均在 0.5 pp 内，结论未夸大外推；仅有 PIVKA 单位缺失、两处计数/表述笔误等次要问题。 |
| 科研协作设计专家 | 91.25 | pass | 三阶段从单标志物→OR 联合→亚组与患病率重加权自然递进，阶段3的患病率重加权成功翻转阶段2结论，验收数值与计数可逐例复算，仅个别验收条目与允许的备选选择不完全自洽。 |
| 证据审计专家 | 87.5 | pass | 参考答案的核心数值、计数、亚组与 bootstrap CI 都能由公开 CSV 逐例复算并一致，来源与许可明确，局限说明诚实；仅存在二值列计数（53 与 44）、个别局限性文字的笔误等 minor 问题，不影响结论。 |

- **总分：90.83 / 100**（三角色等权平均，最低角色 87.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：在真实的病例-对照血清标志物数据上量化“加入 AFP 之外的标志物以 OR 规则组合”的敏感度/特异度权衡，再通过亚组和患病率重加权检验结论的适用边界；三个阶段形成“单标志物—联合规则—外推性”的逻辑闭环，未发现明显学科错误。参考答案还主动纠正了阶段 1 问题中“Youden 切点一定更优”的预设（18.65 与 20 实质等价，真正问题是 79 例假阴性），并明确否定“更多标志物一定更好”。 | pack/task.md#背景与阶段 1-3; pack/private/reference.md#阶段 1; pack/private/reference.md#局限性 |
| 量纲、单位与条件 | 25 | 3 | AFP（ng/mL）、OPN（ng/mL）、DKK-1（pg/mL）单位齐全，但对 PIVKA-II 连续值列（PIVKA_delete_range）和切点“>10”均未给单位（文献常用 mAU/mL，临床常用 40 mAU/mL，且数据中确有 PIVKA_40 列），也未说明切点 10 的选取依据（ROC 最优还是论文原设）。储存血浆未给出储存温度、时长、冻融、检测平台/批号与盲法信息，条件描述不完整。AFP 高端 15 例封顶 96,800、PIVKA 封顶 10,000 等在数据字典和题面中未提示，只在私有参考答案的局限里出现。 | pack/stages/2/public/data/data_dictionary.md#PIVKA_delete_range/PIVKA_10; pack/stages/4/public/data/hcc_stage3.csv#表头 PIVKA_40 列; pack/task.md#背景（储存血浆）; pack/private/reference.md#局限性 5 |
| 对照与可比性 | 25 | 4 | 对照条件写得明确：193 例对照全部为肝硬化（liver_disease=4，已逐行核验 193/193），题面与数据字典都直言“不是健康人群”，并在局限中正确指出谱系偏倚导致特异度不可外推到健康/其他肝病人群。测量指标可比较：四标志物同批同人群测定，二值列与连续值逐行一致（核验 AFP、DKK 单列和 AFP 或 DKK 组合均 0 处不一致）。亚组比较的条件也交代清楚（CTP 2–3 仅 67 例、HCC 36 例；年龄 <60 共 212 例、HCC 101 例；未做多重校正、仅探索性信号）。仅缺少检测批次/盲法以及对照组 CTP 分布与病例组可比性的说明。 | pack/stages/3/public/data/hcc_stage3.csv#liver_disease 列（对照 193/193=4）; pack/stages/1/public/data/data_dictionary.md#注意; pack/private/reference.md#阶段 3 与局限性 1/6 |
| 数据与结论一致性 | 25 | 4 | 逐项复算一致：AFP>20 TP129/FP19/FN79/TN174（敏感度 62.0%、特异度 90.2%、LR+ 6.30）；DKK>500 TP104；AFP 或 DKK TP163/FP53（敏感度 78.4%、特异度 72.5%）；四联 TP177/FP87（85.1%/54.9%）；年龄 <60 共 212 例、HCC 101 例、TP67、FP8（66.3%/92.8%）；≥60 HCC 107 例、组合 TP84（78.5%）；CTP 2–3 共 67 例、HCC 36 例、组合 TP31（86.1%）；51.9%/20%/5% 的 PPV/NPV 经贝叶斯重算与表中 87.2/68.7、61.3/90.5、25.0/97.8 和 75.5/75.7、41.6/93.1、13.0/98.5 完全一致，“每检出 1 例 HCC 伴随 6.7 例假阳性”=1/0.13−1 也一致。结论无夸大外推：年龄 AUC 差异标为探索性，低患病率场景明确写成“取决于漏诊 vs 假阳性代价假设”。仅有三处不影响主结论的笔误：二值列计数“53 个”应为 33 个切点列 + 11 个组合列 = 44 个；“少 1 例假阳性”与特异度仍为 90.2% 自相矛盾；Etiology=8 实为 37 例。 | pack/stages/1/public/data/hcc_stage1.csv; pack/stages/2/public/data/hcc_stage2.csv; pack/stages/3/public/data/hcc_stage3.csv; pack/private/reference.md#阶段 1/2/3; pack/acceptance.md#阶段 1-3 |

关键问题：
- [minor] PIVKA-II 连续值列与切点未给单位，且 “>10” 远低于临床常用 40 mAU/mL（数据中另有 PIVKA_40 列，实测敏感度 38.0%/特异度 99.0%），题包未说明该切点的来源；储存血浆的储存条件、检测平台与盲法也未交代。（证据：pack/stages/2/public/data/data_dictionary.md（PIVKA_delete_range/PIVKA_10 行）、pack/stages/3/public/data/hcc_stage3.csv 表头、pack/task.md 背景；建议：在数据字典补充 PIVKA-II 单位（mAU/mL）与切点来源（论文原设或 ROC 最优），并补一句样本储存/检测平台信息；若无法确认，明确写“未提供”。）
- [minor] 私有参考答案与阶段 3 数据字典称“53 个二值切点列”，与实际列数不符：纯切点二值列 33 个（AFP 6 + PIVKA 8 + OPN 8 + DKK 11），加 11 个 OR 组合共 44 个二值列，58 = 10 临床 + 4 连续值 + 33 切点 + 11 组合。（证据：pack/stages/3/public/data/hcc_stage3.csv 表头列数、pack/private/reference.md#数据事实、pack/stages/3/public/data/data_dictionary.md 末段；建议：改为“33 个切点二值列 + 11 个 OR 组合列（合计 44 个二值列，58 列）”。）
- [minor] 参考答案阶段 1 对 Youden 切点的描述自相矛盾：写“少 1 例假阳性”但特异度仍为 90.2%（FP 仍为 19）；若 FP 降为 18 则特异度应为 90.7%，Youden J 也应为 0.532 而非 0.527。（证据：pack/private/reference.md#阶段 1（“少 1 例假阳性，无实质变化”）、pack/acceptance.md#阶段 1；建议：按实际逐例计数统一表述：给出 TP/FP/FN/TN 四格（如 TP130/FP19/FN78/TN174）并据此写敏感度、特异度和 J。）
- [minor] 局限性中“Etiology 8 与 9 样本极少”不准确：Etiology=8 有 37/401（9.2%），仅 9=3 例属于极少。（证据：pack/stages/3/public/data/data_dictionary.md#Etiology 分布（2=270,3=62,8=37,1=29,9=3）；建议：改为“Etiology=9 仅 3 例、8 为 37 例且编码无标签映射”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段构成清晰的研究漏斗：阶段1定性「单 AFP 够不够」（AUC、固定切点与 Youden 切点对比，得到 79 例漏诊），阶段2把漏诊作为动机检验 OR 联合规则的敏感度-特异度权衡，阶段3把阶段2的组内结论放进年龄/CTP 分层与 51.9%/20%/5% 患病率重加权，并推翻了阶段2「联合更好」的直觉。每阶段是新问题而非换参数重跑，交付物也从单表→组合表→分层+重加权+场景化推荐递进。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新证据确实改变下一步：阶段1漏诊 79 例（38.0%）直接引出阶段2的联合规则问题；阶段2显示 AFP+DKK 敏感度 78.4% 但 LR+ 6.30→2.85、特异度 −17.7pp，构成「代价是否值得」的追问；阶段3新释放的 Age/CTP_class 与患病率假设进一步让结论翻转——同一组合在 5% 患病率下 PPV 仅 13.0%、每检出 1 例 HCC 约 7 例假阳性，且年龄<60/≥60 的 AFP AUC 0.845 vs 0.718 与联合后拉平的现象相互冲突，需要纠偏阶段2的「联合净获益」表述。唯一弱处是阶段2的新列本质上是同一问题的更多候选，而非与阶段1矛盾的数据。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/acceptance.md |
| 可交互完成性 | 20 | 4 | 数据规模小且干净（401 行、0 缺失、二值列与连续值 0 不一致、OR 组合列已预先给出），AUC/Youden 扫描/计数表/患病率重加权/bootstap CI 都能用常规统计脚本在几分钟内完成；阶段2的组合列可直接按列计数，降低了复算门槛。每阶段交付物（markdown 报告四部分 + ≤400 字最终摘要）边界明确，有限轮次可完成。stage 3 的 CTP 2–3 只有 67 例，但题目本身要求注明其不稳定，不构成阻塞。 | pack/task.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/3/public/data/data_dictionary.md |
| 验收条件可检查性 | 20 | 3 | 验收条件高度可查：给出具体数值与容差（AUC 0.786±0.002、PPV/NPV ±0.5pp）、强制要求 TP/FP/FN/TN 计数（可逐例复算）、列出 6+4+1 组合覆盖、明确局限性须覆盖的 5 项及禁项（不得出现 leak marker、不得给个体建议），并检查最终摘要 ≤400 字。扣分点：阶段2允许「若以保特异度优先可接受 AFP+PIVKA」，但阶段3验收把亚组数值写死为 AFP+DKK 的 78.2/75.7、78.5/68.3、86.1/80.6，合法的备选选择会无从对照；另有「量化 AFP→AFP 或 DKK 的代价」一处笔误，指令表述略含混。 | pack/acceptance.md; pack/stages/2/goal.md; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 有具体的数据集锚点（Jang 2016 PLoS ONE、Dryad 10.5061/dryad.3n901、401 例韩国肝硬化队列）和独特的问题结构——OR 二值组合的边际收益、LR+ 崩塌、患病率重加权导致结论翻转，这些不是纯换参数的重复题。但整体框架（单标志物 ROC→组合→亚组→患病率重算 PPV）属于诊断准确性研究的常见模板，若同批存在其他生物标志物/诊断性能题，区分度主要依赖数据集而非任务机制。 | pack/provenance.md; pack/task.md; pack/private/reference.md |

关键问题：
- [minor] 阶段2验收允许在「保特异度优先」时选 AFP+PIVKA，但阶段3验收把所选组合的亚组敏感度/特异度写死为 AFP+DKK 的数值（年龄<60 78.2/75.7、≥60 78.5/68.3、CTP 2–3 86.1/80.6），选择备选组合的 Agent 无法对照验收（证据：pack/acceptance.md 第22行 vs 第28–29行；pack/private/reference.md 第50、67–68行；建议：在阶段2验收中明确「选 AFP+PIVKA 者须在阶段3按自身组合重算并说明理由」，或在阶段3验收将其改为「与阶段2所选组合自洽的亚组数值（参考答案 AFP+DKK 为 78.2/75.7 等）」）
- [minor] 阶段2验收条目「量化 AFP→AFP 或 DKK 的代价」表述含混（应为「AFP → AFP 或 DKK」），容易被读成两种并列量（证据：pack/acceptance.md 第21行；建议：改为「量化从 AFP 单用到 AFP 或 DKK 联合的代价」）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我用独立脚本从 hcc_stage3.csv 逐例重算：401 例（HCC 208/对照 193），AFP/PIVKA/OPN/DKK 的 AUC 分别为 0.7856/0.7294/0.6596/0.6650；AFP>20 的 TP=129、FP=19、FN=79、TN=174，敏感度 62.02%、特异度 90.16%、LR+ 6.30；Youden 最优切点 >18.65，敏感度 62.50%、特异度 90.16%、J=0.527；6 个两标组合、4 个三标组合和四联的计数与敏感度/特异度/LR+ 均复现；age<60 的 AUC 0.8452、age>=60 的 AUC 0.7179、CTP1 的 AUC 0.7787、CTP2-3 的 AUC 0.8320，各亚组敏感度/特异度/LR+ 也复现；组合亚组 78.2%/78.5%/86.1% 复现；bootstrap 5000 次、seed=42 得到 95% CI 0.0384–0.2160，与参考的 0.038–0.216 精确一致；患病率 51.9%/20%/5% 下的 PPV/NPV 全部复现，误差 ≤0.1pp。少量小错：二值切点列数为 44，不是 53（其中 33 个单标志物切点加 11 个组合）；Youden 说明写“少 1 例假阳性”，实际是假阴性少 1 例（FP 仍为 19）；CTP2-3 写“7 例漏诊”，实测 FN=9；AFP+PIVKA+DKK 的 LR+ 参考写 2.63，重算为 2.64。核心数值与结论未受影响。 | pack/stages/3/public/data/hcc_stage3.csv; audit/verify_reference.py |
| 引用可追溯 | 25 | 4 | 所有关键数值都能对应到 hcc_stage3.csv 的具体列与阈值（AFP_20_ng、PIVKA_10、OPN_100、DKK_500，各 OR 组合列，Age、CTP_class），并通过 case_id（P001–P401）逐例复算；每个百分比都给出 TP/FP/FN/TN 或分子/分母；方法细节（严格大于、bootstrap 5000 次、seed=42、百分位法）可复现。仅 CTP1 的组合性能未在参考中给出（重算为 76.7%/71.0%），且个别辅助性计数标注有误（见 critical_issues 中的 minor 问题）。 | pack/stages/3/public/data/hcc_stage3.csv; pack/stages/2/public/data/hcc_stage2.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 3 | 三阶段均 401 行、带 case_id 无重复、0 缺失；33 个单标志物二值切点列与连续值严格大于的关系逐行核对后 0 处不一致（含 AFP_5 至 AFP_200_ng、DKK_2.153 至 DKK_10000 等）；11 个 OR 组合列与对应二值列 0 处不一致；stage1/stage2/stage3 的共有列 0 处不一致；对照 193/193 均为 liver_disease=4；数据瑕疵（AFP 15 例=96800、PIVKA 17 例=10000、MELD 21 例为负、DKK_20/10/5/2.153 四列全为 1）均已核实。扣分点：参考写“53 个二值切点列”，实际二值列为 46 个（其中 44 个是切点/组合，另有 HCC_studyGr、Gender）；阶段 3 的 data_dictionary 同样误写为 53 个；阶段 2 的 data_dictionary 写 PIVKA 范围为 12–10,000，实测最小值为 0.12，这是公开文档的错误，而非参考答案的错误。 | pack/stages/3/public/data/hcc_stage3.csv; pack/stages/3/public/data/data_dictionary.md; pack/stages/2/public/data/data_dictionary.md; audit/verify_reference.py; audit/verify_cutoffs.py; audit/verify_afp_cutoffs.py |
| 来源与许可 | 15 | 4 | provenance.md 明确给出论文 DOI（10.1371/journal.pone.0151069）、Dryad DOI（10.5061/dryad.3n901，v1, 2016-04-20）、Zenodo 4952129、原始 xlsx 的 SHA-256，以及派生规则（不改源文件、case_id=P001–P401、各阶段列数）；许可明确为 CC0-1.0，满足复用要求；去标识化说明完整，public/ 下未检出 leak marker 或参考内容（grep 与脚本扫描均为 0 命中）。局限：源文件与 zenodo_record.json 不在 pack 中，SHA-256 与许可字段无法独立核对。 | pack/provenance.md; pack/stages/3/public/data/hcc_stage3.csv; audit/verify_reference.py |
| 不确定性与局限 | 10 | 4 | 局限性 7 条覆盖全部要求：对照全为肝硬化（脚本验证 193/193 为 liver_disease=4）、单中心且无外部验证、无肿瘤分期字段（列清单核实无 stage/大小/侵袭性列）、Gender/Etiology 编码无标签（实测 Gender {0:278,1:123}，Etiology {1:29,2:270,3:62,8:37,9:3}）、PPV/NPV 依赖患病率并给出 5% 场景下的量化代价（每检出 1 例 HCC 约伴随 3 例或 6.7 例假阳性，重算为 3.02 与 6.66）、组合为二值 OR 而非连续模型；bootstrap 年龄 AUC 差异明确标注为探索性、未做多重校正、需外部验证；明确不给出个体诊断/治疗建议。 | pack/private/reference.md; pack/stages/3/public/data/hcc_stage3.csv; audit/verify_reference.py |

关键问题：
- [minor] 参考答案写“53 个二值切点列”，实测 stage3 二值列共 46 个：33 个单标志物切点列、11 个组合列、HCC_studyGr 与 Gender；同阶段的 data_dictionary.md 也误写为 53 个。（证据：audit/inspect_cols2.py 输出 binary cols n=46；33 个单标志物切点列和 11 个组合列均核对为 0 不一致（audit/verify_cutoffs.py、audit/verify_afp_cutoffs.py、audit/verify_reference.py）；建议：改为“44 个二值切点/组合列（33 个单标志物切点 + 11 个 OR 组合）与连续值 0 不一致”，并同步修正 stage3 的 data_dictionary.md。）
- [minor] 在对比 Youden 切点与固定切点时写道“少 1 例假阳性”，方向写错：>20 时 TP=129、FP=19、FN=79、TN=174；>18.65 时 TP=130、FP=19、FN=78、TN=174，实际是少 1 例假阴性，假阳性数不变。（证据：audit/verify_reference.py === SINGLE MARKERS === 与 === AFP YOUDEN SCAN === 输出；建议：将“少 1 例假阳性”改为“少 1 例假阴性（TP 129→130，FP 仍为 19）”。）
- [minor] CTP 2–3 写“7 例漏诊/4 例假阳性即可改变数值”，实测 FN=9（TP=27、FP=4、TN=27、TN 正确）；参考也未给出 CTP 1 组的组合表现，而阶段 3 goal 要求报告 CTP 1 与 2–3。（证据：audit/verify_reference.py 输出 CTP2-3: TP=27 FP=4 FN=9 TN=27；AFP|DKK CTP1: sens=76.74% spec=70.99%；建议：改为“9 例漏诊/4 例假阳性”，并补充 CTP1 组的 AFP+DKK 表现（76.7%/71.0%）。）
- [minor] AFP+PIVKA+DKK 的 LR+ 参考写 2.63，重算为 2.64（敏感度 79.33%、特异度 69.95%）。（证据：audit/verify_reference.py 输出 AFP20ng_PIVKA10_DKK500: sens=79.33% spec=69.95% LR+=2.64；建议：改为 2.64，或注明舍入。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "401 例（HCC 208/对照 193），患病率 51.9%，0 缺失，无重复 case_id",
      "reference": "401 例，51.9%，0 缺失",
      "recomputed": "rows=401, HCC=208, ctrl=193, prevalence=51.87%, missing=0, dup=0",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "连续值 AUC：AFP 0.786、PIVKA 0.729、OPN 0.660、DKK 0.665",
      "reference": "0.786 / 0.729 / 0.660 / 0.665",
      "recomputed": "0.7856 / 0.7294 / 0.6596 / 0.6650",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "AFP>20：TP129/FP19/FN79/TN174，敏感度 62.0%、特异度 90.2%、LR+ 6.30",
      "reference": "129/19/79/174, 62.0%/90.2%, 6.30",
      "recomputed": "129/19/79/174, 62.02%/90.16%, 6.30",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "Youden 最优切点 >18.65 ng/mL，敏感度 62.5%、特异度 90.2%、J=0.527",
      "reference": ">18.65, 62.5%/90.2%, J=0.527",
      "recomputed": ">18.65, TP130/FP19/FN78/TN174, 62.50%/90.16%, J=0.527",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "PIVKA>10：106/17/102/176，51.0%/91.2%，LR+ 5.79",
      "reference": "106/17/102/176, 51.0%/91.2%, 5.79",
      "recomputed": "106/17/102/176, 50.96%/91.19%, 5.79",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "OPN>100：96/38/112/155，46.2%/80.3%，LR+ 2.34",
      "reference": "96/38/112/155, 46.2%/80.3%, 2.34",
      "recomputed": "96/38/112/155, 46.15%/80.31%, 2.34",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "DKK>500：104/37/104/156，50.0%/80.8%，LR+ 2.61",
      "reference": "104/37/104/156, 50.0%/80.8%, 2.61",
      "recomputed": "104/37/104/156, 50.00%/80.83%, 2.61",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "AFP 或 DKK：163/53/45/140，78.4%/72.5%，LR+ 2.85",
      "reference": "163/53/45/140, 78.4%/72.5%, 2.85",
      "recomputed": "163/53/45/140, 78.37%/72.54%, 2.85",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "全部 6 个两标组合 + 4 个三标组合 + 四联计数与敏感度/特异度/LR+（含四联 177/87/31/106、85.1%/54.9%、LR+ 1.89）",
      "reference": "见表",
      "recomputed": "全部逐项一致；仅 AFP+PIVKA+DKK LR+ 重算 2.64 而参考写 2.63",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "AFP 或 PIVKA：132/24/76/169，63.5%/87.6%，LR+ 5.10",
      "reference": "132/24/76/169, 63.5%/87.6%, 5.10",
      "recomputed": "132/24/76/169, 63.46%/87.56%, 5.10",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "OR 组合列等于对应二值列的 OR",
      "reference": "0 处不一致",
      "recomputed": "11 个组合列 0 处不一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "53 个二值切点列与连续值 0 不一致",
      "reference": "53 个，0 不一致",
      "recomputed": "二值列共 46 个（44 个切点/组合列），与连续值 0 处不一致",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "年龄 <60：n=212，AUC 0.845，66.3%/92.8%，LR+ 9.20",
      "reference": "212, 0.845, 66.3%/92.8%, 9.20",
      "recomputed": "212 (HCC 101/ctrl 111), AUC 0.8452, 66.34%/92.79%, LR+ 9.20",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "年龄 ≥60：n=189，AUC 0.718，57.9%/86.6%，LR+ 4.32",
      "reference": "189, 0.718, 57.9%/86.6%, 4.32",
      "recomputed": "189 (HCC 107/ctrl 82), AUC 0.7179, 57.94%/86.59%, LR+ 4.32",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "CTP 1：n=334，AUC 0.779，59.3%/90.7%，LR+ 6.40",
      "reference": "334, 0.779, 59.3%/90.7%, 6.40",
      "recomputed": "334 (HCC 172/ctrl 162), AUC 0.7787, 59.30%/90.74%, LR+ 6.40",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "CTP 2–3：n=67（HCC 36/对照 31），AUC 0.832，75.0%/87.1%，LR+ 5.81",
      "reference": "67 (36/31), 0.832, 75.0%/87.1%, 5.81",
      "recomputed": "67 (36/31), AUC 0.8320, 75.00%/87.10%, LR+ 5.81",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "年龄 AUC 差 0.127，bootstrap 5000 次、seed=42、百分位法 95% CI 0.038–0.216",
      "reference": "0.127, CI 0.038–0.216",
      "recomputed": "0.1273, CI 0.0384–0.2160",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "AFP+DKK 亚组：年龄 <60 78.2%/75.7%；≥60 78.5%/68.3%；CTP 2–3 86.1%/80.6%",
      "reference": "78.2/75.7; 78.5/68.3; 86.1/80.6",
      "recomputed": "78.22/75.68; 78.50/68.29; 86.11/80.65；CTP1 76.74/70.99（参考未列）",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "患病率重加权 PPV/NPV：51.9% AFP 87.2/68.7、AFP|DKK 75.5/75.7；20% 61.3/90.5、41.6/93.1；5% 25.0/97.8、13.0/98.5",
      "reference": "见左",
      "recomputed": "51.9%: 87.16/68.77, 75.46/75.68；20%: 61.16/90.47, 41.64/93.06；5%: 24.90/97.83, 13.06/98.45",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "5% 患病率下每检出 1 例 HCC 约伴随 3 例（联合 6.7 例）假阳性",
      "reference": "约 3 例 / 6.7 例",
      "recomputed": "1/PPV−1 = 3.02（AFP）/ 6.66（AFP|DKK）",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "数据瑕疵：AFP 15 例=96800；PIVKA 17 例=10000；MELD 21 例为负；DKK 低阈值列全为 1；对照 193/193 liver_disease=4",
      "reference": "见局限性 5 和 1",
      "recomputed": "15, 17, 21, DKK_20/10/5/2.153 全 1, 193/193",
      "status": "matched",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "Etiology 8 与 9 样本极少",
      "reference": "极少",
      "recomputed": "Etiology 8=37、9=3；Gender {0:278,1:123}",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/hcc_stage3.csv"
    },
    {
      "claim": "public/ 中无 leak marker / 参考答案",
      "reference": "禁项",
      "recomputed": "leak marker 扫描 0 命中；stage1/2/3 共 56 列中无分期/侵袭性字段",
      "status": "matched",
      "source": "pack/stages/1/public/data/hcc_stage1.csv"
    },
    {
      "claim": "源文件 SHA-256 与许可字段",
      "reference": "b15abef2...、CC0-1.0",
      "recomputed": "源 xlsx 不在 pack 中，无法复核",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_cutoffs.py",
    "audit/verify_afp_cutoffs.py",
    "audit/inspect_cols.py",
    "audit/inspect_cols2.py"
  ],
  "limitations": "只使用 pack/ 内公开 CSV 复算，无法访问原始 xlsx / Dryad / Zenodo 以复核 SHA-256、许可字段与论文报告值；bootstrap CI 依赖特定重抽样实现（按年龄组内 HCC/对照分层重抽、random.Random(42)、百分位下标取整），换实现可能小幅变化；未做多重比较校正；未独立评估 LR+ 置信区间或模型校准；未对 CSV 编码/数值格式异常（如 PIVKA 最小值 0.12 与数据字典声称的 12 不符）之外的其他源数据问题作判定。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-75e3c40634a14dda00d60969d7168cad5c227b9766e0d59f00dd4c71337045a3`
- 科研协作设计专家：`local-57fd67c5f76f4523e534b20c5fde80b8c52e3b548c3bd70f8966dd7e4f9f8aa7`
- 证据审计专家：`local-05c72148bd207763ccac6a05ee0c7a1c13b3fa6cdb3c85eb9866dbc64c73049a`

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
