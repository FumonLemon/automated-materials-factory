阶段 1：发现（奇数配对子集，14 对 28 人）。公开 `data/stage1_clinical_odd_pairs.csv`（28 行 × 5 列：`id`,`Pair`,`fev1`,`fvc`,`fev1fvc`）、`data/stage1_proteome_odd_pairs.csv`（28 行 × 4,254 列：`id` + 4,253 个 `seq.x.y` aptamer，已 log 变换并按蛋白中心化/标准化）、`data/aptamer_annotation.csv`（7,596 行注释：`SeqID`,`SomaID`,`Target Name`,`Full Name`,`UniProt ID`,`aptamer`；`aptamer` 列已把 `SeqID` 的 `x-y` 转成 `seq.x.y` 以便连接），以及 `docs/` 下的数据出处与字段说明。

本阶段只含奇数 `Pair`（1,3,5,…,27；注意全部队列中 `Pair` 编号缺 16，奇数对共 14 对）。临床表**没有 case/control 列**，必须先按统一规则派生：**同一 `Pair` 内 `fev1fvc` 较低者为病例，较高者为对照**（若相等则需说明处理）。

请回答：在这 28 人的发现集上，BALF 蛋白组中哪些 aptamer 与“阻塞性肺病 vs 无阻塞”差异最大（方向与幅度如何）？把这些蛋白合成一个组合评分，在同一批人上的判别力与和 FEV1/FVC 的连续关联有多强？

分析口径（后续阶段沿用同一口径以便对比）：
1. 派生病例/对照：每个 `Pair` 内 `fev1fvc` 较低者为 case（14 例），较高者为 control（14 例）；报告两组 FEV1/FVC 与 FEV1 中位数。
2. 单蛋白判别：对全部 4,253 个 aptamer 逐个计算 ROC-AUC（正类=case），用秩和公式（无并列近似即可）。
3. 统计计数：AUC ≥ 0.70、AUC ≤ 0.30、|AUC−0.5| ≥ 0.20、|AUC−0.5| ≥ 0.25 的 aptamer 各有多少；同时给出 n=14 vs 14 时 AUC 的零假设 SD 公式值与含义（高维小样本下多大量级可纯由随机产生）。
4. 选特征：按 |AUC−0.5| 从大到小取前 20 个 aptamer 为 top-20；每个按 `AUC > 0.5` 记“病例升高（up）”、`AUC < 0.5` 记“病例降低（down）”。
5. 组合评分：对每个样本，score = 20 项的池化平均（up 蛋白取原 z 值、down 蛋白取相反数 −z，即 mean(up z, −down z) 共 20 项；注意 up/down 数量不等时它不等于 mean(up) − mean(down)）。报告 score 的 AUC、与 `fev1fvc` 及 `fev1` 的 Spearman 相关、case/control 的 score 均值。

必须报告：
- 派生分组检查（14 vs 14、两组中位 FEV1/FVC 与 FEV1、是否存在两组成员均 <0.70 的配对）。
- 计数与零假设 SD；讨论在 14 vs 14 下“计数很大”是否等于真实信号。
- top-10 单蛋白表：aptamer、`Target Name`（经注释表连接）、AUC、组均值差（case−control，z 单位）。
- top-20 组合评分的 AUC、Spearman（FEV1/FVC、FEV1）与 up/down 个数。
- 数据工程要点：`seq.x.y` 与注释表 `SeqID` 的 `x-y` 转换连接；4,253 列 ≫ 28 行；数据已标准化（不可再标化）。

交付：`submission/report.md`；`evidence/` 下至少两张 CSV（① top-20 纳入评分表，含 aptamer/target/AUC/方向；② 阶段 1 单蛋白筛查汇总，或全部 4,253 个 aptamer 的 AUC 表）；可复现代码（`analysis.py` 或 `scripts/`）。所有数字必须由阶段 1 的公开 CSV 复算得到。
