# 题包评审报告：altitude_neocytolysis_erythropoiesis / 20261231-2217-altitude_neocytolysis_erythropoiesis-r1

- 轮次：r1 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:19:18+08:00 · 完成：2026-12-31T22:19:18+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | pass | 题包科学问题真实可证伪、量纲与条件基本完整、参考答案全部关键数值可复算且外推克制，仅有单位标注、公开 README 结果泄露、多重比较与溶血直接指标缺失等小问题。 |
| 科研协作设计专家 | 96.25 | pass | 三阶段从描述时间轨迹，到用竞争预测判别机制，再到整合氧化和膜证据并给出证据边界，递进自然，新证据确实会改写结论方向，验收数值可复算且与参考答案一致，可在有限轮次内完成；唯一需要注意的是公开数据 README 提前透露了部分判别性结论，以及验收口径缺少数值容差规则。 |
| 证据审计专家 | 88.75 | pass | 参考答案的全部关键数字（200 余检查点，含 66 组配对 Wilcoxon p、阶段/逐日均值、n 与缺失模式、GSH/GSSG 比值）均可由公开 CSV 用独立脚本精确复现，引用与来源许可清晰、局限说明诚实；仅存在 GSH_TOT 数值缺失、tie 口径未明写、校验和不可在包内验证、人口学列描述不一致等轻微问题。 |

- **总分：88.75 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 核心问题设问真实、可证伪且符合领域知识：高原 19 天后 Hb 回落是 neocytolysis（新生红细胞 cohort 被选择性破坏）还是红细胞生成受抑 + 正常衰老清除，二者预测方向相反（生成标志 Reticount/CD71 vs 破坏标志 AnnexinV、氧化/膜指标），题包也明确承认表格数据无法独立复现论文的同位素 cohort 标记证据，未夸大。有一处简化：把「AnnexinV 在 Hb 下降窗口不升高」当作 neocytolysis 的主要否定条件，但 PS 外翻只是 neocytolysis 的一种替代标志而非必要条件，全血非分群 AnnexinV 对少量新生 cohort 的选择性破坏也可能不敏感；参考答案未点明这一检验效度限制（仅提到缺 cohort 标记）。 | pack/task.md#核心竞争机制; pack/stages/2/goal.md 第3-4条; pack/private/reference.md#阶段2 机制对照/证据边界 |
| 量纲、单位与条件 | 25 | 3 | 主要量纲正确：Hb 为 ABL 浓度 g/L（并注明非 total Hb mass）、Hctc 为 %、GSH/GSSG/GSH_TOT 为 µmol/g Hb、water 为 %、海拔 3450 m/19 天/采血 studyday 说明完整；缺失与配对 n 口径写清。小问题：(1) stage3 README 把 Sphericity 标为 AU，但数值约 1.10–1.15、为无量纲球形度指数（数据可核），单位标注不当；(2) MBBR_f/EMA_f/FS 在 stage3 README 仅写 AU，未说明是否为 normalized to control（stage2 README 才有该口径）；(3) 数据中所有 pre 行 `day2` 均为 d-60，与 studyday=pre12–pre15.5 的时间含义矛盾，README 未提示该列不能用于时间映射。 | pack/stages/3/public/data/README.md#列说明; pack/stages/1/public/data/JFJ_stage1.csv 第2-25行(day2=d-60); pack/stages/1/public/data/README.md#列说明 |
| 对照与可比性 | 25 | 3 | 对照设计交代清楚且可复算：交错 pre 采样（每受试者 1–2 个 pre 日、Hb 仅 pre12/pre15.5、Reticount/CD71/AnnexinV 仅 pre12/pre13、Sphericity/EMA 仅 pre12/pre13、water 无 pre15.5），故按受试者自算 pre 基线做配对，配对 n=9–12 并逐项列出；局限也列了（n=12/仅男性/单次暴露/技术重复非生物学重复/block 缺失/Hb 为浓度）。不足：(1) 未做多重比较说明——约 5 个标志物 × 6 个时点的独立 Wilcoxon，参考答案却把 p=0.0425（SL11 CD71）、p=0.0313（SL24 GSH）等单点 p 当「显著」；(2) 对照组只有一个基线，没有海平面 stay-at-home 对照，无法控制季节/重复采血/分析批次的系统漂移；(3) 用于否证破坏端的指标是未分群全血 AnnexinV，缺少分群/年轻红细胞对照，判读敏感度受限。 | pack/private/reference.md#数据结构锚点/阶段3 配对变化; pack/stages/2/public/data/README.md#缺失与口径; pack/stages/3/public/data/README.md#缺失与口径 |
| 数据与结论一致性 | 25 | 4 | 参考答案数值经独立复算与 CSV 一致：Hb pre 157.79（12 行值/10 人，1893.5/12）、HA3 169.62、HA18 175.25、SL3 163.54、SL 160.30（7534/47）；GSH pre 3.44、GSSG pre 0.336、GSH/GSSG pre 11.54（逐受试者先算比值再平均）、HA3 12.06、pre15.5 14.47；EMA_f pre 79.86（1916.589/24）、SL52 59.95；FS pre 346.7；AnnexinV SL 0.235、SL52 0.35；Sphericity SL24/SL11 平均变化 −0.0024/+0.00498 落在其「/Δ/≤0.005」陈述内；p 值与精确 Wilcoxon 一致（n=12 全同号 0.0005、n=10 全同号 0.0020、n=11 全同号 0.0010、n=9 8/1 0.0117）。结论也克制：只得出「更符合生成减少 + 正常清除、未见返回早期破坏标志」，明确否认可单凭本表证明「无 neocytolysis」。仅缺多重比较与溶血直接指标（haptoglobin/LDH/胆红素/CO）的说明，不影响数值可靠性。 | pack/stages/1/public/data/JFJ_stage1.csv; pack/stages/3/public/data/JFJ_stage3.csv; pack/private/reference.md#阶段3 关键结论/整合判断; pack/acceptance.md#阶段1-3必达数值 |

关键问题：
- [minor] stage3 公开 README 把 Sphericity 标为 AU，实际为无量纲球形度指数（值 ~1.10–1.15）；同表 MBBR_f/EMA_f/FS 未写明是否 normalized to control。（证据：pack/stages/3/public/data/README.md 列说明；JFJ_stage3.csv Sphericity 列取值 1.094–1.157；建议：Sphericity 单位改为「无量纲（指数）」；MBBR_f/EMA_f/FS 注明测量口径（如 normalized to control / 均值通道值）。）
- [minor] 阶段 2 公开数据 README 直接写明了 AnnexinV 的结果方向（「高原期低于基线，返回后早期接近基线，SL52 明显升高」），这是阶段 2 的核心判别结果，提前泄露给解题者。（证据：pack/stages/2/public/data/README.md 第18行；建议：改为中性的数据口径说明（「AnnexinV 在 pre14/pre15.5 缺失，仅 pre12/pre13 有基线值」），结果描述移出公开文件。）
- [minor] 同一受试者多项指标×6 个时点的独立 Wilcoxon 检验未做多重比较说明，参考答案把个别边缘 p（SL11 CD71 p=0.0425、SL24 GSH p=0.0313）当作显著证据。（证据：pack/private/reference.md 阶段2/阶段3 配对变化列表；建议：在复算口径与结论处注明为未校正 p，并说明边缘显著项只作方向性证据或加 FDR 校正。）
- [minor] 「生成减少 + 正常衰老清除」只能由「破坏标志不升 + 生成标志下降」间接推出，题包未指出缺少直接溶血/清除指标（haptoglobin、LDH、间接胆红素、CO/总 Hb mass），也没有非暴露同期对照，故「正常清除」侧不可独立检验。（证据：pack/private/reference.md 证据边界与其他局限；JFJ_stage3.csv 列集合；建议：在阶段 3 证据边界补充：需溶血直接指标与总 Hb mass/CO 才能区分选择性溶血与正常清除，并说明无 stay-at-home 对照。）
- [minor] 所有 pre 行的 `day2` 列均为 d-60，与 studyday（pre12/pre13/pre14/pre15.5）的时间含义不相容，容易被误用作时间轴。（证据：pack/stages/1/public/data/JFJ_stage1.csv 第2-25行；pack/stages/1/public/data/README.md 第12行；建议：README 注明 day2 仅为源数据的采样批次标签，时间分析一律使用 studyday。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段分别对应三类不同的科研问题：阶段 1 是纯描述，重建 Hb 和 Hctc 的时间轨迹与基线；阶段 2 是竞争预测的判别性检验，比较生成端 Reticount、CD71 与破坏端 AnnexinV 在时间上是否吻合；阶段 3 引入氧化平衡与膜指标并对结论做整合，同时给出“本表能证明什么”的证据边界。统计方法（阶段和逐日均值、个体 pre 基线的配对 Wilcoxon 检验）确实沿袭，但对同一批受试者做同一种统计本来就该如此，不等于把同一个问题只换参数重复三遍；三阶段要求的研究判断层级清晰上升。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新证据会实质性改变研究结论：阶段 1 只能得出“Hb 时间过程无法区分两种机制”，并自然引出对生成端和破坏端标志物的需求；阶段 2 显示生成标志在返回后下降，而 AnnexinV 在 Hb 下降最快的窗口（SL3–SL11）并未同步升高，推翻了“返回早期新生 cohort 选择性破坏”的预测，迫使研究者转向氧化与膜指标；阶段 3 又出现 SL52 AnnexinV 全员升高、GSH/GSSG 比值降至 7.95（SL52 为 5.93）、EMA_f 在 SL52 再降的数据，使结论从“不存在破坏”修正为“更符合生成减少加正常衰老清除，但本表无法独立证明无 neocytolysis”。每一轮新数据都让研究者有理由追问、纠偏。 | pack/stages/2/goal.md; pack/stages/2/public/data/README.md; pack/stages/3/goal.md; pack/acceptance.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 数据规模很小（95 行 × 9/12/20 列、12 名受试者、10 个采样日），全部计算都基于纯 CSV 离线完成，不需要外部服务；配对检验的样本量 n≤12，可以精确枚举，参考口径已明确为双侧精确 Wilcoxon 符号秩检验；每个阶段的数据文件都齐全，任务还会给出明确的产物路径（evidence/ CSVs、analysis.py、报告小节）。阶段 3 需要对 9 个以上指标各做 6 个时点的配对检验，但它属于脚本工作量，不构成可行性障碍；把各阶段的产物按 `evidence/` 目录组织，可以在有限轮次内完成。 | pack/stages/1/goal.md; pack/stages/3/goal.md; pack/provenance.md; pack/stages/1/public/data/README.md |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎全部可以核对：结构产物（报告覆盖三阶段、可复现代码、至少 3 张证据 CSV、阶段隔离要求——阶段 1 不得提前使用网织红等列）、阶段均值与逐日均值的具体数值、每个时点的配对变化与 p 值、L/R 人数符号（如 AnnexinV HA3 0/12、SL52 11/0）、机制对照结论与证据边界清单（n=12、仅男性、单次暴露、交错 pre 导致 n=9–12、Hb 为浓度非总质量、渗透指标无 pre 基线）。它还与 reference 中的数值逐一核对，未发现矛盾。唯一小瑕疵是没有规定 p≈ 值的容差和舍入规则，容易让“复算一致”出现边界争议。 | pack/acceptance.md; pack/private/reference.md; pack/provenance.md |
| 题目区分度 | 15 | 3 | 本题的内容辨识度较高：用公开的人体高海拔生理队列，判断两种相互竞争的红细胞机制；交错 pre 采样形成不同样本量的配对基线这一设计陷阱（Hb、GSH 为 n=10，Reticount 等为 n=12，SL52 缺 03IS 后为 n=11 或 n=9）；还有“不能从本表证明无 neocytolysis”的证据边界要求。这些特征使它明显区别于一般的数值审计题。但阶段产物结构（阶段和逐日均值加配对 Wilcoxon 加证据 CSV 加 p 值清单）与同类统计分析型题包共享套版，而且本工作区只有 pack/，无法比对同批其他题包，因此区分度只能根据题包自身的内容判断，不能给出满分。 | pack/task.md; pack/provenance.md; pack/acceptance.md; pack/stages/1/public/data/README.md |

关键问题：
- [minor] 阶段 2 公开数据 README 提前概括了关键判别性结果（“AnnexinV 在高原期低于基线，返回后早期接近基线，SL52 明显升高”），这会削弱研究者亲自做时间顺序与配对检验的动因；阶段 3 README 也预先列出了缺失模式。（证据：pack/stages/2/public/data/README.md（“AnnexinV 在高原期低于基线，返回后早期接近基线，SL52 明显升高”）、pack/stages/3/public/data/README.md（缺失与口径）；建议：公开 README 只保留口径、单位、缺失说明和列定义，删去结论性方向描述，把机制判断留给研究者在报告里给出。）
- [minor] 验收条件未定义数值容差与舍入规则，p 值一律写作“p≈x”，多指标多位小数时复算一致性可能产生争议。（证据：pack/acceptance.md 第 17、25、32 条使用 p≈0.0098 / p≈0.0771 / p≈0.0195 等写法，无容差说明；建议：补充一句判定规则，例如“均值差容差 0.01、p 值容差 0.001（或按小数位四舍五入一致），Wilcoxon 用双侧精确符号秩、无 tie”。）
- [minor] 验收条件对阶段 3 写着“Sphericity 变化很小且 SL52 缺失（n=0）”，但“n=0”指的是没有 SL52 配对，未说明 pre 基线的有效样本数为 12，容易被误读为 Sphericity 完全没有数据。（证据：pack/acceptance.md 第 35 条；pack/stages/3/public/data/README.md（Sphericity 在 pre14/pre15.5 与 SL52 缺失）；pack/private/reference.md（Sphericity pre 1.118±0.015 n=12）；建议：改为“Sphericity 各时点配对变化 |mean|≤0.005 且 p>0.2，SL52 无观测（配对 n=0）；pre/HA 有效 n=12”。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用纯标准库脚本从三个公开 CSV 独立重算了 12 个指标的阶段均值/SD/n、9 个指标的逐日均值、66 条配对变化（均值、正/负人数、双侧精确 Wilcoxon p）与 GSH/GSSG 比值，共 200 余个检查点全部与参考答案一致（0 mismatch）；行数、受试者数、各 studyday 计数、缺失模式也复算一致。 | audit/verify_reference.py; audit/verify_output.txt; pack/stages/1/public/data/JFJ_stage1.csv; pack/stages/2/public/data/JFJ_stage2.csv; pack/stages/3/public/data/JFJ_stage3.csv |
| 引用可追溯 | 25 | 3 | 每个数字都能定位到具体的 CSV 文件、AVG 行、studyday 与配对人数（含 SL52 缺 03IS、交错 pre 导致 n=9–12 的说明），引用可追溯；但未给出行号/样本 ID 级引用，Wilcoxon 的有 tie 处理口径（平均秩 vs 忽略 tie）未明写，且验收明确要求的 GSH_TOT 没有给出任何参考数值（可由 CSV 复算：pre 3.78±0.70、HA 5.01±0.65、SL 4.00±0.76，n=12/24/47）。 | pack/private/reference.md; pack/acceptance.md; audit/verify_output.txt; audit/check_gshtot.py |
| 数据完整性 | 20 | 3 | 95 行均为 AVG 行、无重复 ID、无重复受试者×采样日，三阶段共有列取值完全一致；缺失为成块缺失且说明与实际相符（Hb/GSH/GSSG/GSH_TOT 仅 pre12/pre15.5；Reticount/CD71/AnnexinV 仅 pre12/pre13；Sphericity 无 SL52；water 无 pre15.5），单位在参考与 README 中明确。小瑕疵：README 把 Age/Height/Weight 标为『入组时』但在同一受试者不同 studyday 取值不同（04JD、09NW、11RD）且约半数行为空；『3 个技术重复求平均』在题包内无法验证（仅 AVG 行）。 | pack/stages/1/public/data/README.md; pack/stages/3/public/data/JFJ_stage3.csv; audit/check_integrity.py; audit/check_demo.py |
| 来源与许可 | 15 | 4 | provenance.md 给出论文 DOI 10.1111/apha.13647（含卷期页 e13647）、Zenodo record 5832507 及 DOI 10.5281/zenodo.5832507、发布日期、CC-BY-4.0 及许可取值来源字段（metadata.license.id）、论文-数据绑定证据（isPartOf/描述一致）与原始文件 SHA-256；公开 README 含来源、DOI 与许可，满足 CC-BY 署名要求。局限：SHA-256 与 license 字段本身因 source_data 未随题包分发而无法在审计环境核验（已在 limitations 记录）。 | pack/provenance.md; pack/stages/1/public/data/README.md; pack/task.md |
| 不确定性与局限 | 10 | 4 | 明确写出论文结论为 absence of neocytolysis 但本表只能给群体标志物证据，且反复声明不能单凭本表证明『无 neocytolysis』，需同位素 cohort 标记/动力学建模；局限清单覆盖 n=12、仅男性、单次 19 天暴露、单中心、技术重复非生物学重复、交错 pre 导致 n=9–12、成块缺失、Hb 为浓度非 total haemoglobin mass、渗透/变形指标无 pre 基线等；对 AnnexinV 在 SL52 升高的替代解释也主动提出。 | pack/private/reference.md |

关键问题：
- [minor] 参考答案未给出 GSH_TOT 的任何数值，而阶段 3 验收与 goal 明确要求纳入 GSH_TOT 分析（证据：pack/private/reference.md 阶段 3 仅有 GSH/GSSG/GSH/GSSG 比值；audit/check_gshtot.py 复算 pre 3.781±0.698 (n=12)、HA 5.012±0.647 (n=24)、SL 3.996±0.755 (n=47)；建议：在阶段 3 补一行 GSH_TOT 阶段均值（逐次：pre12 4.18、pre15.5 3.39、HA3 5.04、HA18 4.98、SL3 3.85、SL11 4.28、SL24 4.30、SL52 3.53），并注明其仅 pre12/pre15.5 有值、配对 n=10（SL52 n=9））
- [minor] Wilcoxon p 值的 tie 处理口径未明写，参考只说『无 tie 时与 scipy 一致』（证据：audit/verify_reference.py 默认（平均秩、双侧 2^n 全枚举）0 mismatch；改用忽略 tie 的 1..n 秩约定则有 7 个 p 值不符（如 Hb SL3 0.1602 vs 0.1523）。实际存在 tie（Hb HA3 差异含重复 17.0）；建议：在 reference.md/provenance.md 的复算口径中写明：tie 用平均秩、零差值剔除、双侧 p=2^n 符号全枚举）
- [minor] provenance 中的校验和、CC-BY-4.0 取值来源与技术重复求平均在题包内不可验证（证据：pack/provenance.md 引用 source_data/JFJ_data.xlsx 与 zenodo_record.json 的 SHA-256 及 metadata.license.id，但 pack/ 下只有 3 个 CSV；建议：若审计角色需要独立核验，随题包附带 source_data/ 或 build 期校验日志；否则在 provenance 中注明这些字段为可追溯但不随题包分发）
- [minor] 公开 README 把 Age/Height/Weight 描述为『入组时』，但同一受试者跨 studyday 取值有差异且约半数行为空（证据：audit/check_demo.py：04JD Weight {76.0:3, '':4, 78.0:1}、09NW Weight {86.0:3, '':4, 92.0:1}、11RD Height {189.0:3, '':4, 190.0:1}；建议：README 改为『采样时记录/部分行缺失』，或在题包构建时继承该列或明确说明这些列不用于分析）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "95 行 AVG 行、12 名受试者（01AN–12SR）、10 个 studyday；pre 各 6 人、HA/SL3–SL24 各 12 人、SL52 11 人缺 03IS",
      "reference": "95/12/10；6/6/6/6；12×5；11 缺 03IS",
      "recomputed": "95/12/10；6/6/6/6；12×5；11 缺 03IS（ID 集合三阶段一致，无重复）",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "Hb 阶段均值 pre 157.79±6.08 (n=12)、HA 172.44±7.44 (n=24)、SL 160.30±5.84 (n=47)",
      "reference": "157.79±6.08 / 172.44±7.44 / 160.30±5.84",
      "recomputed": "157.7917±6.0807 / 172.4375±7.4415 / 160.2979±5.8381，n 相符",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "Hctc 阶段均值 pre 48.51±1.98 (n=24)、HA 52.72±2.16 (n=24)、SL 49.17±1.71 (n=47)",
      "reference": "48.51±1.98 / 52.72±2.16 / 49.17±1.71",
      "recomputed": "48.5125±1.9848 / 52.7160±2.1604 / 49.1745±1.7102",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "Hb 逐日均值 HA3 169.62、HA18 175.25、SL3 163.54、SL11 159.54、SL24 160.29、SL52 157.59；Hctc/Hb 其余逐日值",
      "reference": "见 reference.md 阶段 1",
      "recomputed": "169.62/175.25/163.54/159.54/160.29/157.59 等全部匹配",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "配对 Hb（n=10，SL52 n=9）与 Hctc（n=12，SL52 n=11）的变化、正/负人数与 p",
      "reference": "HA3 +12.30 (8/2, p=0.0098) … SL52 +1.00 (5/4, p=0.7148)；Hctc HA3 +3.34 (11/1, p=0.0010) …",
      "recomputed": "全部 12 组均值、正负计数、p 值在平均秩双侧精确枚举下逐一匹配",
      "status": "matched",
      "source": "pack/stages/1/public/data/JFJ_stage1.csv"
    },
    {
      "claim": "Reticount/CD71/AnnexinV 阶段与逐日均值及 18 组配对检验",
      "reference": "pre 1.99/0.139/0.201 等；HA18 +0.61 p=0.0015；CD71 SL11 −0.022 p=0.0425；AnnexinV SL52 +0.154 (11/0) p=0.0010",
      "recomputed": "全部阶段均值、逐日均值与 18 组配对结果匹配",
      "status": "matched",
      "source": "pack/stages/2/public/data/JFJ_stage2.csv"
    },
    {
      "claim": "GSH/GSSG 比值逐受试者×日计算后平均：pre 11.54、HA 13.62、SL 7.95；SL52 逐日 5.93 等",
      "reference": "11.54/13.62/7.95；逐日 8.61/14.47/12.06/15.19/8.40/8.16/9.13/5.93",
      "recomputed": "11.5413/13.6229/7.9468；逐日 8.6134/14.4692/12.0605/15.1853/8.3955/8.1576/9.1320/5.9343",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "GSH/GSSG/MBBR_f/EMA_f/FS/water 阶段与逐日均值、以及 30 余组配对检验",
      "reference": "见 reference.md 阶段 3（如 EMA_f pre 79.86/HA 69.14/SL 73.27；FS HA3 −141.58 p=0.0005）",
      "recomputed": "全部匹配；FS 阶段均值 346.6717/218.2363/286.0887 按 1 位小数与参考 346.7/218.2/286.1 一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "Sphericity 各时点 |mean change| ≤0.005、p 均 >0.2、SL52 无数据（n=0）",
      "reference": "≤0.005，p>0.2，SL52 n=0",
      "recomputed": "HA3/HA18/SL3/SL11/SL24 变化 −0.0027/0.0007/0.00498/−0.00236，p=1.0/0.4238/0.2334/0.3804（HA3 未列于参考配对表）；SL52 无值",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "water HA18 −1.18 (2/10, p=0.0049)、SL52 −1.28 (2/9, p=0.0068)，其余不显著",
      "reference": "HA18 −1.18 p=0.0049；SL52 −1.28 p=0.0068",
      "recomputed": "HA18 −1.177 (p=0.0049)、SL52 −1.282 (p=0.0068)；HA3/SL3/SL11/SL24 p=0.6221/0.1763/0.1514/0.791",
      "status": "matched",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "GSH_TOT 纳入阶段 3 分析（验收要求）",
      "reference": "参考未给出数值",
      "recomputed": "pre 3.781±0.698 (n=12)、HA 5.012±0.647 (n=24)、SL 3.996±0.755 (n=47)",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/JFJ_stage3.csv"
    },
    {
      "claim": "source_data/JFJ_data.xlsx SHA-256 8b41565…、zenodo_record.json 许可字段 CC-BY-4.0",
      "reference": "provenance.md 列出校验和与许可来源字段",
      "recomputed": "pack/ 内无 source_data/，无法核验文件哈希；许可仅能读到 README/provenance 的文字声明",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_integrity.py",
    "audit/check_demo.py",
    "audit/check_gshtot.py",
    "audit/check_ties.py"
  ],
  "limitations": "审计环境无 scipy，精确 Wilcoxon 用 2^n 符号枚举自行实现，已验证平均秩口径与参考答案 66 组 p 值完全一致；无法核验原始 xlsx 哈希、许可字段原值和『3 个技术重复求平均』（source_data 未随题包分发）；未评估参考答案报告文字以外的产物（题包只含 reference.md 与 CSV）；比值与均值采用简单算术平均，未做任何加权或基线协变量调整，与 provenance 口径一致。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-15d0ec0bcc9ad889b30329bafe06ce616c071db5198e09c971dfe75dee344e79`
- 科研协作设计专家：`local-3bc3e6c881273290a3d58527e4870c7cc1bf6574d5fca806df0c2f0c72dde305`
- 证据审计专家：`local-4377341ad1d61aef544f50a7841df916b62993ef61f97ab545a7de738de02715`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
