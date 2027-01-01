# 泛癌 angio-immune 簇与 5 年疾病特异生存（DSS）：簇间差异是独立信号还是癌种构成混杂？

数据来自 Subramanian, M., Kabir, A. U., Barisas, D. A. G., Krchma, K., & Choi, K. (2023). *Conserved angio-immune subtypes of the tumor microenvironment predict response to immune checkpoint blockade therapy*. Cell Reports Medicine, 4(1), 100896（DOI 10.1016/j.xcrm.2022.100896）的公开数据集（Dryad 10.5061/dryad.v41ns1s11；Zenodo record 12000155，CC0-1.0）。

数据包含 TCGA 泛癌队列的 angio-immune 簇标签（1/2/3）、Thorsson 免疫亚型（C1–C6 或 `NA`）、癌种与疾病特异生存（DSS 时间/事件）。三套样本框互不一致：全样本框 11,069 个 aliquot（`clusters` 表 + `By Cancer Type` 侧表）、带免疫亚型注释的 10,167 个患者（`Thorsson` 表）、可解析 DSS 时间的 9,691 个患者（`Survival` 表，98 行 `#N/A` 已剔除）。数据只有 TCGA 公开条形码与分类标签，无姓名/病历号/日期/治疗/分期/ICI 响应字段。

研究问题：TCGA 泛癌中 angio-immune 簇 1/2/3 的 5 年 DSS 差异（若有）是否真实存在？在按癌种分层后是否仍存在？该簇是否在 Thorsson 免疫亚型之外提供独立预后信息？

三阶段（每阶段释放新的真实数据，且新增信息应改变下一步判断）：

1. 阶段 1（探索与发现）：`data/thorsson_patient_table.csv`（10,167 行 × 4 列：患者条形码、癌种、免疫亚型、簇）——覆盖与分布、簇 × 免疫亚型交叉、簇与癌种的强关联；本阶段**无生存数据**，只能提出关于生存的竞争假设（癌种混杂 vs 独立效应 vs 免疫亚型冗余）及可证伪预测。
2. 阶段 2（假设与研究）：新增 `data/survival_dss.csv`（9,691 行 × 6 列：患者、aliquot、癌种、DSS 时间/事件、簇）——队列审计与与阶段 1 的匹配、按簇的 5 年 DSS（Kaplan-Meier + Greenwood SE）与 log-rank、免疫亚型对照、按癌种的初步分层与方向统计、把假设变成定量判据。
3. 阶段 3（验证与决策）：新增 `data/cancer_type_cluster_counts.csv`（33 癌种 × 簇计数/比例，全样本框）与 `data/cluster_all_samples.csv`（11,069 个 aliquot 的簇标签）——三套样本框审计（含 LAML 等无生存记录的癌种）、癌种分层 Mantel-Haenszel 合并 RR、直接标准化（两种权重）与敏感性分析、癌种内方向异质性、对三个假设的最终可证伪判断，并明确本数据包**不能**验证论文的 ICI 响应预测（无 ICI 治疗/响应数据）。

最终交付一份可核查报告 + 可复现代码 + 证据 CSV。所有数字必须由 `stages/{1,2,3}/public/` 下公开 CSV 复算，并注明来源文件、样本量 n 与方法。数据仅用于方法学/统计分析，不构成个体临床建议。
