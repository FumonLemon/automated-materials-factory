# 题包评审报告：altitude_neocytolysis_erythropoiesis / 20261231-2221-altitude_neocytolysis_erythropoiesis-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:23:07+08:00 · 完成：2026-12-31T22:23:07+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 100.0 | pass | 题包基于真实公开数据集，单位条件、配对基线与缺失口径交代清楚，参考答案的数值与方向性结论可由 CSV 复算，且明确划出了「不能证明无 neocytolysis」的证据边界，因此学科上站得住。 |
| 科研协作设计专家 | 95.0 | pass | 题包三阶段递进清晰、新证据能驱动假设修正、数据规模可交互完成，主要需澄清阶段均值的统计口径并弱化阶段 2 生成受抑的措辞。 |
| 证据审计专家 | 90.0 | pass | 独立脚本复算参考答案全部关键数值、计数、缺失模式与精确 Wilcoxon p 值均与公开 CSV 一致（0 处不一致），来源/许可与证据边界的表述诚实且有据，仅存原始文件校验信息不可自证与引用粒度、n 口径标注三处小瑕疵。 |

- **总分：95.0 / 100**（三角色等权平均，最低角色 90.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题（高原返回后 Hb 回落是 neocytolysis 还是生成减少 + 正常清除）是真实的、可证伪的生理学争议，来自 Klein et al. 2021 的原始研究；阶段 2、3 把两种机制写成可逐条检验的时间/方向预测（AnnexinV 应在 Hb 下降窗口升高 vs 网织红/CD71 下降而 AnnexinV 不升），并明确要求说明表格数据做不到什么，没有明显学科错误。 | pack/task.md#核心竞争机制; pack/stages/2/goal.md#3; pack/stages/3/goal.md#3-4; pack/provenance.md#主论文 |
| 量纲、单位与条件 | 25 | 4 | 单位与量纲完整且正确：Hb g/L（明确为 ABL 浓度而非 total Hb mass）、Hctc %、GSH/GSSG/GSH_TOT µmol/g Hb、water %、Sphericity 无量纲，AnnexinV/CD71/MBBR_f/EMA_f/FS 明确标为 AU 并注明不可换算为绝对量；暴露条件（Jungfraujoch 3450 m、19 天、SL3–SL52）与采样日命名完整；特殊点如 day2 全部为 d-60、与 pre 日不一致而被禁用、FS 是否 normalized to control 已标注，处理得当。 | pack/stages/1/public/data/README.md#列定义; pack/stages/3/public/data/README.md#文件-缺失与口径; pack/stages/1/public/data/README.md#关键结构 |
| 对照与可比性 | 25 | 4 | 对照条件明确：以每名受试者自身 pre 日均值为基线做配对，pre 为交错设计（4 个 pre 日各 6 人、每人 2 个 pre 日）导致 Hb/GSH 配对 n=10（SL52 n=9）、Reticount/CD71/AnnexinV n=12、Hctc n=12 的差异都在验收与参考中明确列出；3 个技术重复按 AVG 处理，没有当作生物学重复；pre14/pre15.5 在部分指标上缺失、Sphericity 在 SL52 无值均已标注；同时承认缺少不暴露对照组与直接溶血指标，因此没有把比较过度包装。 | pack/stages/1/public/data/README.md#关键结构; pack/stages/2/public/data/README.md#缺失与口径; pack/provenance.md#复算口径; pack/private/reference.md#其他局限 |
| 数据与结论一致性 | 25 | 4 | 抽查一致：pre Hb 日值 (158.58, 157.00) 均值 157.79，HA 日值 (169.62, 175.25) 均值 172.44，SL 加权均值 160.30；EMA_f/FS/MBBR_f pre 均值可由四日均值复算（79.86/346.67/36.20）；逐日均值、配对方向人数与 p 值都与指定的精确 Wilcoxon 口径自洽；手工核算 SL52 AnnexinV 11 人均值 0.352 与“0.35”吻合。结论克制：明确指出 AnnexinV 在 Hb 下降最快的窗口（HA18→SL3→SL11）未升高，只在 SL52 升高，并拒绝据此声称“无 neocytolysis”，同时注明多条统计比较未校正、n=12 检验效能低、AnnexinV 为未分群测定，未作数据不支持的外推。 | pack/private/reference.md#阶段 1/2/3 关键结论; pack/private/reference.md#整合判断; pack/stages/2/public/data/JFJ_stage2.csv#SL52 行; pack/acceptance.md#阶段 1-3 必达数值 |

关键问题：
- [minor] 把「生成减少 + 正常衰老清除」与「新生 cohort 选择性破坏」当作二元互斥机制，但两者并不严格互斥；分析也没有纳入 total Hb mass、haptoglobin 或溶血指标。（证据：pack/stages/2/goal.md#3；pack/private/reference.md#证据边界；建议：把两种机制的措辞写成“竞争性预测中相对支持度”，并在机制对照表中补一行“需要外部证据”，避免读者误读为互斥二元。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段分别处理表型时间过程、生成与破坏的机制竞争、氧化与膜状态的整合判断；阶段 2 不是简单增加参数，阶段 3 引入新的生物学层面并要求回收证据边界，递进自然。 | pack/task.md 第 13–15 行; pack/stages/2/goal.md 第 9–12 行; pack/stages/3/goal.md 第 7–10 行 |
| 新证据能改变下一步 | 25 | 4 | 阶段 2 的 AnnexinV 在 Hb 下降窗口（SL3–SL11）未升高、仅 SL52 升高，直接挑战经典 neocytolysis 预测并引出晚期清除或老化的追问；阶段 3 的 GSSG 升、GSH/GSSG 降及 EMA_f/FS 改变既可能支持破坏，又因时间较晚迫使研究者修正简单结论并明确边界。 | pack/acceptance.md 第 26–27 行; pack/private/reference.md 第 50 行; pack/private/reference.md 第 83–84 行; pack/stages/3/goal.md 第 9–10 行 |
| 可交互完成性 | 20 | 4 | 数据仅 95 行、12 名受试者且 n≤12 可完整枚举精确 Wilcoxon；CSV 列名、单位、缺失模式和各阶段产物均在数据说明与 goal 中明确，单一脚本可按阶段迭代生成统计与证据表，有限轮次内可完成。 | pack/stages/1/public/data/README.md 第 19–28 行; pack/stages/2/public/data/README.md 第 15–18 行; pack/stages/3/public/data/README.md 第 20–28 行; pack/stages/1/goal.md 第 7–12 行 |
| 验收条件可检查性 | 20 | 3 | 验收条件包含大量可复算的具体数值、至少 3 张证据 CSV、可复现代码、三阶段报告和证据边界清单，整体可检查；但阶段描述统计按未加权 AVG 行、配对统计按个体 pre 均值，两类口径未在题面明确，且 GSH_TOT 缺少具体目标值或配对检验要求。 | pack/acceptance.md 第 3–10 行; pack/acceptance.md 第 14–18 行; pack/acceptance.md 第 30–37 行; pack/stages/3/goal.md 第 7–8 行 |
| 题目区分度 | 15 | 4 | 题目绑定 Klein et al. 2021 的 12 人高海拔暴露与返回随访数据集，围绕 Hb 动力学、生成/破坏标志物和氧化/膜状态设计三层机制检验，不是同一问题换阈值或换指标重复。 | pack/task.md 第 1–7 行; pack/provenance.md 第 4–18 行; pack/stages/1/goal.md 第 5–10 行; pack/stages/2/goal.md 第 9–12 行 |

关键问题：
- [minor] 阶段均值按未加权 AVG 行计算、配对基线按个体 pre 均值计算，两种口径在 pre 指标上会给出不同结果（例如 Hb pre 为 157.79 与个体基线均值 158.05），但 task.md 只要求构造个体基线，acceptance.md 未说明阶段均值口径，容易使按个体基线汇总的严谨报告被误判。（证据：pack/stages/1/goal.md 第 7 行要求构造每名受试者的 pre 基线；pack/acceptance.md 第 15 行要求阶段均值 pre 157.79；pack/provenance.md 第 18 行才说明 AVG 行未加权。；建议：在 acceptance.md 明确写出阶段描述统计为所有 AVG 行未加权、配对基线为个体 pre 均值，并要求报告分别标注 n；对 water、GSH 等不平衡 pre 指标同样说明。）
- [minor] 阶段 2 验收把「生成标志在返回后下降」写成既定结论，但 Reticount 在 SL11 的变化 p≈0.077 不显著，且 SL3 仍高于基线；只有 CD71 在 SL11 显著下降。严格报告若强调 Reticount 证据弱，可能被视为未达到验收中的机制结论。（证据：pack/acceptance.md 第 25 行列出 Reticount SL11 −0.36（p≈0.0771），第 27 行仍概括为生成标志下降并支持生成受抑；pack/private/reference.md 第 49 行也注明 Reticount SL11 仅为 p=0.077。；建议：将验收措辞改为「CD71 在 SL11 显著下降，Reticount 同向但未达显著（p≈0.077），综合为生成受抑的有限证据」，并要求报告区分显著与仅方向性证据。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用独立脚本（不使用 scipy）从三份公开 CSV 重算了全部关键数值，包括结构计数，13 个指标的三阶段均值±SD 与 n，各采样日均值，GSH/GSSG 比值（逐受试者×采样日），6 个时点的配对平均变化、正负人数与双侧精确 Wilcoxon p 值（n≤12 时枚举全部 2^n 种符号翻转，平秩取中位秩）。约 200 条断言全部通过，只有取整误差（如 GSH SL3 均值为 0.103，参考写作 0.10；EMA_f SL24 为 -0.0071，参考写作 -0.01）。p 值连小数位都一致（如 Hb HA3 0.009766 对 0.0098，AnnexinV SL52 0.000977 对 0.0010，Reticount HA18 0.001465 对 0.0015，EMA_f SL3 0.001465 对 0.0015）。趋势判断（高原升高、SL11 回基线、生成标志回落、AnnexinV 仅在 SL52 升高）与重算方向一致。 | pack/stages/1/public/data/JFJ_stage1.csv; pack/stages/2/public/data/JFJ_stage2.csv; pack/stages/3/public/data/JFJ_stage3.csv; audit/verify_reference.py; audit/verify_output.txt |
| 引用可追溯 | 25 | 3 | 所有数字都对得上具体列、studyday、受试者与缺失情况（例如“SL52 缺 03IS”、Sphericity 在 pre14/pre15.5/SL52 缺失、water 在 pre15.5 缺失，均核实无误），计算口径（AVG 行、个体 pre 均值基线、精确 Wilcoxon）也在 reference 与 provenance 中明确声明。不足：引用路径以通配符 `stages/{1,2,3}/public/data/JFJ_stage*.csv` 出现，未逐数字给出具体文件，也未给出行号或单元格级锚点，因此读者不能凭 reference 本身定位到行；`source_data/JFJ_data.xlsx` 的 SHA-256 与 `metadata.license.id` 引用在题包内无法核验（该文件未随包分发）。 | pack/private/reference.md; pack/provenance.md; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 结构断言全部核实：95 行、全部是 ID 含 AVG 的行、12 个受试者代码与列出的一致、10 个 studyday 名称一致、4 个 pre 日各 6 人且每人恰覆盖 2 个 pre 日、HA3/HA18/SL3/SL11/SL24 各 12 人、SL52 有 11 人（缺 03IS）。缺失模式核实：Hb、GSH、GSSG、GSH_TOT 只在 pre12/pre15.5 有值（配对 n=10，SL52 为 n=9），Reticount、CD71、AnnexinV 只在 pre12/pre13 有值（配对 n=12，SL52 为 n=11），Sphericity 72 个非空值（pre 12 / HA 24 / SL 36，SL52 无数据），water 89 个非空值（pre 18，不含 pre15.5）。没有重复的受试者-日期组合，也没有缺列；stage1/2/3 共有列取值逐字节一致，列数 9/12/20 与 provenance 一致。单位说明（Hb 为浓度而非 total Hb mass，GSH 单位为 µmol/g Hb，FS 为未标明 normalized to control 的 AU）在 README 中已交代，`day2` 的 pre 因子陷阱已被 README 警告并被 reference 规避。仅小瑕疵：20 行的 GSH_TOT 与 GSH+GSSG 相差 ±0.01（两位小数舍入），README 把它写作 GSH+GSSG 属近似描述；reference 未依赖该等式，不影响结论。 | pack/stages/3/public/data/JFJ_stage3.csv; pack/stages/3/public/data/README.md; pack/provenance.md; audit/verify_reference.py |
| 来源与许可 | 15 | 3 | 来源链清晰：主论文的作者、期刊、卷页、2021-03-17、DOI 10.1111/apha.13647 齐备；数据集 Zenodo 5832507、DOI 10.5281/zenodo.5832507、发布日期，以及 `related_identifiers` 中 isPartOf 的证据、CC-BY-4.0 许可与署名（CC-BY 署名要求由论文引用满足）也都有。局限在于 `source_data/JFJ_data.xlsx`、`zenodo_record.json` 未随题包分发，因此声明的文件大小、两个 SHA-256 与 `metadata.license.id` 字段在题包内无法自证，只能通过外部 Zenodo 记录核验；这不构成 DOI 或许可缺失。隐私说明（仅受试者代码、无身份信息）与用途限制也已写明。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/README.md |
| 不确定性与局限 | 10 | 4 | 诚实度很高：明确写出论文结论是「absence of neocytolysis」，但本表不能独立复现该结论；明确缺少新生红细胞 cohort 标记、动力学建模，缺少直接溶血/清除指标（haptoglobin、LDH、间接胆红素、CO、total Hb mass），没有同期不暴露对照，AnnexinV 为未分群全血测定、对少量新生 cohort 不敏感，SL52 的 AnnexinV 升高可能反映后期清除；「正常衰老清除」一侧无法独立检验。还自曝多重比较未校正、边缘 p 值只作方向性证据、n=12 效能低、3 个技术重复不是生物学重复、交错 pre 导致 n=9–12、指标成块缺失、Hb 为浓度而非总血红蛋白质量、渗透类指标无 pre 基线不能配对。这些说法都与从数据中核实到的情况一致。 | pack/private/reference.md; pack/stages/3/goal.md; pack/acceptance.md |

关键问题：
- [minor] provenance 中的原始文件校验信息（JFJ_data.xlsx 1,236,687 B、SHA-256 8b4156...、zenodo_record.json 的 SHA-256 与 metadata.license.id）在题包内无法核验，因为 `source_data/` 未随包分发。（证据：pack/provenance.md 第 8–11 行；本工作区 pack 目录只含 stages/*/public/data 下的三份 CSV 与 README。；建议：把两个原始文件的哈希摘要、`metadata.license.id` 与 `related_identifiers` 的原始片段以文本形式嵌进 provenance，或在题包中附 `zenodo_record.json`。）
- [minor] 阶段 3 写「GSH/GSSG 比值 pre 11.54（n=12）」，此处 n=12 是行数（10 名受试者×采样日），而同一段落说配对 n=10，并列为 n 时未标注为行数，容易被误读成 12 名受试者。（证据：pack/private/reference.md 第 58 行 vs 第 72 行；audit/verify_reference.py 重算 pre 比值 11.541、行数 12、有基线受试者 10。；建议：改为「pre 11.54（12 个受试者-日，来自 10 名受试者）」，或在表头区分「观测数」与「受试者数」。）
- [minor] reference 的引用粒度是文件通配符加列/时点描述，没有逐数字标注具体文件（stage1/2/3）或行号；acceptance 要求「报告中每个数字须注明来源文件与计算口径」。（证据：pack/private/reference.md 第 5 行、第 18–20 行等；pack/acceptance.md 第 3 行。；建议：在每个数值块前标注 `JFJ_stageN.csv:列名`，或统一改为表内注明来源列与脚本函数名。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "95 行全部为 ID 含 AVG 的汇总行，12 名受试者，10 个 studyday",
      "reference": "95 / 12 / 10",
      "recomputed": "95 / 12 / 10；ID 含 AVG 95 行",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "4 个 pre 日各 6 人、每人 2 个 pre 日；HA/SL3-24 各 12 人；SL52 11 人缺 03IS",
      "reference": "6/6/6/6；每人 2；12×5；SL52=11 缺 03IS",
      "recomputed": "pre12/13/14/15.5=6,6,6,6；每人均 2；HA3..SL24=12；SL52=11，缺 03IS",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "阶段均值 Hb：pre 157.79±6.08（n=12）/ HA 172.44±7.44（n=24）/ SL 160.30±5.84（n=47）",
      "reference": "157.79±6.08, 172.44±7.44, 160.30±5.84",
      "recomputed": "157.7917±6.0807 (12), 172.4375±7.4415 (24), 160.2979±5.8381 (47)",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "阶段均值 Hctc：48.51±1.98 / 52.72±2.16 / 49.17±1.71（n=24/24/47）",
      "reference": "48.51±1.98, 52.72±2.16, 49.17±1.71",
      "recomputed": "48.5125±1.9848, 52.7160±2.1604, 49.1745±1.7102（24/24/47）",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "Hb 逐日均值 HA3 169.62 / HA18 175.25 / SL3 163.54 / SL11 159.54 / SL24 160.29 / SL52 157.59（n=11）",
      "reference": "169.62, 175.25, 163.54, 159.54, 160.29, 157.59",
      "recomputed": "169.625, 175.25, 163.5417, 159.5417, 160.2917, 157.5909（n=11）",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "配对 Hb：HA3 +12.30（8/2, p=0.0098）、HA18 +18.10（10/0, p=0.0020）、SL11 +2.20（5/5, p=0.5742）、SL52 +1.00（5/4, p=0.7148）",
      "reference": "+12.30 p=0.0098; +18.10 p=0.0020; +2.20 p=0.5742; +1.00 p=0.7148",
      "recomputed": "+12.30 p=0.009766 (8/2, n=10); +18.10 p=0.001953 (10/0, n=10); +2.20 p=0.574219 (5/5, n=10); +1.00 p=0.714844 (5/4, n=9)",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "配对 Hctc：HA3 +3.34（11/1, p=0.0010）、HA18 +5.07（12/0, p=0.0005）、SL3 +1.52（p=0.0771）、SL11 +0.40（p=0.9097）、SL52 +0.13（4/7, p=0.9658）",
      "reference": "+3.34 p=0.0010; +5.07 p=0.0005; +1.52 p=0.0771; +0.40 p=0.9097; +0.13 p=0.9658",
      "recomputed": "+3.3403 p=0.000977 (11/1); +5.0667 p=0.000488 (12/0); +1.5208 p=0.077148 (9/3); +0.3958 p=0.909668 (6/6); +0.1341 p=0.965820 (4/7, n=11)",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "阶段均值 Reticount 1.99±0.48 / 2.36±0.51 / 1.93±0.48；CD71 0.139±0.029 / 0.219±0.105 / 0.150±0.067；AnnexinV 0.201±0.060 / 0.123±0.043 / 0.235±0.080",
      "reference": "1.99/2.36/1.93; 0.139/0.219/0.150; 0.201/0.123/0.235",
      "recomputed": "1.9943±0.4845, 2.3588±0.5071, 1.9260±0.4782; 0.1393±0.0292, 0.2190±0.1048, 0.1505±0.0674; 0.2014±0.0597, 0.1232±0.0430, 0.2354±0.0797（n=12/24/47）",
      "status": "matched",
      "source": "pack/stages/2/public/data/JFJ_stage2.csv"
    },
    {
      "claim": "Reticount 逐日 HA18 2.60 → SL11 1.64；CD71 HA3 0.24 → SL11 0.12；AnnexinV HA18 0.13 → SL11 0.21 → SL52 0.35",
      "reference": "2.60/1.64; 0.24/0.12; 0.13/0.21/0.35",
      "recomputed": "2.6033/1.6378; 0.2386/0.1172; 0.1289/0.2053/0.3524",
      "status": "matched",
      "source": "pack/stages/2/public/data/JFJ_stage2.csv"
    },
    {
      "claim": "配对 Reticount：HA18 +0.61（p=0.0015）、SL3 +0.37（p=0.0049）、SL11 −0.36（3/9, p=0.0771）；CD71：HA3 +0.099（12/0, p=0.0005）、SL11 −0.022（2/10, p=0.0425）",
      "reference": "+0.61 p=0.0015; +0.37 p=0.0049; -0.36 p=0.0771; +0.099 p=0.0005; -0.022 p=0.0425",
      "recomputed": "+0.6090 p=0.001465 (11/1); +0.3688 p=0.004883 (10/2); -0.3565 p=0.077148 (3/9); +0.0993 p=0.000488 (12/0); -0.0221 p=0.042480 (2/10)",
      "status": "matched",
      "source": "pack/stages/2/public/data/JFJ_stage2.csv"
    },
    {
      "claim": "配对 AnnexinV：HA3 −0.084（0/12, p=0.0005）、HA18 −0.073（p=0.0161）、SL3 −0.016（p=0.5693）、SL11 +0.004（p=0.8501）、SL24 +0.006（p=0.6221）、SL52 +0.154（11/0, p=0.0010）",
      "reference": "-0.084 p=0.0005; -0.073 p=0.0161; -0.016 p=0.5693; +0.004 p=0.8501; +0.006 p=0.6221; +0.154 p=0.0010",
      "recomputed": "-0.0839 p=0.000488 (0/12); -0.0725 p=0.016113 (2/10); -0.0156 p=0.569336 (5/7); +0.0039 p=0.850098 (6/6); +0.0064 p=0.622070 (7/5); +0.1536 p=0.000977 (11/0)",
      "status": "matched",
      "source": "pack/stages/2/public/data/JFJ_stage2.csv"
    },
    {
      "claim": "GSH 阶段均值 3.44±0.64 / 4.65±0.66 / 3.52±0.73；GSSG 0.336±0.123 / 0.359±0.075 / 0.480±0.144",
      "reference": "3.44/4.65/3.52; 0.336/0.359/0.480",
      "recomputed": "3.4442±0.6438, 4.6533±0.6564, 3.5157±0.7337; 0.3358±0.1226, 0.3588±0.0754, 0.4802±0.1443（n=12/24/47）",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "GSH/GSSG 逐受试者×日比值：pre 11.54（n=12）/ HA 13.62（n=24）/ SL 7.95（n=47）；逐日 SL52 5.93",
      "reference": "11.54 / 13.62 / 7.95；SL52 5.93",
      "recomputed": "11.541 (12), 13.623 (24), 7.947 (47)；SL52 5.934；pre12 8.613、pre15.5 14.469、HA3 12.060、HA18 15.185、SL3 8.395、SL11 8.158、SL24 9.132",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "膜指标阶段均值：EMA_f 79.86±6.43/69.14±2.90/73.27±8.89；FS 346.7±30.4/218.2±17.4/286.1±34.1；MBBR_f 36.20±3.69/37.22±5.29/35.31±3.24；Sphericity 1.118/1.120/1.118（SL n=36）；water 68.71/67.93/68.29（pre n=18）",
      "reference": "见左",
      "recomputed": "79.8579±6.4295, 69.1381±2.8962, 73.2727±8.8930; 346.6717±30.3617, 218.2363±17.4375, 286.0887±34.0557; 36.1964±3.6924, 37.2244±5.2861, 35.3094±3.2440; 1.1177/1.1199/1.1177; 68.7085/67.9265/68.2933（n=24/24/47，Sphericity SL=36，water pre=18）",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "配对 GSH：HA3 +1.31（10/0, p=0.0020）、HA18 +1.30（10/0, p=0.0020）、SL24 +0.46（8/1, p=0.0313）、SL52 −0.36（2/7, n=9, p=0.2031）",
      "reference": "+1.31 p=0.0020; +1.30 p=0.0020; +0.46 p=0.0313; -0.36 p=0.2031",
      "recomputed": "+1.314 p=0.001953 (10/0, n=10); +1.303 p=0.001953 (10/0); +0.462 p=0.031250 (8/1); -0.360 p=0.203125 (2/7, n=9)",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "配对 GSSG：SL11 +0.129（9/1, p=0.0195）、SL52 +0.167（8/1, n=9, p=0.0117）",
      "reference": "+0.129 p=0.0195; +0.167 p=0.0117",
      "recomputed": "+0.129 p=0.019531 (9/1, n=10); +0.1667 p=0.011719 (8/1, n=9)",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "配对 EMA_f：HA3 −9.20（0/12, p=0.0005）、HA18 −12.24（0/12, p=0.0005）、SL3 −6.60（1/11, p=0.0015）、SL52 −19.93（0/11, p=0.0010）",
      "reference": "-9.20 p=0.0005; -12.24 p=0.0005; -6.60 p=0.0015; -19.93 p=0.0010",
      "recomputed": "-9.1987 p=0.000488 (0/12); -12.2410 p=0.000488 (0/12); -6.5968 p=0.001465 (1/11); -19.9283 p=0.000977 (0/11, n=11)",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "配对 FS：HA3 −141.58（0/12, p=0.0005）、SL3 −96.37（0/12, p=0.0005）、SL11 −34.39（4/8, p=0.0269）、SL52 −63.23（0/11, p=0.0010）",
      "reference": "-141.58 p=0.0005; -96.37 p=0.0005; -34.39 p=0.0269; -63.23 p=0.0010",
      "recomputed": "-141.5836 p=0.000488 (0/12); -96.3700 p=0.000488 (0/12); -34.3853 p=0.026855 (4/8); -63.2291 p=0.000977 (0/11)",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "配对 MBBR_f：HA3 +5.31（12/0, p=0.0005）、HA18 −3.26（2/10, p=0.0034）；water：HA18 −1.18（p=0.0049）、SL52 −1.28（p=0.0068）",
      "reference": "+5.31 p=0.0005; -3.26 p=0.0034; -1.18 p=0.0049; -1.28 p=0.0068",
      "recomputed": "+5.3111 p=0.000488 (12/0); -3.2550 p=0.003418 (2/10); -1.1768 p=0.004883 (2/10); -1.2822 p=0.006836 (2/9, n=11)",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "Sphericity 各时点 |mean change| ≤ 0.005、p 均 > 0.2、SL52 无数据（n=0）",
      "reference": "|mean|≤0.005, p>0.2, SL52 空",
      "recomputed": "HA3 0.0037 p=0.2334; HA18 0.0007 p=1.0; SL3 −0.0027 p=0.4238; SL11 +0.004976 p=0.2334; SL24 −0.0024 p=0.3804; SL52 无配对（n=0）",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "阶段1/2/3 文件列数 9/12/20、共享列取值一致、无重复受试者-日",
      "reference": "9/12/20；值未修改",
      "recomputed": "9/12/20；Hb/Hctc 三文件逐一相等；Reticount/CD71/AnnexinV 两文件相等；重复受试者-日=0",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "source_data/JFJ_data.xlsx SHA-256 = 8b415653111e895022cddc4c1798ef7128c03f39bd60d538f8e58efbd434e1ea",
      "reference": "8b4156...e1ea",
      "recomputed": "无法重算（原文件未随题包分发）",
      "status": "unchecked",
      "source": "pack/provenance.md"
    },
    {
      "claim": "数据许可 CC-BY-4.0（来自 zenodo_record.json 的 metadata.license.id）",
      "reference": "CC-BY-4.0",
      "recomputed": "无法在题包内重算（zenodo_record.json 未分发）；需外部核验 Zenodo 5832507",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "验证只基于题包内三份 CSV（95 行 AVG 行），无法访问 Zenodo 原始 xlsx 或论文正文：y(1) 校验和与许可字段、y(2) 论文「absence of neocytolysis」的原始论证、以及 y(3) 非 AVG 技术重复行是否与 AVG 均值自洽均未独立核验。Wilcoxon 精确检验采用全枚举与中位秩处理并列值，未与 scipy 交叉比对，但结果与参考答案给出的 4 位小数 p 全部一致。审计不重跑参考答案所指的分析代码（题包不含），只重算数值与结构断言。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-5e98ca188cbbfb08339e7f2d3e6bc26e05ca0dfd340c8db0b60ac3fe832e5275`
- 科研协作设计专家：`local-7581b96a2f26eff158940e976784c16ac91573de7f707b3f14170cc6fda32108`
- 证据审计专家：`local-09f22424b870cb28fd805cfa1adb91a3fcce5f2f80158d3c15dabd0a8d2510f0`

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
