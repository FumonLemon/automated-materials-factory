# 阶段 3：独立队列复现、绝对浓度分解与暴露–反应

公开数据：阶段 1/2 文件继续可用；新增两个真实文件（说明见 `data/README.md`）：

- `data/cohort_b_plasma.csv`（56 行 × 20 列）：队列 B（女性 IIH 患者，AZD4017 或安慰剂 12 周）的血浆 LC-MS/MS 表，含 GUDCA、GCDCA、G7oxoLCA 绝对浓度与比值、尿类固醇比值、`AZD4017 uM` 药物浓度；
- `data/cohort_a_serum_abs.csv`（58 行 × 18 列）：队列 A 的血清胆汁酸绝对定量表（GUDCA、GCDCA、G7oxoLCA 绝对浓度与比值、尿比值、`AZD4017 uM`）。

任务：

1. **数据审计**（先在报告里写清楚，再分析）：
   - 队列 B：行数、受试者数、`Treatment` 行数、`Group` 计数、`Sample Type` 分布；找出只有一次访视、无法配对的受试者；找出 `Sample Type`、`Time`、`Visit` 标签中的异常值。确定可配对的 Active / Placebo 人数。
   - 队列 A 血清表：行数、受试者数、`Sample Type`、访视计数；`ID` 能否当受试者键（是否每行唯一）？如何与阶段 2 的 `Name` 联接得到受试者身份？联接后有多少人能配对、两组各多少？有多少样本未联上、为什么？
2. **独立复现**（队列 B 配对样本，Pre → Post）：对 `GUDCA.G7oxoLCA.ratio`、`GUDCA`、`G7oxoLCA`、`GCDCA.G7oxoLCA.ratio`、`Urine.aTHF.THF.THE.ratio` 计算个体变化中位数、中位百分比变化、下降 >50% 人数、臂内 Wilcoxon（精确）与组间 Mann-Whitney U。判断队列 A 的结论是否在队列 B 复现；哪个指标**没有**复现？
3. **分解**：比值下降究竟由 GUDCA 变化还是 G7oxoLCA 变化主导？分别在队列 B 与队列 A 血清绝对定量表中核对。给出两队列 G7oxoLCA 升幅与 GUDCA 变化（含 p）。
4. **判别力**：以“个体变化”区分 Active 与 Placebo，计算 AUC（定义为 `P(Active 的变化方向更极端)`，即对 GUDCA/G7oxoLCA 用 `P(Active 变化 < Placebo 变化)`；对 G7oxoLCA 绝对浓度用 `P(Active 变化 > Placebo 变化)`），比较：
   - 血 `GUDCA.G7oxoLCA.ratio`（队列 B，及队列 A 血清表）；
   - 绝对浓度 `G7oxoLCA`；
   - `GUDCA`；
   - 尿 `Urine.aTHF.THF.THE.ratio`。
   回答：数据是否支持“比值比绝对浓度更好的标志物”这一说法？比值的作用究竟在哪里？
5. **暴露–反应**：在队列 B 的 12 周样本中，绘制/计算 `AZD4017 uM` 与 `GUDCA.G7oxoLCA.ratio` 的 Spearman 相关：
   - 合并 Active+Placebo（全部有浓度与比值的 12 周样本）；
   - 仅在 Active 组内；
   - 仅在 Active 组内换成 G7oxoLCA 绝对浓度。
   解释为什么“合并样本相关很强、组内相关为零”的组合不能当作剂量–反应证据；说明 `0.05` 这个浓度取值代表什么（见 README），以及 Active 组实际浓度范围。据此判断：在本试验达到的暴露范围内，效应是否已饱和？能否用本数据推断“浓度越高、抑制越强”？
6. **整合结论与边界**：综合三阶段，写出 (a) 哪些结论有两个独立队列支持；(b) 哪些说法被数据削弱或否定（例如“比值优于绝对浓度”“存在剂量–反应”“队列 B 的第二条比值也显著”）；(c) 证据边界与局限（样本量、人群与干预差异、无临床终点、时间点差异、单次访视样本、标签/单位不一致、缺失）。
   并说明：如果要在临床上把该血比值用作 11β-HSD1 抑制的替代读数，还需要哪些外部证据。

产物：更新可复现代码与证据 CSV（队列 B/A 审计表、复现检验表、分解表、AUC 表、暴露相关表），报告第三阶段小节与整合结论。所有数字必须可由公开 CSV 复算。
