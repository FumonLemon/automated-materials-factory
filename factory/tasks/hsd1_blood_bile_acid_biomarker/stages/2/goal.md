# 阶段 2：队列 A 配对干预——血比值能否检测 AZD4017 抑制？

公开数据：阶段 1 文件继续可用（`data/cohort_a_baseline.csv` 是其中 30 行）；新增 `data/cohort_a_paired.csv`（60 行 × 27 列，同一批 30 名受试者的 Visit.2 与 Visit.4 两行；说明见 `data/README.md`）。

任务：

1. 核对配对结构：`Participant` 数、每人访视数、Active/Placebo 各多少人；确认每个人 Visit.2 与 Visit.4 都存在。说明为什么此处必须按人体配对、不能把 60 行当独立样本。
2. 对每个受试者计算配对变化 `Visit.4 − Visit.2` 与个体百分比变化，按治疗组汇总中位变化、中位百分比变化与“下降 >50% 的人数”，覆盖：
   - `GUDCA.G7oxoLCA.ratio`（目标标志物）
   - `GCDCA.G7oxoLCA.ratio`（同类第二条胆汁酸比值）
   - `Urine.a.THF.THF.THE.ratio`（经典尿读数）
   - `Urine.THF.THE.ratio`
   - `Urine.Cortisol.Cortisone.ratio`（阴性/特异性对照，预期不受 11β-HSD1 抑制影响）
3. 统计检验：
   - 组间比较：对每个指标的个体变化做双侧 Mann-Whitney U（Active vs Placebo）；
   - 臂内比较：对每个组的变化做双侧 Wilcoxon 符号秩检验（n=15 可精确枚举）；
   - 明确写出你的检验定义（精确/近似、并列如何处理），以便复算。
4. 相关结构：计算基线（Visit.2）与终点（Visit.4）血 `GUDCA.G7oxoLCA.ratio` vs 尿 `Urine.a.THF.THF.THE.ratio` 的 Spearman 相关，以及全部 60 行的相关。比较三者的差别并解释：为什么“合并两组后相关变强”不能当作标志物有效性的证据（提示：组间分离会制造相关）。
5. 回答：
   - 在本数据里，血 GUDCA/G7oxoLCA 比值能否检测 AZD4017 的 11β-HSD1 抑制？给出幅度、一致性（应答者计数）与组间 p。
   - 特异性检查（尿 cortisol/cortisone 比值）说明了什么？
   - 阶段 2 数据还差什么才能说明“这个比值本身是好的读数”（提示：本表只有比值，没有 GUDCA 与 G7oxoLCA 的绝对浓度；也没有第二个独立队列与暴露信息）。据此写出阶段 3 需要的数据。

产物：更新可复现代码与证据 CSV（配对变化表 + 组间/臂内检验表 + 相关比较），报告第二阶段小节。所有数字必须可由公开 CSV 复算。
