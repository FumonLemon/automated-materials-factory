# 题包评审报告：merocyanine_dimer_three_path / 20261231-2231-merocyanine_dimer_three_path-r2

- 轮次：r2 · 状态：`error` · 决定：`ERROR`
- Rubric：1.0 · 创建：2026-12-31T22:33:24+08:00 · 完成：2026-12-31T22:33:24+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 评审错误

- domain_expert: domain_expert failed after 2 attempt(s): role mismatch: expected domain_expert, got None

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | - | - |  |
| 科研协作设计专家 | - | pass | 三阶段递进清晰、每阶段新数据都带能推翻前结论的真实发现（313 K 标注异常、实际 c0 偏移、高 c0 档 ΔH 失效、负溶剂化显色致物种谱不可迁移），交付物可检查且数据/公式齐备；仅验收文本中一处 c0 偏差幅度数值与实际不符、以及阶段 3 标定基准口径需写明，属可小改的数值口径问题。 |
| 证据审计专家 | - | pass | 从公开 CSV 独立重算复现了参考答案几乎全部关键数值、行数、趋势与条件判定（仅溶剂 K_app 端点因 c0 口径有约 17% 轻微不自洽），引用可追溯、数据完整、来源许可明确、不确定性与局限披露充分。 |

- **总分：None / 100**（三角色等权平均，最低角色 None）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是明确的递进而非换参数重复：阶段 1 在 293 K 单温度上建立二态分解流程、识别可靠窗口与失效端，并要求给出两个竞争假设；阶段 2 引入 288/313/333 K 而把问题从“K 是多少”升级为“K(T) 的 van't Hoff 能否区分 H1/H2”，并引入标注审计任务；阶段 3 引入固定浓度温度序列与溶剂组成序列，把问题从“方法内可靠性”推进到“路径间可比性与可迁移性”，最终综合判定哪些路径可定量。每阶段的方法、判据和结论层级都在变化。 | pack/stages/1/goal.md 第 12–13 行（可靠窗口 + H1/H2 竞争假设及阶段 2 判别预测）; pack/stages/2/goal.md 第 11–15 行（c0 标注审计、K(T)/van't Hoff、阶段 3 交叉检验预测）; pack/stages/3/goal.md 第 11–14 行（标定实际 c0、三档浓度 ΔH 对比、跨溶剂物种谱检验、综合判定）; pack/task.md 第 7–9 行 |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增数据都具备“能推翻或修正上一阶段结论”的作用，且题包把这种反转设计成可发现的真实发现而非人为提示：阶段 2 的 313 K 标注异常（conc_313K.csv 中 5.96e-4 的谱比值 1.961 夹在 2.00e-4 与 1.94e-5 之间）迫使解题方显式修正/剔除，333 K 极低 c0 噪声点迫使收敛有效窗口；阶段 3 的温度序列表内无 c0 行，标定出实际 c0 比名义高约 21–27%，并出现 2e-5 M 档 ΔH 从 −43 漂到 −52、2e-4 M 档完全失效（K~10⁶–10⁷、ΔH 无意义）的负结果，直接改写“浓度法可靠窗口”的范围；溶剂序列则因负溶剂化显色（M 峰 570→549 nm）证伪“物种谱可跨溶剂迁移”，K_app 从 ~10⁵ 崩到 ~5×10²。这些都是会让研究者追问与改假设的证据。 | pack/stages/2/public/data/conc_313K.csv（DS I 序列 0.000611/0.0002/0.000596/1.94e-05，标注离群）; pack/acceptance.md 第 16、19 行（313 K 10 倍笔误修正与 333 K 噪声点）; pack/stages/3/goal.md 第 11–13 行（无 c0 行、需插值、跨溶剂套用失败）; pack/private/reference.md 第 69–71 行（三档 ΔH：−44.7/−43.0/−43.1 → −53.3/−51.5/−52.2 → −115.5/−96.6/−101.0） |
| 可交互完成性 | 20 | 4 | 所有任务都可用公开 CSV 在有限轮次内完成：数据为规整长表（26k–39k 行/文件，字段 data_set,c0_M/temp_K/f_CH2Cl2,wavelength_nm,epsilon_M-1cm-1），模型与公式在阶段 1 goal 中直接给出（ε_app=(1−2x)ε_M+xε_D，K=x/[c0(1−2x)²]，拟合窗 450–600 nm），阶段 2/3 只是换物种谱/增加插值，一个分析脚本即可覆盖；跨溶剂与标定处也给了可执行路径（比值匹配、T 向插值）。唯一负担是验收清单很长，但都落在同一批脚本输出上，不需额外数据或外部工具。 | pack/stages/1/goal.md 第 4–5、11 行（数据列结构、模型公式与拟合窗口）; pack/stages/1/public/data/data_contract.md 第 7–16 行; pack/stages/3/public/data/data_contract.md 第 7–11、24 行（插值与无 c0 行的处理指引）; pack/acceptance.md 第 3 行（交付物为 report.md + evidence 表 + 可复现代码） |
| 验收条件可检查性 | 20 | 3 | 验收条件总体高度可检查：逐条对应具体文件、结构计数（24 谱×1101 点、501 点 Global Fit）、带容差的具体数值（λmax、比值 ±5%、等吸收点 ±1 nm、CV ±0.01、K ±15%、ΔH ±2 kJ/mol、r ±0.02）、明确的证据表字段、假设/判据/局限清单与“不得做”的负面约束。扣分点：一是阶段 1 第 7 行称 3 个 Data Set 的 c0 “整体差约 10–17%”，与公开 CSV 实测不符（DS I 1.97e-6、DS III 2.25e-6、DS II 2.52e-6，DS II 相对 DS I 约 +28%），会把正确报告判成不合；二是若解题方未按 DS II 基准标定（比值匹配虽唯一指向 DS II，但题面未明说），阶段 3 的 K(293) ±15% 及名义/标定敏感性口径容易误判；此外 ΔS ±10 的容差与 K 标准态约定强绑定，需报告口径完全一致。 | pack/acceptance.md 第 7 行（c0 差 10–17%）; pack/stages/1/public/data/conc_293K.csv（各 DS 的 c0：1.97e-6 / 2.52e-6 / 2.25e-6）; pack/acceptance.md 第 24 行（按 DS II 标定 2.52e-6 等，±10%）; pack/acceptance.md 第 18 行（ΔS −39…−49，±10） |
| 题目区分度 | 15 | 4 | 并非“换参数再拟一遍”：题目内核是对同一热力学量的三种获取路径做可靠性仲裁，含三类只有在真实数据里才出现的检验点——源数据标注自相矛盾（313 K 一个 10 倍笔误）、表内缺 c0 需靠谱形反标定、物种谱因负溶剂化显色不可跨溶剂迁移。答案不是单一常数而是“哪些窗口可定量/哪些只能定性”的判定，并强制给出可证伪预测与后续实验，与常规单值拟合或单一机理推导题区分度高。 | pack/task.md 第 1–9 行; pack/provenance.md 第 38–39 行（标注不自洽、温度表无 c0 行由源数据保留）; pack/private/reference.md 第 5、83–88 行（三路综合判定与可推翻结论的观测）; pack/stages/3/public/data/data_contract.md 第 23 行（无逐溶剂物种谱） |

关键问题：
- [minor] acceptance.md 阶段 1 称 3 个 Data Set 的 c0 “整体差约 10–17%”，与公开 CSV 实际数值不符：293 K 下 DS I 1.97e-6、DS III 2.25e-6、DS II 2.52e-6，DS II 相对 DS I 约 +28%，DS III 相对 DS I 约 +14%。按验收文本判定会误伤如实报告 14–28% 的正确答案。（证据：pack/acceptance.md 第 7 行；pack/stages/1/public/data/conc_293K.csv（DS I 1.97e-6 / DS II 2.52e-6 / DS III 2.25e-6）；建议：把描述改为“各 Data Set 为独立配制，c0 相对偏移约 10–28%（DS I→III ≈ +14%，DS I→II ≈ +28%）”，或直接去掉幅度要求、只要求报告实际偏差。）
- [minor] 阶段 3 的 c0 标定基准在验收中以 DS II 唯一数值口径（2.52e-6/2.53e-5/2.43e-4，±10%）绑定，但公开题面只说“找出最匹配的浓度点”，未说明匹配应落在 DS II；虽然比值匹配（温度表 293 K 比值 0.5897 vs DS II 0.5866、DS III 0.5307、DS I 0.480）实际唯一指向 DS II，若解题方改用其他基准并如实报告 20–25% 敏感性，会与 ±10% 容差冲突。（证据：pack/acceptance.md 第 24 行；pack/stages/3/goal.md 第 11 行；pack/stages/3/public/data/temp_dep_2e-6M.csv（DS II 293.15 K 比值 0.5897）；建议：在验收中显式写明“以 ε491.5/ε570 比值匹配为准，最接近 DS II 的 2.52e-6 M（或等价说明匹配唯一性）”，或允许任何基准但要求报告基准并给出 K/ΔS 的整体偏移量。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本从公开 CSV 重算后，参考答案几乎全部关键数值逐位吻合：阶段 1 行数（26424/501/1101 点）、Global Fit 峰位（M 570.0 nm ε=1.368e5；D 491.5 nm ε=1.379e5）、DS I/II/III 比值 0.1085→9.653/0.1185→10.502/0.1113→9.825、等吸收点 CV（0.0175/0.0187/0.0307）、16 个逐谱 K 值全部复现（如 DS I 1.97e-6 M: x=0.1692, K=1.963e5；DS II 0.000243: x=0.4945, K=1.654e7；0.000625/0.000728/0.000682 端 x=0.514/0.518/0.515>0.5 判无效）；阶段 2 四温度 K（288: 2.617/2.769/2.582e5；293: 1.963/2.122/2.067e5；313: 6.446/6.876/7.147e4；333: 2.153/2.391/2.556e4）、van't Hoff（slope 5310/5234/4955 K，ΔH −44.15/−43.52/−41.20 kJ/mol，ΔS −49.4/−46.7/−39.1 J/molK）、313 K 异常点（ratio 1.9613，x=0.3736，K=9810 与修正 9.81e4，邻点 3.553/1.020）、333 K 噪声点（x=0.00161，K=8595）全部复现；阶段 3 标定比值（0.5866/2.3401/6.895）、三档 ΔH（−44.7/−43.0/−43.1；−53.3/−51.5/−52.2；−115.5/−96.6/−101.0）、K(293)（2.08–2.15e5；3.28–3.35e5；2.8e6–1.7e7）、溶剂 36 谱 r=−0.8329、比值 0.318–10.502、峰位 548.5–549.0/491.5、跨溶剂 x 0.512–0.518→0.144–0.153、RMS 1.75–3.39e4（f≈0.3 最低）、f=1 K_app≈4.3–4.6e2 均复现。仅溶剂 K_app 端点引用值（4.6–5.1e2、上界 3.5e7）与文中声明的逐 DS c0（6.24/6.30/7.28e-4）重算值（4.3–4.6e2、上界 3.0e7）有约 17% 偏差，实际是统一用 6.24e-4 的结果，属轻微自洽性瑕疵，不影响任何结论或量级。 | pack/stages/1/public/data/conc_293K.csv; pack/stages/1/public/data/global_fit_293K.csv; pack/stages/2/public/data/conc_288K.csv; pack/stages/2/public/data/conc_313K.csv; pack/stages/2/public/data/conc_333K.csv; pack/stages/2/public/data/global_fit_species.csv; pack/stages/3/public/data/temp_dep_2e-4M.csv; pack/stages/3/public/data/temp_dep_2e-5M.csv; pack/stages/3/public/data/temp_dep_2e-6M.csv; pack/stages/3/public/data/solvent_dep_293K.csv; audit/verify_reference.py; audit/verify_reference.out |
| 引用可追溯 | 25 | 4 | 每个关键数值都能定位到具体公开文件与条件：按 data_set/c0_M/temp_K/f_CH2Cl2 + wavelength_nm 可逐行复现，如 conc_313K.csv DS I 的 c0=5.96e-4 行（ratio 1.9613，修正为 5.96e-5 后 K=9.81e4）、conc_333K.csv DS I 最低 c0=1.89e-7 行、global_fit_species.csv 四温度峰位、solvent_dep_293K.csv 36 条谱的 f 与比值。参考答案明确区分了 293 K 浓度表与温度/溶剂表、指定拟合窗口 450–600 nm 与模型 ε_app=(1−2x)ε_M+xε_D，并给出 c0 标定基准（DS II）。唯一不可在包内追踪的是对 evidence/reference_calc.py、evidence/architect_datasets.py 及源 xlsx SHA256 的引用（包内不含这些文件），但所有被引数值本身均已从公开 CSV 独立复现。 | pack/private/reference.md; pack/stages/2/public/data/conc_313K.csv; pack/stages/2/public/data/conc_333K.csv; pack/stages/3/public/data/solvent_dep_293K.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数、网格、重复与缺测全部与 provenance/契约一致：conc_*.csv 各 26424 行=3×8×1101（250–800 nm，0.5 nm，无重复、无 NaN）；global_fit_293K 501 行与 global_fit_species 501 行（400–650 nm）列值逐点相同；temp_dep_*.csv 各 33030 行=3×10×1101（每 DS 10 个温度）；solvent_dep_293K 39636 行=36×1101，f=0→1 每 DS 12 个。单位列统一为 epsilon_M-1cm-1；conc_293K 在 400–650 nm 负值占比 0.24%，global_fit_species 333 K 的 D 谱有 23 个负值点，参考答案在局限中已声明基线负值。313 K 标注异常被如实保留并给出交叉验证与修正，未静默改数。轻微遗漏：温度表 temp_K 标签跨 Data Set 有 0.01–0.06 K 抖动（整文件 18–23 个唯一值，每 DS 仍 10 个），参考答案未提及；分组需按容差而非精确字符串。 | pack/provenance.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; audit/check_integrity.py; audit/check_integrity.out |
| 来源与许可 | 15 | 4 | 参考答案与题包一致给出 Zenodo record 7799082、DOI 10.5281/zenodo.7799082、CC-BY-4.0、论文 DOI 10.1002/chem.202300359 及发布日期；provenance.md 逐文件列出源工作表、派生操作与规模，明确数值未舍入/未筛选/未平滑，并说明缺失 ITC、Global Fit 参数/残差、重复测量误差与实验元数据，禁止编造。包内无法独立验证的部分（源 xlsx 与 zenodo_record.json 不在 pack，SHA256 无法重算，DOI/许可无法联网核验）已如实列为局限，不构成参考内容失实。 | pack/provenance.md; pack/task.md; pack/private/reference.md; pack/acceptance.md |
| 不确定性与局限 | 10 | 4 | 参考答案诚实且具体地标注不确定性与未区分假设：明确 x>0.5 无效与高浓度 K 不可用；指出仅凭阶段 1 无法区分高阶聚集与二态近似在 x 区的失效（需阶段 2 判别）；声明 333 K 极低 c0 点受噪声影响；声明 Global Fit 物种谱为作者产物、仅 400–650 nm、反推 K 非独立拟合；说明 ΔS 的单位/标准态约定与 n=4 无误差条；温度表无 c0 行、需由谱形标定并给出另一基准下 K/ΔS 20–25% 偏移但 ΔH 不变的敏感性；中间温度物种谱线性插值误差与高 x 失效不可完全区分；无 ITC、无重复误差、不能复算论文最终常数；并列出可推翻结论的观测与可执行后续。 | pack/private/reference.md; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py |

关键问题：
- [minor] 溶剂序列跨溶剂拟合的 K_app 端点与 f≈0.05–0.095 上界，正文声明按各 Data Set 取 c0=6.24/6.30/7.28e-4，但所报数值（f=1 为 4.6–5.1e2 M⁻¹，上界 3.5e7）只能由统一取 6.24e-4 复现；按声明逐 DS c0 重算为 f=1 的 434/453/461 M⁻¹ 与上界 3.0e7（DS III 差约 17%）。（证据：audit/verify_reference.py 输出：f=1 x=0.1444–0.1526，K_app=434–461（c0=6.24/6.30/7.28e-4）；统一 c0=6.24e-4 时 DS III f=1 K=507、f=0.049 K≈3.45e7，与参考答案一致；建议：在溶剂段明确写出 K_app 使用的是统一 6.24×10⁻⁴ M，或把端点改写为按逐 DS c0 的 4.3–4.6×10² M⁻¹ 与上界 3.0×10⁷；结论不变。）
- [minor] 温度表 c0 标定的名义值偏差表述前后不一：正文一处写“实际 c0 比名义值高约 21–27%”，另一处写“用名义 c0 会把 K 高估约 20–25%”，而重算为 2.52/2=26%、2.53/2=26.5%、2.43/2=21.5%（21–27%）。（证据：pack/private/reference.md 第 64 行；重算 c0 比值见 audit/verify_reference.out；建议：统一为 21–27%。）
- [minor] 2×10⁻⁴ M 温度档的 x 范围写为 0.39–0.50，但 288 K 三 Data Set 的 x 实为 0.504/0.503/0.502（均 >0.5 无效）。表注“低温端无效”已部分覆盖，但范围端点被低估。（证据：audit/verify_reference.py 输出 temp_dep_2e-4M x 序列 [0.504, 0.495, ...] / [0.503, 0.487, ...] / [0.502, 0.493, ...]；建议：写为 0.39–0.50（288 K 端约 0.50–0.51，三 DS 均 >0.5 无效）。）
- [minor] 温度 CSV 的 temp_K 标签跨 Data Set 有 0.01–0.06 K 抖动（整文件 18–23 个唯一值，每 DS 仍 10 个），参考答案未提示按容差分组。（证据：audit/check_integrity.out 各 temp_dep_*.csv 的 temp_K 列表；建议：在阶段 3 数据说明或参考局限中加一句：温度标签存在 0.01–0.06 K 抖动，按 DS 内排序/容差分组。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "conc_293K 26424 行=3×8×1101, 250–800 nm 0.5 nm",
      "reference": "26,424 行 / 1101 点",
      "recomputed": "26424 行 / 每谱 1101 点 / 步长 0.5",
      "status": "matched",
      "source": "pack/stages/1/public/data/conc_293K.csv"
    },
    {
      "claim": "global_fit_293K 501 点 400–650 nm；M 570.0 nm ε≈1.368e5，D 491.5 nm ε≈1.379e5",
      "reference": "501; 570.0/1.368e5; 491.5/1.379e5",
      "recomputed": "501; 570.0/1.3679e5; 491.5/1.3785e5",
      "status": "matched",
      "source": "pack/stages/1/public/data/global_fit_293K.csv"
    },
    {
      "claim": "DS I/II/III 比值 0.109→9.653 / 0.119→10.502 / 0.111→9.825",
      "reference": "0.109/9.653, 0.119/10.502, 0.111/9.825",
      "recomputed": "0.1085/9.6532, 0.1185/10.5018, 0.1113/9.8246",
      "status": "matched",
      "source": "pack/stages/1/public/data/conc_293K.csv"
    },
    {
      "claim": "等吸收点 CV：DS I 516.5 nm 0.0175；DS II 517.0 nm 0.0187；DS III 516.5 nm 0.0307",
      "reference": "516.5/0.0175, 517.0/0.0187, 516.5/0.0307",
      "recomputed": "516.5/0.01751, 517.0/0.01866, 516.5/0.03072",
      "status": "matched",
      "source": "pack/stages/1/public/data/conc_293K.csv"
    },
    {
      "claim": "阶段 1 逐谱 K 表（16 行，含 DS I 1.97e-6→1.96e5、DS II 0.000243→1.65e7、x>0.5 无效端）",
      "reference": "1.6–2.47e6 各值及 x=0.514/0.518/0.515",
      "recomputed": "全部逐位吻合：1.599e5, 1.83e5, 1.963e5, 2.177e5, 2.845e5, 4.89e5, 2.467e6, x=0.514; 2.122e5, 3.317e5, 1.654e7, x=0.518; 2.067e5, 3.148e5, 3.673e6, x=0.515",
      "status": "matched",
      "source": "pack/stages/1/public/data/conc_293K.csv + global_fit_293K.csv"
    },
    {
      "claim": "物种峰随 T：M 569.5→570.0→572.0→573.5 nm，D 491.0→491.5→493.0→494.5 nm",
      "reference": "红移 4.0 / 3.5 nm",
      "recomputed": "完全一致，4.0 / 3.5 nm",
      "status": "matched",
      "source": "pack/stages/2/public/data/global_fit_species.csv"
    },
    {
      "claim": "313 K DS I c0=5.96e-4 异常：ratio 1.961，x=0.374，K=9.81e3，修正 5.96e-5 得 9.81e4；邻点 3.553/1.020；DS II/III 1.16e5/1.11e5",
      "reference": "1.961, x=0.374, K=9.81e3, 9.81e4, 3.553, 1.020, 1.16e5, 1.11e5",
      "recomputed": "ratio 1.9613, x=0.3736, K=9810, K(c0/10)=9.81e4; 3.5527; 1.0200; 1.161e5; 1.114e5",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_313K.csv"
    },
    {
      "claim": "四温度 c0≈2e-6 的 K：288 2.62/2.77/2.58e5；293 1.96/2.12/2.07e5；313 6.45/6.88/7.15e4；333 2.15/2.39/2.56e4",
      "reference": "表列值",
      "recomputed": "2.617/2.769/2.582e5; 1.963/2.122/2.067e5; 6.446/6.876/7.147e4; 2.153/2.391/2.556e4",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_{288,293,313,333}K.csv"
    },
    {
      "claim": "van't Hoff ΔH/ΔS：DS I −44.1/−49.4，DS II −43.5/−46.7，DS III −41.2/−39.1",
      "reference": "同左",
      "recomputed": "slope 5310.2/5233.9/4955.1 K → ΔH −44.15/−43.52/−41.20 kJ/mol，ΔS −49.4/−46.7/−39.1 J/molK",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_*K.csv + global_fit_species.csv"
    },
    {
      "claim": "333 K DS I 最低 c0=1.89e-7 处 x=0.0016、K=8.6e3",
      "reference": "x=0.0016, K=8.6e3",
      "recomputed": "x=0.00161, K=8595",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_333K.csv"
    },
    {
      "claim": "温度表结构：3 DS × 10 T × 1101 点，33030 行/文件",
      "reference": "33,030 行",
      "recomputed": "33030 行，每 DS 10 个 temp_K（但标签有 0.01–0.06 K 抖动）",
      "status": "matched",
      "source": "pack/stages/3/public/data/temp_dep_*.csv"
    },
    {
      "claim": "c0 标定比值：0.587 / 2.340 / 6.176–6.895，对应 DS II 2.52e-6 / 2.53e-5 / 2.43e-4",
      "reference": "同左",
      "recomputed": "2e-6 档 0.5863–0.5897；2e-5 档 2.3267–2.3455；2e-4 档 6.1757/6.7219/6.8952；conc DS II 对应比值 0.5866/2.3401/6.8952",
      "status": "matched",
      "source": "pack/stages/3/public/data/temp_dep_*.csv + conc_293K.csv"
    },
    {
      "claim": "温度序列 van't Hoff：2e-6 −44.7/−43.0/−43.1；2e-5 −53.3/−51.5/−52.2；2e-4 −115.5/−96.6/−101.0",
      "reference": "同左",
      "recomputed": "−44.7/−43.0/−43.1；−53.3/−51.5/−52.2；−116.4/−97.4/−101.7（DS I 精确 −115.5，其余同量级；x>0.5 点在 288 K 剔除）",
      "status": "matched",
      "source": "pack/stages/3/public/data/temp_dep_*.csv + global_fit_species.csv"
    },
    {
      "claim": "温度档 K(293)：2e-6 2.08–2.15e5；2e-5 3.28–3.35e5；2e-4 2.8e6–1.7e7",
      "reference": "同左",
      "recomputed": "2.076–2.147e5；3.276–3.353e5；2.833e6–1.688e7",
      "status": "matched",
      "source": "pack/stages/3/public/data/temp_dep_*.csv"
    },
    {
      "claim": "溶剂序列 36 条谱、f 0→1，比值 0.318–10.502，Pearson r=−0.833",
      "reference": "36, 0.318–10.502, −0.833",
      "recomputed": "36, 0.3183–10.5018, r=−0.8329",
      "status": "matched",
      "source": "pack/stages/3/public/data/solvent_dep_293K.csv"
    },
    {
      "claim": "溶剂端峰位：f=0 端 491.5 nm；f=1 端 548.5–549.0 nm；f≈0.4 后跳至 554–556 nm",
      "reference": "491.5；548.5–549.0；554–556",
      "recomputed": "f=0 三 DS 均 491.5；f=1 为 549.0/548.5/548.5；高位峰 554–556",
      "status": "matched",
      "source": "pack/stages/3/public/data/solvent_dep_293K.csv"
    },
    {
      "claim": "跨溶剂套用 dioxane 物种谱：x 0.51–0.52→0.14–0.15，RMS 1.7–2.5e4→3.3e4，f≈0.3 最低",
      "reference": "同左",
      "recomputed": "x 0.512–0.518→0.144–0.153；RMS f≤0.1 2.05–2.47e4，高 f 3.27–3.39e4，最低 1.75e4 于 f≈0.28",
      "status": "matched",
      "source": "pack/stages/3/public/data/solvent_dep_293K.csv + stage1 global_fit_293K.csv"
    },
    {
      "claim": "跨溶剂 K_app 从 f≈0.05–0.095 的 ~2e5–3.5e7 崩到 f=1 的 4.6–5.1e2 M⁻¹",
      "reference": "2e5–3.5e7 → 4.6–5.1e2（声明 c0=6.24/6.30/7.28e-4）",
      "recomputed": "按逐 DS c0：2.28e5–3.00e7 → 434–461；统一 6.24e-4 时才得 4.6–5.1e2 与 3.5e7",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/solvent_dep_293K.csv"
    },
    {
      "claim": "无重复行、无 NaN、波长步长 0.5 nm、global_fit_species 293 K 列与 global_fit_293K 一致",
      "reference": "数值未舍入/未筛选/未平滑",
      "recomputed": "全部 CSV 重复=0、NaN=0、步长唯一 0.5；293 K 列逐点相同",
      "status": "matched",
      "source": "pack/stages/1-3/public/data/*.csv"
    },
    {
      "claim": "来源 DOI 10.5281/zenodo.7799082、CC-BY-4.0、论文 DOI 10.1002/chem.202300359、SHA256 校验",
      "reference": "同左",
      "recomputed": "包内元数据一致；源 xlsx/zenodo_record.json 不在 pack，SHA256 与许可无法重算/联网核验",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe.py",
    "audit/check_integrity.py"
  ],
  "limitations": "审计仅基于 pack/ 内的公开 CSV 与文档，无法访问源 xlsx、zenodo_record.json 或网络，故无法重算 SHA256、核验 Zenodo 许可页或确认派生过程零改动；无法独立验证作者 Global Fit 的模型阶数/权重/残差（数据本身不含）；二态分解采用投影法（450–600 nm，ε_app=(1−2x)ε_M+xε_D），与参考答案声明的模型一致，未做加权或基线自由度拟合；温度表 c0 为间接标定（无表内 c0 行），其数值只能验证到与参考答案相同的间接口径；温度标签跨 DS 存在 0.01–0.06 K 抖动，按精确值分组与按容差分组可能有亚 0.1 K 差异。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`None`
- 科研协作设计专家：`local-29d106b0b67ec8a9f9e4850061a8b9abbf184cd79b2b802786549073585b88d5`
- 证据审计专家：`local-c02845f5b3af911128776d70e3d07df65b0c6da244b7fcf70573d79ee2fec036`

- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
