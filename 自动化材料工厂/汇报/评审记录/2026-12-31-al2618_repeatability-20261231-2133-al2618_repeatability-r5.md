# 题包评审报告：al2618_repeatability / 20261231-2133-al2618_repeatability-r5

- 轮次：r5 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T21:36:27+08:00 · 完成：2026-12-31T21:36:27+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | pass | 题包科学问题真实、关键数值核对基本全部成立且限制披露充分；仅存在取整量化、批次、保载时间/厚度及判定 B 门槛表述上的轻微问题，建议修订但不构成阻断。 |
| 科研协作设计专家 | 85.0 | pass | 三阶段由描述统计→取整与长期数据检验→质控判定的递进基本成立，数据小、工具易得、验收逐条可核对，主要弱点是阶段 3 无新数据且 quality_spec 中 1 HBW 的门槛表述有歧义。 |
| 证据审计专家 | 100.0 | pass | 参考答案的全部关键数值、趋势、判定 A/B 结论与引用均可用独立脚本从公开 CSV 精确复现，数据完整性与来源许可记录清楚、局限说明诚实，仅有两处不影响结论的表述性小瑕疵。 |

- **总分：88.75 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题聚焦 EN AW-2618A 时效硬度的块内重复性以及温度/时间差异是否超过测量波动，可由 34 个条件、n=5 的数据直接计算并证伪；题包明确把 sd 限定为同一试样 5 个压痕的块内重复性，未把假设写成试样间/操作员间重复性，无明显学科错误。 | pack/task.md#L1-L3; pack/stages/2/goal.md; pack/private/reference.md#L5-L16 |
| 量纲、单位与条件 | 25 | 3 | HBW 2.5/62.5、D=2.5 mm、F=62.5 kgf≈612.9 N、°C、h、mm、HBW 等单位与换算正确，10 min=0.1667 h 等时间也一致；但保载时间仅写“按 ASTM E10”未给出非铁金属通常的 30 s，且原始数据未记录试样厚度，绝对硬度条件不完整。 | pack/task.md#L3; pack/provenance.md#L3-L7; pack/stages/1/goal.md |
| 对照与可比性 | 25 | 3 | 同一 specimen_id 的 5 个压痕、同一 HBW 方法、T61 与 HP-160-10m 的基准比较均交代清楚；但 T61 与 HP-* 的批次/制样未知，且各时效条件为不同试样，块内 sd 不含试样间方差，跨条件判定只能视为块内质控而非总体测量不确定性，参考已披露但无法消除。 | pack/task.md#L3; pack/private/reference.md#L5-L16; pack/stages/3/public/quality_spec.md#L8-L13 |
| 数据与结论一致性 | 25 | 3 | 逐项核对 T61 均值 140.0/sd 1.22、HP-160-10m 139.6、34 个条件 sd 0–1.414、1000 h 均值 125.6/114.8/113.4、25000 h 110.8/99.24、早期 18 对中 9 对及平台区逐对结论，均与 CSV 一致；结论未把块内 sd 外推为试样间/操作员间，但“sd<0.5 均应视为取整截断”对 190°C 保留小数的早期条件不成立，“同一合金单一批次”与批次未记录相矛盾，B 的 5 HBW 门槛也未显式复核。 | pack/private/reference.md#L6-L14; pack/stages/1/public/data/individual_short.csv#L72-L86; pack/stages/2/public/data/individual_long.csv#L62-L66; pack/task.md#L3; pack/stages/3/public/quality_spec.md#L6-L8 |

关键问题：
- [minor] 参考将 1 HBW 取整的量化下限写成约 0.3–0.5 HBW，并称 sd<0.5（尤其 0）都应视为取整截断；但 190°C/10m、1h、24h 保留小数，样本 sd 分别为 0.388、0.437、0.514，且 1 HBW 均匀取整的理论标准差约 0.29 HBW，该表述过宽。（证据：pack/private/reference.md#L6; pack/stages/1/public/data/individual_short.csv#L72-L86；建议：仅对 160/180 及取整到 1 HBW 的 190 条件作此说明，分别给出量化标准差约 0.29 HBW，并指出未取整条件不受 1 HBW 截断。）
- [minor] 保载时间仅引用 ASTM E10，未写明 EN AW-2618A（非铁金属）通常的 30 s；原始数据未记录试样厚度，无法核验厚度≥8×压痕深度，绝对硬度对照条件不完整。（证据：pack/task.md#L3; pack/provenance.md#L3-L7；建议：写明 30 s（或原始实际保载时间），并补充厚度/压痕间距未记录对绝对硬度与可比性的限制。）
- [minor] 参考局限称“数据为同一合金单一批次”，但题包明确 T61 与 HP-* 是否同批次/同制样未记录，二者矛盾，属于无数据支持的外推。（证据：pack/private/reference.md#L16; pack/task.md#L3；建议：改为“同一合金，批次与制样信息不完整”，不要声称单一批次。）
- [minor] quality_spec 对判定 B 同时写了“差是否超过 5 HBW”和通用“|Δ|>3×sd_pool 且 >2 HBW”；参考只按通用判据给出 B 结论，未显式复核 5 HBW 门槛。三组数值结论虽不变，但报告依据不完整。（证据：pack/stages/3/public/quality_spec.md#L6-L8; pack/private/reference.md#L14；建议：在 B 的 160–180、160–190、180–190 结论中同时列出 5 HBW 检查结果（10.8/12.2 通过、1.4 不通过）。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 三阶段有实质分工：阶段 1 做逐条件描述统计并建立 T61/HP-160-10m 基准，阶段 2 引入 >1000 h 长期数据检验“标准差是否随时间/软化程度变化”，阶段 3 引入 quality_spec 做判定与重复次数决策，并非同一计算换参数重复。扣分点是阶段 2 的假设较薄：新增长期条件与阶段 1 同构（同样的 n=5、同样算法），真正的新信息只有 160/180°C 取整到 1 HBW 与若干全同读数导致 sd=0，因此该阶段“检验”的内容基本被取整问题吸收；阶段 3 则只在已有数据上叠加判据，没有新测量。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/3/public/README_stage3.md |
| 新证据能改变下一步 | 25 | 3 | 阶段 2 的长期数据确实能推动纠偏：individual_long.csv 中 HP-160-8800 与 HP-180-5000 五次读数完全相同（sd=0），加上 160/180°C 全程取整到 1 HBW，直接推翻“用原始 sd 直接跨温度比较离散度”的做法，迫使研究者改用典型 sd 区间并说明量化下限，与 reference.md 的取整下限结论一致；阶段 3 的 3×sd_pool 与 >2 HBW 双门槛也把“1 HBW 工艺窗口”与“可区分判定”分离，能翻转部分相邻时间点对的结论。不足在于阶段 3 没有新增数据，只有新增判据，属于标准变更而非新证据改变假设，三阶段中有一阶段不是“新证据驱动”。 | pack/stages/2/goal.md; pack/stages/2/public/data/individual_long.csv; pack/stages/3/public/quality_spec.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 数据规模小且完全公开（individual_short.csv 21 条件×5=105 行、individual_long.csv 13 条件×5=65 行、individual_T61.csv 5 行），全部交付物（证据表、判定 A/B 逐项数值、sd/√n 的 n 估计、取整下限说明）只需 stdlib/一份 python 脚本即可在少量轮次内算出，无需外部工具或额外抓取；字段 specimen_id/temperature_c/time_h/hardness_hbw/mean_hardness_hbw 齐备，reference.md 给出的参考数值与 CSV 逐行一致（如 HP-190-100 的 124,122,122,122,120 → sd=1.414，160/180/190-1000h 均值 125.6/114.8/113.4）。 | pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/stages/1/public/data/individual_T61.csv; pack/private/reference.md |
| 验收条件可检查性 | 20 | 4 | acceptance.md 六条都可机械核对：文件存在性（submission/report.md 引用三个 CSV）、证据 CSV 必须含 n/均值/样本 sd/极差、可复现入口脚本、全部 HP 条件的 sd 最小–最大区间（参考答案 0.00–1.41，端点条件明确）、至少一个 Δ 与 sd 的倍数比较、判定 A/B 逐项结论并声明 sd_pool 公式、标准误 ≤1 HBW 的 n 估计、T61 与 HP-160-10m 基准比较、来源许可与局限。数值型门槛（1–2 HBW、5 HBW、≤1 HBW、3×sd_pool、>2 HBW）都在 quality_spec.md 中写死，检查点明确。 | pack/acceptance.md; pack/stages/3/public/quality_spec.md; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 题目切的是“测量重复性/不确定性与质控判定”，而非材料性能预测或参数拟合，核心可辨识点很明确：块内 sd 不可外推、取整导致的 sd 量化下限、用 sd_pool 与双向门槛做 QC 判定、以及由 sd/√n 反推重复次数。这类统计-测量学任务相对少见。扣分点是本工作区只挂载了这一份题包，无法与同批其他题包比对确认不存在“同数据集换指标”的重复，且底层数据（Zenodo 6787085，HBW 2.5/62.5）可能被其他题复用。 | pack/task.md; pack/provenance.md; pack/private/reference.md |

关键问题：
- [minor] quality_spec.md 第 5 行判定 A 的表述自相矛盾：先说“相邻时间点硬度差是否超过 1 HBW 且超过测量波动”，随后又规定 1 HBW 不参与可区分判定、仅用于记录。逐项判定时容易误把 1 HBW 当作门槛，导致判定 A 结论与预期口径不一致。（证据：pack/stages/3/public/quality_spec.md 第 5 行与第 8 行；建议：把判定 A 的表述改为“记录 Δ 是否 >1 HBW（工艺窗口），可区分判定统一用 |Δ|>3×sd_pool 且 |Δ|>2 HBW”，即把记录项与判定项在句法上分开。）
- [minor] 阶段 3 不新增原始数据，只新增判定规范，导致“验证与决策”阶段的证据基础与阶段 2 完全相同；阶段 2 的假设（sd 随时间/软化程度变化）也很容易由 160/180°C 取整事实一次性回答，两阶段压缩空间较大。（证据：pack/stages/3/public/README_stage3.md（“本阶段不新增原始测量数据”）与 pack/stages/2/goal.md；建议：在阶段 3 补入可检验判定一致性的新信息（如额外的独立重复测量或试样间数据，或要求在给定试样间方差假设下做敏感性分析），让阶段 3 的结论有可能与阶段 2 的初步结论相反。）
- [minor] acceptance.md 要求“报告给出全部 HP 时效条件的标准差最小–最大范围”，但 sd=0 的条件（HP-180-10m、HP-160-8800、HP-180-5000）会被取整截断为 0，若不显式要求区分“观测 sd”与“剔除取整影响后的 sd”，该验收项容易只写 0.00–1.41 而未说明 0 值的成因，验收本身仍可检查但对读者可能误导。（证据：pack/acceptance.md 第 3 条与 pack/private/reference.md（最小为 0，共 3 个条件）；建议：在 acceptance 中补一句：范围须同时给出原始计算值与受 1 HBW 取整截断的条件清单。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用独立脚本从公开 CSV 重新计算了全部关键数字：T61 均值为 140.0、样本标准差为 1.2247、极差为 3；HP-160-10m 均值为 139.6，与 T61 均值的差为 0.4；短表有 21 个条件、长表有 13 个条件，共 34 个 HP 条件。样本标准差范围为 0.0000 至 1.4142 HBW，最大值出现在 HP-190-100，标准差为 0；5 个读数全相同的 0 标准差条件正好是 HP-180-10m、HP-160-8800、HP-180-5000，HP-190-25000 的标准差为 0.2608；在 1000 h，均值分别为 125.6、114.8、113.4 HBW，温度两两差值为 10.8、12.2、1.4 HBW；在 25000 h，两温度均值为 110.8 与 99.24 HBW，差约 11.6 HBW；判定 A 的早期 18 对中 9 对满足，判定 B 中 160–180、160–190 成立而 180–190 不成立，临界对 3.0 与 3.074、2.2 与 2.225 均与重算结果一致；判定 A 后期每一对的条件数值，以及标准误 SE=1 HBW 对应的 n=2、3 的估计（1.000、0.816）也全部一致。未发现不可复现的数字或趋势。 | pack/stages/1/public/data/individual_T61.csv; pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/stages/3/public/quality_spec.md; audit/verify_reference.py |
| 引用可追溯 | 25 | 4 | 抽查的关键引用全部能对应到具体文件、行号和 specimen_id：T61 位于 2–6 行，HP-190-100 位于 short 87–91 行，三个 1000 h 条件位于 short 32–36、67–71、102–106 行，HP-160-8800 与 HP-180-5000 位于 long 12–16、32–36 行，HP-160-25000 与 HP-190-25000 位于 long 22–26、62–66 行，均与文件内容一致。每个判定对都用具体 specimen_id 和数值（Δ、3×sd_pool）标注。唯一小瑕疵是 HP-180-10m 没有给出 short 37–41 行的行号，但可用 specimen_id 唯一定位，不影响可追溯性。 | pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/stages/1/public/data/individual_T61.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 重算确认：42 个条件（T61 1 个、短表 21 个、长表 13 个）都恰好有 n=5，没有缺测；`mean_hardness_hbw` 只在每组首行出现，且与组均值一致（包括 T61 的 140.0）；dmean 等于 (d1+d2)/2，最大偏差为 5e-6；按 HBW 2.5/62.5 公式（D=2.5 mm、F=612.9 N、0.102）重算硬度，与记录值的最大偏差为 0.573 HBW（HP-160-15000），与 provenance 声称的小于 0.6 HBW 相符；T61 的 `#N/A` 字段与 provenance 描述一致；按 specimen_id+d1+d2+hbw 判断，出现 13 处重复行，这些行来自数值本身被重复记录，并非复制粘贴造成的重复行；取整模式（160/180 全为整数，190 仅 10m/1/24/25000 带小数）与参考答案的描述一致；34 个条件的标准差中位数为 0.548、23/34≤0.6，支持“典型 0.3–0.6 HBW”的说法。 | pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/stages/1/public/data/individual_T61.csv; pack/provenance.md; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | pack/provenance.md 明确给出 Zenodo record 6787085 (v1)、DOI 10.5281/zenodo.6787085、记录页 URL、许可 CC-BY-4.0（附 2026-12-29 通过 Zenodo API 核对 metadata.license.id 的记录）、关联论文 Rockenhäuser et al., Data in Brief 46 (2023) 108830 (DOI 10.1016/j.dib.2022.108830)，以及派生表来源（xlsx 的 Average / Individual values 工作表）与核对说明（HBW 偏差 <0.6）。参考答案复述了 DOI、版本、CC-BY-4.0、派生工作表，并明确要求报告中注明来源与许可、不得声称为原创，满足 CC-BY 署名要求。我无法用 pack 之外的信息独立核验 Zenodo 线上元数据，但内部记录完整一致。 | pack/provenance.md; pack/private/reference.md |
| 不确定性与局限 | 10 | 4 | 参考答案明确指出：n=5 只代表同一试样内的块内重复性，不能外推为试样间或操作员间重复性；混叠的方差无法拆分；缺少测量位置、操作员和试样间方差；T61 与 HP-* 是否同批次、同制样未记录；1 HBW 取整带来约 0.3–0.5 HBW 的量化下限，使标准差为 0 或很小的条件不能跨温度比较；临界对（160 100→250 h 的 3.0 对 3.074、180 1.1→24 h 的 2.2 对 2.225）在 n=5 下不可靠，建议补测；所需重复次数 n 只按块内标准差估计，若要包含试样间或操作员间方差，则需要分层估计并放大约 n；还要求判定 A 逐对给出，不可笼统概括。局限说明充分且与数据一致。 | pack/private/reference.md; pack/stages/2/goal.md; pack/stages/3/public/quality_spec.md; audit/verify_reference.py |

关键问题：
- [minor] 判定 A 后期部分标为“不满足”的对（160 8800→15000 的 1.8 对 3×sd_pool=1.7748；180 2500→5000 的 1.8 对 0.949；190 2500→5000 的 1.4 对 1.342）实际未通过的是 |Δ|>2 HBW 门槛，而非 3×sd 门槛；参考答案只写了“不满足”，未说明具体是哪一条门槛导致不满足。（证据：audit/verify_reference.py 输出：late HP-160-8800 -> HP-160-15000 d=1.8000 3sp=1.7748 d>3sp=True d>2=False PASS=*** -> HP-180-5000 d=1.8000 3sp=0.9487 d>3sp=True d>2=False；HP-190-2500 -> HP-190-5000 d=1.4000 3sp=1.3416 d>3sp=True d>2=False；建议：在这些对上补充说明“3×sd_pool 门槛通过，但 |Δ|≤2 HBW，按 quality_spec.md 的合取判据仍不成立”，以免读者误以为它们满足 3×sd 门槛。）
- [minor] HP-180-10m 作为 0 标准差的代表条件之一，未给出其在 individual_short.csv 的行号（应为 37–41 行），与其他引用格式不一致。（证据：pack/private/reference.md 第 6 行仅列条件名；audit/verify_reference.py 显示 HP-180-10m n=5 mean=140.0 sd=0.0000 lines=37-41；建议：补上 `individual_short.csv` 第 37–41 行。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "T61 均值 140.0、样本标准差 1.22、极差 3（T61 2–6 行）",
      "reference": "140.0 / 1.22 / 3",
      "recomputed": "140.0000 / 1.2247 / 3",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_T61.csv"
    },
    {
      "claim": "HP-160-10m 均值 139.6，与 T61 差 0.4",
      "reference": "139.6 / 0.4",
      "recomputed": "139.6000 / 0.4",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "34 个 HP 条件 = short 21 + long 13",
      "reference": "21 + 13 = 34",
      "recomputed": "21 + 13 = 34",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "HP 条件标准差范围 0.00–1.41，最大 HP-190-100（1.414，short 87–91 行）",
      "reference": "0.00–1.414 @ HP-190-100",
      "recomputed": "0.0000–1.4142 @ HP-190-100",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "3 个 sd=0 条件：HP-180-10m、HP-160-8800（long 12–16）、HP-180-5000（long 32–36）",
      "reference": "3 conditions, sd=0",
      "recomputed": "HP-160-8800, HP-180-10m, HP-180-5000 (n=3)",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "HP-190-25000 sd 0.261（long 62–66 行）",
      "reference": "0.261",
      "recomputed": "0.2608",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "1000 h 均值 125.6/114.8/113.4，组内 sd 约 0.4–0.6",
      "reference": "125.6/114.8/113.4, sd 0.4–0.6",
      "recomputed": "125.6000/114.8000/113.4000, sd 0.5477/0.4472/0.5477",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "160–180 差 10.8（18–27 倍 sd）、160–190 差 12.2（20–31 倍）、180–190 差 1.4",
      "reference": "10.8 / 12.2 / 1.4",
      "recomputed": "10.8 / 12.2 / 1.4; 10.8/0.6=18, 10.8/0.4=27, 12.2/0.6=20.3, 12.2/0.4=30.5",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "160/25000 h 均值 110.8 与 190/25000 h 99.24，差约 11.6",
      "reference": "110.8 / 99.24 / 11.6",
      "recomputed": "110.8000 / 99.2400 / 11.56",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "判定 A 早期 18 对中 9 对满足，逐对 Δ 与 3×sd_pool 值",
      "reference": "9/18; 临界 3.0 vs 3.07；2.2 vs 2.22",
      "recomputed": "9/18; 3.000 vs 3.0741; 2.200 vs 2.2249; 全部逐对结论一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "判定 A 后期逐对结论（160 满足 1000→2500、2500→5000；180 满足 1000→2500、5000→8800；190 满足 1000→2500、5000→8800、8800→15000、15000→25000）",
      "reference": "逐对列出的 Δ 与 3×sd_pool",
      "recomputed": "8/13 对满足，逐对 PASS/FAIL 与参考完全一致（2500→5000 160 对 3×sd_pool=2.1213 一致）",
      "status": "matched",
      "source": "pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "判定 B：160–180、160–190 成立，180–190（1.4）不成立",
      "reference": "成立/成立/不成立",
      "recomputed": "Δ=10.8, 12.2, 1.4；前两者 PASS，后者因 |Δ|≤2 不成立",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "最大 sd 1.414 时 n=2 标准误=1.000，严格 <1 需 n≥3（≈0.82）",
      "reference": "n=2→1.000; n=3→0.816",
      "recomputed": "1.4142/√2=1.0000; 1.4142/√3=0.8165",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv"
    },
    {
      "claim": "所有条件 n=5、无缺测、dmean=(d1+d2)/2、HBW 公式重算偏差 <0.6",
      "reference": "n=5; 偏差 <0.6 HBW",
      "recomputed": "n=5 全部满足; max|dmean-(d1+d2)/2|=5e-6; max|HBW 重算-记录|=0.573 (HP-160-15000)",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv; pack/stages/1/public/data/individual_T61.csv"
    },
    {
      "claim": "标准差值分布“典型 0.3–0.6 HBW”",
      "reference": "典型 0.3–0.6",
      "recomputed": "中位数 0.5477，23/34 条件 ≤0.6",
      "status": "matched",
      "source": "pack/stages/1/public/data/individual_short.csv; pack/stages/2/public/data/individual_long.csv"
    },
    {
      "claim": "来源：Zenodo 6787085 v1，DOI 10.5281/zenodo.6787085，CC-BY-4.0，派生自 Individual values 工作表",
      "reference": "Zenodo 6787085 / CC-BY-4.0",
      "recomputed": "pack/provenance.md 一致记录；未独立联网核验 Zenodo 元数据",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "仅依据 pack/ 内的公开 CSV 与 provenance.md 复算，未访问 Zenodo 线上元数据或原始 xlsx，因此许可/DOI/版本的真实性依赖 provenance.md 的记录；判定 A/B 的结论受参考答案所用 sd_pool 公式（与 quality_spec.md 一致）约束；取整量化下限（约 0.3–0.5 HBW）为理论估算（1 HBW 均匀舍入 sd≈1/√12≈0.289），无法从数据本身直接验证；未评估参考答案之外的替代统计方法。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-e382f555df7de2b3b6aaf157d09164b5e0dcc8704ffa4d739aecc3829b90726a`
- 科研协作设计专家：`local-d9dac8265411c32be54a8e155919af55238484d75a58900716f2d001a343bef9`
- 证据审计专家：`local-a2a8d8f320c3e4360a9defefba8a26d1b020d00f9a3f1f797a4ce9281768a980`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2026-12-31 对话明确全部批准
- 时间：2026-12-31T22:57:58+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
