# 羧酸中继是光驱动水氧化的唯一主路径吗？

Ru(bda) 合成裂隙通过外配位层的羧基实现“氧化物中继（oxide relay）”O–O 成键，是这篇文章提出的核心机制。本任务使用该研究公开的原始动力学轨迹与伏安数据（Zenodo 16902537，CC-BY-4.0），分三阶段对“中继是否为唯一/主要路径”做竞争性检验：去掉羧基的甲酯对照（COOMe）仍然有活性吗？优势随浓度如何变化？提高 pH（去质子化）和换成 D2O 会把活性推向哪边？最后用电化学数据做交叉检验。

数据分三阶段释放：

- **阶段 1（浓度序列）**：`table1_initial_rates.csv`（Table 1：COOH 与 COOMe 的初始速率 vs c(WOC)）、`o2view_COOMe_H2O_S3.csv`（COOMe 5–45 nmol 时间序列）、`o2view_COOH_pH7_H2O_S4.csv`（COOH pH 7 20–50 nmol）、blank 轨迹与测量元数据（校准因子等）。任务是审计数据（缺失值、校准因子、空白漂移），量化 COOH/COOMe 初始速率比与 rate/c 随浓度的变化，从 O2view 定义一套可复算的产氧指标并与 blank 对照，比较初始 burst 与峰值幅度/尾段的排序差异，并提出可证伪判据。
- **阶段 2（pH 与溶剂同位素）**：新增 pH 9、pH 10 的 COOH 序列、D2O 中的 COOMe 与 COOH（pH 7）序列，及其 blank/校准元数据。任务是计算同浓度下的 pH 比与 D2O/H2O 比，检验“去质子化加速中继 / 质子转移决速”的简单预测，量化 pH 抑制与浓度、D2O 响应在两种催化剂间的不一致，修正机制并提出下一步必须判别的观测。
- **阶段 3（伏安与机制综合）**：新增两组样品的 CV 与 DP 伏安原始曲线（DF107 / DF119）及元数据。任务是从 CV 提取 1.6 V 电流与段间衰减、从 DP 提取局部峰位与峰深，核对表头样品身份字段是否可用，判断电化学指标能否与光催化排序交叉验证，并综合所有阶段证据评估竞争机制、列出数据不能支持的结论与后续判别实验。

最终写入 `submission/report.md`，并保留 `evidence/` 汇总表与可复现代码。所有数据来自 Zenodo record 16902537（DOI 10.5281/zenodo.16902537，许可 CC-BY-4.0），论文 Friedewald, Das, Kirchner, Anhalt, Tang, Luber, Beuerle & Würthner (2026), *Angewandte Chemie International Edition*, DOI 10.1002/anie.3902517。公开 CSV 由原始 xlsx/txt 逐值导出（仅做格式转换，数值未改动）；不得编造未公开的 ¹⁸O 标记、NMR、单晶、重复测量或误差。O2view 的 `oxygen_counts` 是仪器原始计数而非 µM 浓度，任务只允许相对比较并须声明换算假设；光照起点、onset 与 burst 窗口均为分析者定义的操作性指标，不是元数据。
