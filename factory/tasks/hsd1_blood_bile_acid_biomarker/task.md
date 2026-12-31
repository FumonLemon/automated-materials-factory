# 血 GUDCA/G7oxoLCA 比值能否检测 11β-HSD1 药理抑制？

数据来自 Gómez C, Alimajstorovic Z, Othonos N, Winter DV, White SJ, Lavery GG, Tomlinson J, Sinclair AJ, et al. *Identification of a human blood biomarker of pharmacological 11β-hydroxysteroid dehydrogenase 1 inhibition*. British Journal of Pharmacology, 2023（DOI 10.1111/bph.16251）的公开数据集（Zenodo 8403032，DOI 10.5281/zenodo.8403032，CC-BY-4.0）。

11β-HSD1 在肝脏等组织把无活性的可的松还原为有活性的皮质醇，也把 7-氧代石胆酸（G7oxoLCA）还原为 7α/7β-羟基胆汁酸（CDCA/UDCA）；其抑制剂 AZD4017 同时改变胆汁酸池。论文提出的候选血标志物是 **GUDCA/G7oxoLCA 比值**（甘氨熊去氧胆酸 / 甘氨-7-氧代石胆酸）。机制上 G7oxoLCA 是 11β-HSD1 的**底物**，GUDCA 是下游**产物**，抑制剂使底物 G7oxoLCA 蓄积，故“产物/底物”比值（GUDCA/G7oxoLCA，以及同类的 GCDCA/G7oxoLCA）应当下降。同一批试验中已有经典读数是 **尿 (5α-THF + THF)/THE** 比值。核心问题是：血 GUDCA/G7oxoLCA 比值能否在人体中检测 11β-HSD1 抑制，它相对绝对浓度和尿读数处于什么位置，以及这种检测能否被误读为剂量-反应。

数据集包含两个互相独立的双盲安慰剂对照试验的测量：

- 队列 A（健康男性，n=30，随机 15/15）：每日 20 mg prednisolone + 400 mg AZD4017 或安慰剂 bid × 7 天（NCT03111810），基线（Visit.2）与第 7 天（Visit.4）血清。
- 队列 B（女性特发性颅内压增高 IIH 患者，n=29 入组）：400 mg AZD4017 或安慰剂 bid × 12 周（NCT02017444），基线（Baseline / Pre）与 12 周（Post）血浆，另有血清绝对定量与血浆药物浓度。

三阶段依次释放真实数据，每阶段都新增数据、且新增信息应改变下一步判断：

1. 阶段 1：仅队列 A 基线（30 行）——横断面分布、两条读数的相关结构、随机化平衡。**观察**：基线相关中等偏弱，单靠基线无法证明“能检测药物效应”。
2. 阶段 2：队列 A 全部 Visit.2/Visit.4（60 行）——个体前后配对、Active vs Placebo 的变化幅度与一致性、与尿比值的关系随干预如何变化。**观察**：血比值在 Active 组大幅下降、Placebo 变化小；但仍不能排除单队列假象，也无法区分信号来自分子还是分母。
3. 阶段 3：独立队列 B 血浆 LC-MS/MS（56 行）与队列 A 血清胆汁酸绝对定量（58 行）——独立复现、绝对浓度与比值的分解与判别力比较、药物浓度–效应关系。**观察**：G7oxoLCA 绝对浓度升高、GUDCA 绝对值组间无显著变化（但队列 A 血清 Active 臂内中位 +73%，p≈0.055，不应忽略）；合并样本的相关由安慰剂组驱动，Active 组内无浓度–反应；判别力并不以比值为最优。

最终产物是一份可核查报告 + 可复现代码 + 证据 CSV；每个数字必须可由 `stages/{1,2,3}/public/` 下的公开 CSV 复算，并注明来源文件、样本口径（配对 n）与统计方法。

数据为公开去标识科研数据，仅用于方法学/统计练习，不构成个体临床建议。

## 三阶段

1. 阶段 1：队列 A 基线（`data/cohort_a_baseline.csv`，30 行）。核对覆盖与随机化平衡；描述血胆汁酸比值与尿类固醇比值的分布；计算基线 Spearman 相关；判断基线证据能/不能回答什么。
2. 阶段 2：队列 A 配对（`data/cohort_a_paired.csv`，60 行，含 Visit.4 与分组）。个体前后配对变化、组间比较、臂内检验、应答者计数；核对基线/终点相关结构的变化，解释其含义与陷阱。
3. 阶段 3：队列 B 血浆表 + 队列 A 血清绝对定量（`data/cohort_b_plasma.csv` 56 行、`data/cohort_a_serum_abs.csv` 58 行）。数据审计与配对；独立复现；GUDCA vs G7oxoLCA 分解；比值 vs 绝对值判别力（AUC）；暴露–反应的分组混杂检验；给出整合结论与证据边界。
