阶段 2：假设与研究（新增材料与表面表征：BET、GPC、FTIR）。

新增公开数据（`data/`，与阶段 1 累积可用）：
- `bet_summary.csv`：N₂ 吸附 BET 报告摘要（比表面 m²/g、单点 BET、总孔容 mL/g、样品量、脱气时间）。
- `gpc_summary.csv`：THF 相 GPC 摘要（Mn/Mw/Mz/Mp，Da；PDI=Mw/Mn）。
- `ftir_5ppm.csv`：纯 SDS、5 ppm MB + 5 mg Meth、5 ppm MB + 5 mg Tert 的 FTIR（4000–450 cm⁻¹，%T）。
- `data/README.md`：来源与限制（含两份重复的 BET 文件已被合并、10 ppm FTIR 旧 xls 未纳入）。

任务：检验阶段 1 提出的“孔结构决定早期去除”假设。比较 Me 与 tBu 的比表面、孔容、分子量与 SDS 特征带（约 2920 cm⁻¹）%T，判断这些量是否能解释阶段 1 的去除率排序；若不能，说明哪些机制（分散/聚集、表面化学、SDS 吸附）仍与数据相容，哪些结论无法由现有数据区分。更新 `submission/report.md` 与 `evidence/`，保留可复现代码。
