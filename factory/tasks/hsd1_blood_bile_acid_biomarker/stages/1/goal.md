# 阶段 1：队列 A 基线——血胆汁酸比值与尿类固醇比值的横断面结构

公开数据：`data/cohort_a_baseline.csv`（30 行 × 27 列，队列 A 基线 Visit.2 的全部受试者；列说明见 `data/README.md`）。

任务：

1. 核对数据覆盖：行数、受试者数、访视取值、治疗组计数（Active/Placebo 各多少）。确认 `GUDCA.G7oxoLCA.ratio`、`GCDCA.G7oxoLCA.ratio`、`Urine.a.THF.THF.THE.ratio`、`Urine.THF.THE.ratio`、`Urine.Cortisol.Cortisone.ratio` 是否有缺失或非正值。
2. 描述分布（中位数、四分位距、均值、标准差、最小/最大）：血 `GUDCA.G7oxoLCA.ratio`、`GCDCA.G7oxoLCA.ratio`，尿 `Urine.a.THF.THF.THE.ratio`。指出右偏（均值 > 中位数）对后续摘要统计量的含义。
3. 计算基线 Spearman 相关（报告 r、p、n）：
   - 血 `GUDCA.G7oxoLCA.ratio` vs 尿 `Urine.a.THF.THF.THE.ratio`；
   - 血 `GCDCA.G7oxoLCA.ratio` vs 尿 `Urine.a.THF.THF.THE.ratio`；
   - 血 `GUDCA.G7oxoLCA.ratio` vs `GCDCA.G7oxoLCA.ratio`。
4. 基线平衡检查：两治疗组在基线时 `GUDCA.G7oxoLCA.ratio` 与尿 `Urine.a.THF.THF.THE.ratio` 的分布是否有差异（双侧 Mann-Whitney U），这能说明随机化是否大致均衡。
5. 回答：若血 GUDCA/G7oxoLCA 比值真的是尿读数的替代标志物，基线横断面相关应当很强；你观察到什么？仅凭基线数据**能**支持与**不能**支持的结论各是什么？要检验“比值能检测 11β-HSD1 药理抑制”，下一步最少需要哪种数据（提示：跨时点、同一个体内的变化，而不是再多人次的横断面）？

产物：`evidence/` 下至少一张阶段 1 证据 CSV（分布汇总 + 相关矩阵 + 组间比较），可复现代码（读取公开 CSV 即可重跑），以及报告的第一阶段小节。所有数字必须可由公开 CSV 复算，并注明所用统计方法。
