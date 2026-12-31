# 阶段 1：复现主要终点，判断总体效应

公开数据：`data/EXTRACTNOAC_FAS_stage1.csv`（218 行；列：`Study Arm`、`Gender`、`Age`、`Length of follow-up (days)`、`Oral bleeding (yes/no)`、`No. Oral Bleedings`；说明见 `data/README.md`）。

任务：

1. 按随机分组（TXA vs Placebo）计算主要终点「7 天内任何口腔出血」的事件数/分母、百分比、风险比（RR）及 95% CI，并做双侧精确检验（Fisher）或卡方检验。
2. 统计两组的口腔出血事件总次数（`No. Oral Bleedings`），判断「人」与「次」两种口径的差别。
3. 检查随机化后两组的基线可比性（性别、年龄），给出差异的检验结果。
4. 回答：本数据是否支持「TXA 漱口降低拔牙后任何口腔出血」？若总体效应接近无效，列出要检验「疗效只存在于特定情形」还需要哪些变量。

产物：`evidence/` 下至少一张分组汇总 CSV（含计数、百分比、RR、检验 p），可复现代码（`analysis.py` 或 `scripts/`），以及报告第一阶段小节。报告中的每个数字必须可由公开 CSV 复算。
