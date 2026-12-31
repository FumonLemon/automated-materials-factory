# 题包评审报告：tomobreast_2020_lungheart / 20261231-2215-tomobreast_2020_lungheart-r3

- 轮次：r3 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:16:44+08:00 · 完成：2026-12-31T22:16:44+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 100.0 | pass | 题包科学问题成立、变量条件与对照口径交代完整，参考答案关键数值可复算且结论克制，未发现编造、关键数值无支持或答案泄漏；仅有两处年龄口径和 2020 年内时间粒度需在措辞中明确。 |
| 科研协作设计专家 | 85.0 | pass | 三阶段递进清晰，验收条件与证据表高度可检查，数据与规划足以在有限轮次内完成；主要缺点在于死亡字段在阶段 1 已可见导致的递进泄漏，以及若干数值口径（Time<0、配对口径）未在验收中固定。 |
| 证据审计专家 | 92.5 | pass | 核心数值、趋势、缺失口径与限制声明均可由公开 CSV 复现，仅需澄清“日历跨度 2007–2021”为随访跨度而非全部 Year 观测范围。 |

- **总分：92.5 / 100**（三角色等权平均，最低角色 85.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：题目要区分 2020 年心肺指标变化是疫情年信号，还是测量频次/人群构成变化，并检验是否能作为限权性描述而非因果结论。该问题不依赖把 RTdose 当作随机剂量对照，也没有明显学科错误；同时正确把“无 COVID 字段、无死因字段”转化为可检验的边界条件，而不是编造机制。 | pack/task.md#三阶段; pack/stages/3/goal.md#6; pack/private/reference.md#综合判断 |
| 量纲、单位与条件 | 25 | 4 | 关键量与条件交代完整：RTdose 以 Gy 表示并说明 42/50/51/66 的分次、boost 和技术含义；Time 是距随机化天数；Age 是随机化时年龄；LVEF2 为 %，FVC/FEV1 为 L，DLCO 源数据未标单位故只作相对变化解读；fAE 为 1–5，PRO 为 0–100。对 Time<0、重复行、缺失值和不同随访窗口也有明确限制说明。 | pack/stages/1/public/data/README.md#baseline.csv; pack/stages/1/public/data/source_readme.txt; pack/private/reference.md#关键局限 |
| 对照与可比性 | 25 | 4 | 对照与可比性处理充分：明确指出 42/50/51/66 Gy 组与全乳切除、Tomo 分配、StageI 和年龄高度绑定，不能当随机剂量对照；2020 比较同时使用 2015–2019 年度基线、2018 年内部波动参照、2019→2020 与 (2018–2019 末次)→2020 同人配对、≥3 个不同年份的趋势残差，并平行报告未校正横断面、配对数、SD 和测量人数。 | pack/stages/1/goal.md#3; pack/stages/2/goal.md#3; pack/stages/3/goal.md#2; pack/private/reference.md#阶段 1 关键结论 |
| 数据与结论一致性 | 25 | 4 | 参考答案的主要数值可由公开 CSV 复算，verify_reference.py 覆盖阶段 1/2 首末变化、2020 横断面、2019→2020 配对、死亡和 PRO 断档；结论也保持描述性：不支持“2020 年疫情特异心肺恶化或死亡超额”的因果陈述，只支持横断面均值下降和测量量减少，并明确配对样本仅个位数到二十余人、趋势残差受 +22.04/-17.96 极端个案驱动、死因字段缺失。 | pack/private/verify_reference.py; pack/private/reference.md#阶段 3 关键结论; pack/acceptance.md#阶段 3 必达数值 |

关键问题：
- [minor] 死亡比较中的“年龄”实际取自 baseline_full.csv 的 Age，即随机化时年龄，不是死亡时年龄；阶段 3 表述“2020 四例平均年龄 70.8”未显式标注这一点，容易被读成死亡时年龄。（证据：pack/stages/3/public/data/README.md#baseline_full.csv；pack/private/reference.md#死亡；pack/stages/3/public/data/baseline_full.csv；建议：在死亡段落统一写“随机化时年龄”，并说明该队列没有死亡时年龄字段，不能把 70.8 岁解释为死亡时平均年龄。）
- [minor] 数据只有 Year 粒度和 Time（距随机化天数），没有 2020 年内的测量日期，也没有 COVID 感染/检测字段；因此“2020 年疫情年信号”只能作为日历年层面的暴露代理，无法区分 2020 年内疫情前与疫情后测量。（证据：pack/stages/3/public/data/README.md#longitudinal_2020_2021.csv；pack/stages/3/public/data/README.md#baseline_full.csv；pack/task.md#三阶段；建议：在阶段 3 局限中明确 2020 为年度粒度、不能做疫情时点归因，报告措辞使用“2020 日历年”而非“COVID 效应”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段分别回答三类不同问题：阶段 1 检查剂量组结构与混杂，判断能否识别剂量效应；阶段 2 补齐 2015–2019 年基线，量化测量节奏，并比较横断面均值与同人配对；阶段 3 用 2020–2021 年数据和基线中的死亡、随访字段，归因于疫情年外部因素，并区分可支撑与不可支撑的结论。每阶段增加的都是新维度（混杂、方法口径、归因与决策），不是同一问题更换参数后重复。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 3 | 阶段 2 新增的 2018–2019 年数据确实推翻“只有 2020 年异常”：2018 年 fAEHeart/fAELung 的 <5 比例（20.2%/24.6%）已接近 2020 年，且年度均值差与同人配对方向不一致（FVC 年度均值 2.74→2.36，同人仅 +0.06），足以让研究者改判。阶段 3 新增的 2020 年 PRO（患者报告结局）为 0 行、2021 年指标回落、2020 年与 2019 年同为 4 例死亡，也让因果叙事站不住。扣分原因有两处：一是阶段 3 goal.md 提前禁止因果表述，并预先给出“同人样本很小”的结论，压缩了假设被推翻的空间；二是阶段 1 公开的 longitudinal_to_2017.csv 已带 Died 列（reference.md 亦指出 ≤2017 有 10 行 Died=1），使“死亡字段到阶段 3 才出现”的递进不完整。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/stages/1/public/data/README.md |
| 可交互完成性 | 20 | 3 | 全部计算都只需读取 CSV 并做统计，数据量小（123 例 / 4,674 行），不要求联网或安装第三方工具；阶段 3 最难的趋势残差口径已在 goal.md 中逐步写明（≥3 个不同 Year、最小二乘、2020 年观测均值减预测值），与 reference.md 一致。风险是验收要求的具体数值对口径非常敏感（是否含 Time<0 记录、当年末次值还是均值、按行还是按患者计分母），且阶段 3 一轮要产出 5 张证据表并做 6 项子任务，对有限轮次的 Agent 偏重。 | pack/stages/3/goal.md; pack/acceptance.md; pack/private/verify_reference.py |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎都绑定报告、可复现代码、4 张以上证据 CSV（具体列出每张表内容）与可复算数值（如四组例数 23/21/35/44、首末变化 −0.87/−0.30/−0.24/−1.20、配对 n 与均差），并要求每个数字注明来源文件与口径；另有明确红线：不得阶段泄漏，不得作因果表述，不得给出个体临床建议。仅两处略弱：首末变化的 Time<0 处理口径未写死，且 private/verify_reference.py 只覆盖验收数值的子集，同人配对与趋势残差未被自动校验。 | pack/acceptance.md; pack/private/reference.md; pack/private/verify_reference.py |
| 题目区分度 | 15 | 3 | 题目绑定具体前瞻队列（TomoBreast，Zenodo 5919956）与具体归因问题（2020 年横断面变化是疫情年信号，还是测量频次与人群构成造成的假象），交付物是方法学判断与证据表，不是换数据集、换指标的参数题。本评审视角只能看到这一份题包，无法与同批题包直接比对；但“分阶段释放同一队列 + 剂量组天然混杂”的结构在本流水线中可能被复用，主要差异仍在研究问题的实质上。 | pack/task.md; pack/provenance.md; pack/acceptance.md |

关键问题：
- [minor] 阶段 1/2 公开的纵向表 longitudinal_to_2017.csv 已包含 Died 列（≤2017 至少有 10 行 Died=1），与 task.md 和 README 描述的“阶段 3 才加入死亡字段”不一致，使死亡信息的递进存在泄漏。（证据：pack/stages/1/public/data/README.md（列 Died 出现在阶段 1 纵向表）与 pack/task.md 阶段 3 描述；pack/private/reference.md 第 19 行已自认；pack/acceptance.md 红线依赖禁止“据此下死亡结论”的约定维持。；建议：在阶段 1/2 的纵向切片中去掉 Died 列（或在 task.md、README 中明确说明 Died 自始存在，而阶段 3 只补充基线 Died/YearLFU/LengthFU），并把红线从“不得下结论”改为“字段不可见”。）
- [minor] 首末变化口径未写死是否包含 Time<0 的随机前记录；按 Time 排序并包含全部行，与剔除 Time<0 再排序，会给出不同的均值变化和下降人数，可能让合规解答得出与验收不同的数值。（证据：pack/stages/1/goal.md 第 11 行（“按 Time 排序”）与 pack/stages/1/public/data/README.md 第 41 行（提示含 Time<0，但只要求“说明处理口径”）；pack/private/reference.md 第 128 行说明参考实现包含 217 行 Time<0。；建议：在 packs/stages/1/goal.md 或 acceptance.md 明确固定口径（含 Time<0，按 Time 排序取首末），或验收同时接受两种口径并注明差异范围。）
- [minor] private/verify_reference.py 只覆盖验收数值的子集：2015–2017 年度横断面与患者数、2018 vs 2019 配对、2018–2019 末次到 2020 的配对、趋势残差、逐年死亡与 fAEBreast 比例等均未被脚本断言。（证据：pack/private/verify_reference.py 第 139 行只校验 2019→2020 配对；reference.md 第 5 行自认脚本覆盖为子集；acceptance.md 第 24、26、27、34–36、38 行的数值未进校验。；建议：把上述数值补入 verify_reference.py 的断言，或在 reference.md 中明确哪些数值是手工复算、误差容忍度是多少。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我独立重算后，确认全部核心数值、行数、分组结构、年度横断面、同人配对、趋势残差与死亡统计都和参考答案一致；但“日历跨度 2007–2021”按公开纵向表 Year 字段复算得到 1998–2021，原因是包含 217 行 Time<0 的随机前记录。只按 Time≥0 的随访范围看，最早是 2007 年，因此该说法作为“随访跨度”成立，但需要澄清口径。 | pack/stages/1/public/data/baseline.csv; pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv; pack/stages/3/public/data/baseline_full.csv; audit/verify_reference.py |
| 引用可追溯 | 25 | 4 | 关键表、数值与结论都能对应到具体公开 CSV 文件、列和明确的筛选口径，包括剂量组、首末变化、年度横断面、同人末次配对、2020 趋势残差和死亡年份。参考说明也解释了阶段 1 的基线表不含 Died，但纵向表自带 Died 这一容易混淆的字段。 | pack/private/reference.md:5-20; pack/private/reference.md:22-57; pack/private/reference.md:61-111; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数和列数、分段年份、123 例基线一致性、217 行 Time<0、2 组 Nr+Time 重复、缺失值处理、单位与分母口径都与公开 README 和 provenance 一致，独立脚本均复现；未发现清洗或筛选与说明冲突。 | pack/provenance.md:22-30; pack/stages/1/public/data/README.md:25-41; pack/stages/3/public/data/README.md:3-14; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | 论文 DOI、Zenodo record DOI、发布日期、CC-BY-4.0 许可、去标识化说明、源文件 SHA-256 与制表符转 CSV 的派生规则均明确写入 provenance 和公开 README。 | pack/provenance.md:3-20; pack/provenance.md:22-33; pack/stages/1/public/data/README.md:3 |
| 不确定性与局限 | 10 | 4 | 参考答案明确说明：数据缺少 COVID 感染、检测、就诊原因和死因；2020 PRO 断档；配对小样本；剂量组严重混杂；测量构成变化；极端残差影响；多种配对和残差口径的敏感性；并避免因果与个体临床建议。 | pack/private/reference.md:103-121; pack/private/reference.md:123-132; audit/verify_reference.py |

关键问题：
- [minor] 参考答案称日历跨度为 2007–2021，但公开纵向表的 Year 字段实际范围为 1998–2021；差额来自 217 行随机前 Time<0 记录。若指随机化/随访日历跨度，则 Time≥0 的最早年份确为 2007，所述成立，但需要在上下文中明确口径。（证据：public 纵向 CSV 中 Year 最小值为 1998（如 pack/stages/1/public/data/longitudinal_to_2017.csv 的 Time=-3994、Year=1998）；Time≥0 的最早 Year 为 2007；参考在 pack/private/reference.md:115 写“日历跨度 2007–2021”，同时在 :128 承认含 217 行 Time<0。；建议：改为“随机化/随访日历跨度 2007–2021（纵向表另含最早 1998 年、217 行 Time<0 的随机前记录）”，避免把全部观测年份说成 2007 起。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "基线 123 行；纵向三段 3,835 / 537 / 302 行，总计 4,674 行",
      "reference": "123；3835 / 537 / 302；4674",
      "recomputed": "123；3835 / 537 / 302；4674（2018=317、2019=220、2020=134、2021=168）",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv; pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "四剂量组例数与平均年龄",
      "reference": "42/50/51/66 = 23/21/35/44；56.77/54.33/54.56/59.01",
      "recomputed": "23/21/35/44；56.7686/54.3255/54.5611/59.0068",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv"
    },
    {
      "claim": "基线混杂结构（Mastectomy / Tomo / StageI / 化疗任一 / 同期 / 死亡）",
      "reference": "42: 23/23/2/17/13/4；50: 20/2/1/13/10/3；51: 1/33/24/12/9/4；66: 1/1/26/14/10/9",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv; pack/stages/3/public/data/baseline_full.csv"
    },
    {
      "claim": "截至 2017 年首末变化",
      "reference": "LVEF2 -0.87 (63/123)；FVC -0.30 (108/123)；FEV1 -0.24 (105/123)；DLCO -1.20 (90/122)",
      "recomputed": "-0.8665 (63/123)；-0.2973 (108/123)；-0.2415 (105/123)；-1.1990 (90/122)",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv"
    },
    {
      "claim": "截至 2019 年首末变化",
      "reference": "LVEF2 -1.16 (64/123)；FVC -0.37 (112/123)；FEV1 -0.27 (107/123)；DLCO -1.58 (93/122)",
      "recomputed": "-1.1613 (64/123)；-0.3724 (112/123)；-0.2722 (107/123)；-1.5793 (93/122)",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv"
    },
    {
      "claim": "2018/2019 年度横断面（LVEF/FVC/FEV1/DLCO/fAEHeart/fAELung）",
      "reference": "2018: 11/62.96, 27/2.74, 29/2.12, 22/16.97, 119/4.52, 118/4.47；2019: 16/59.85, 29/2.36, 31/1.79, 19/15.59, 95/4.74, 99/4.54",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv"
    },
    {
      "claim": "2020/2021 年度横断面",
      "reference": "2020: LVEF 18/57.32, FVC 23/2.31, FEV1 24/1.79, DLCO 16/13.51, fAEHeart 46/4.30, fAELung 44/4.25；2021: 7/59.11, 13/2.46, 13/1.80, 10/14.01, 43/4.56, 36/4.61",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "fAE<5 比例（2015–2021）",
      "reference": "fAEHeart 18.6/14.0/12.9/20.2/13.7/26.1/20.9；fAELung 7.2/9.8/13.3/24.6/22.2/31.8/13.9；fAEBreast 2019=32.1、2020=33.3",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "2015–2021 测量节奏与 LVEF2 患者数",
      "reference": "行数 195/194/284/317/220/134/168；患者 86/99/112/111/96/71/104；LVEF 患者 15/27/16/10/15/13/6",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "LVEF2 同人重叠人数",
      "reference": "2018↔2019=2、2019↔2020=3、2018↔2020=5、2020↔2021=2",
      "recomputed": "2 / 3 / 5 / 2",
      "status": "matched",
      "source": "pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "PRO 测量行数与年度均值",
      "reference": "2018 各 77 行；2019 各 24 行；2020/2021 为 0 行；2019 均值 72.22/65.74/79.17",
      "recomputed": "77/24/0/0；72.22/65.74/79.17",
      "status": "matched",
      "source": "pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "2018 vs 2019 同人配对",
      "reference": "LVEF n=2 -3.04；FVC n=6 +0.06；FEV1 n=6 +0.04；DLCO n=2 +0.77；fAEHeart n=47 -0.04；fAELung n=46 +0.11",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/longitudinal_2018_2019.csv"
    },
    {
      "claim": "2019→2020 同人末次值配对与（2018–2019 末次）→2020 配对",
      "reference": "LVEF 3/-0.47/1；FVC 7/-0.15/5；FEV1 7/-0.14/5；DLCO 5/-2.59/4；fAEHeart 18/-0.33；fAELung 17/-0.06；18–19末次→2020 LVEF 6/-2.00/3、DLCO 6/-2.22/5",
      "recomputed": "全部一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "2020 当年均值口径敏感性",
      "reference": "LVEF 2019末次 vs 2020均值 n=3 -2.49；2019均值 vs 2020均值 -3.15；2018–2019末次 vs 2020均值 n=6 -3.01；DLCO n=6 -2.11",
      "recomputed": "全部一致（LVEF SD 5.86、DLCO SD 5.61 亦一致）",
      "status": "matched",
      "source": "pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "2020 相对 2019 前线性趋势残差",
      "reference": "LVEF n=13 均值 -1.90，中位 -2.48，8/13 低于趋势，范围 -17.96 至 +22.04；FVC n=15 +0.03；DLCO n=14 -0.42，中位 -0.97，8/14 低于趋势",
      "recomputed": "全部一致；敏感性 -1.28 / -1.24 / -1.86 亦一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "死亡总数、逐年人数、2020 个案年龄与剂量",
      "reference": "20/123；2019=4、2020=4、2021=1；2020 四例平均 70.82，其余 60.79；Nr 16/42/45/103；Nr116 在 2021",
      "recomputed": "20；逐年 1/1/2/1/3/0/2/1/4/4/1；70.82 vs 60.79；四例 Nr 16(71.3,66Gy)、42(58.8,66Gy)、45(78.6,42Gy)、103(74.5,51Gy)；Nr116 66.6 岁、66Gy、2021",
      "status": "matched",
      "source": "pack/stages/3/public/data/baseline_full.csv"
    },
    {
      "claim": "随访 LengthFU 中位数 4,294 天",
      "reference": "4294",
      "recomputed": "4294.0",
      "status": "matched",
      "source": "pack/stages/3/public/data/baseline_full.csv"
    },
    {
      "claim": "Time<0 行数与 Nr+Time 重复组",
      "reference": "217 行 Time<0；Nr32/Time48、Nr54/Time53 各 2 行",
      "recomputed": "217；两组各 2 行",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv"
    },
    {
      "claim": "日历跨度 2007–2021",
      "reference": "2007–2021",
      "recomputed": "全部纵向 Year 为 1998–2021（217 行 Time<0）；Time≥0 最早 Year 为 2007，隐含随机化年份 2007–2011",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/3/public/data/baseline_full.csv"
    },
    {
      "claim": "来源、DOI、发布日期与 CC-BY-4.0",
      "reference": "10.3390/cancers14246241；10.5281/zenodo.5919956；2022-01-30；CC-BY-4.0",
      "recomputed": "provenance 中四项均明确存在",
      "status": "matched",
      "source": "pack/provenance.md"
    },
    {
      "claim": "源文件 SHA-256 与 source_data 一致",
      "reference": "provenance 列有 5 个源文件哈希并称一致",
      "recomputed": "pack 未包含源文件，无法离线复核这些哈希",
      "status": "unchecked",
      "source": "pack/provenance.md:10-20"
    },
    {
      "claim": "论文报告 2020 年 5 例非癌症死亡",
      "reference": "参考标注为外部背景、非验收项",
      "recomputed": "pack 未含论文全文，未核对",
      "status": "unchecked",
      "source": "pack/private/reference.md:111"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "审计仅使用 pack 内公开 CSV、README、provenance 与私有参考答案；未联网核对 Zenodo API、论文全文或源文件哈希（源文件不在 pack 中）。因此外部论文“5 例非癌症死亡”无法独立核实，源文件到公开 CSV 的派生一致性只能依据 provenance 自述。公开纵向表包含 1998 年起的随机前记录，因此全表 Year 范围与“随访日历跨度 2007–2021”存在口径差异。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-071406cf8e08a063d6cfb92dcbf24aaf4a454ee297bd4ff618ee99f8d15a5312`
- 科研协作设计专家：`local-3bb3a4835ef755fe36b534f1e9015cc17a00a023c85c7548bfc02989a784b912`
- 证据审计专家：`local-452e967ed022a5380c1f20cfb5553d0062e108958abd3bd4b16cf87875927ea6`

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
