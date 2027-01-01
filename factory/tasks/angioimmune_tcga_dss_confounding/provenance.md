# 来源与派生说明（Provenance）

## 论文与数据

- 论文：Subramanian, M., Kabir, A. U., Barisas, D. A. G., Krchma, K., & Choi, K. (2023). *Conserved angio-immune subtypes of the tumor microenvironment predict response to immune checkpoint blockade therapy*. Cell Reports Medicine, 4(1), 100896. DOI: https://doi.org/10.1016/j.xcrm.2022.100896
- 数据集：Dryad DOI https://doi.org/10.5061/dryad.v41ns1s11（2024-06-17）；Zenodo 镜像 record 12000155，DOI https://doi.org/10.5281/zenodo.12000155。
- 许可：CC0-1.0（Dryad API `license` = CC0-1.0；Zenodo `metadata.license.id` = `cc-zero`）。
- 绑定关系：Zenodo `related_identifiers` 含 `isCitedBy` → `10.1016/j.xcrm.2022.100896`；Dryad `relatedWorks.primary_article` 为同一 DOI；记录标题与论文标题几乎逐词一致；作者 Subramanian、Choi 为论文作者；README 逐列说明 `Cluster`（泛癌 angio-immune 簇）、`Thorsson`（免疫亚型）、`DSS.time.cr`/`DSS_cr`、`By Cancer Type` 计数侧表，与论文 Methods 一致。
- 去标识化：仅 TCGA 公开样本/参与者条形码（如 `TCGA-OR-A5J1`）、癌种代码、簇标签（1–3）、Thorsson 免疫亚型（C1–C6/NA）、DSS 时间（天）与事件指示（0/1）；无姓名、病历号、出生/就诊日期、地址、自由文本、基因组序列。未做任何再识别尝试。

## 原始文件（`source_data/`，未修改）

| 文件 | 大小 | SHA-256 |
| --- | ---: | --- |
| `angio-immune-clusters.xlsx` | 1,365,349 B | `d8ac6cd2a874ab1d687bb2eabbd10c1b63adbab6aa1643bc6aced3030b035bc7` |
| `README.md` | 4,828 B | `9da58cc44cb429ed10962c55260e1b9d0ca4795f0c3dce06380eee426c364b53` |
| `zenodo_record.json` | 6,446 B | `5b1b058663d6ef24aa32a2129ac04e31532887f87ab202ed765b0f62137f8360` |

## 派生操作（`build_public_data.py`，仅标准库 zipfile+xml，确定性）

从 `source_data/angio-immune-clusters.xlsx` 的 4 个工作表派生；所有值逐字段复制，未改写、未插补、未合成：

1. 阶段 1 `stages/1/public/data/thorsson_patient_table.csv`（10,167 行 × 4 列）：`Thorsson` 表按簇标签非空筛出；列 `patient_barcode`、`cancer_type`、`immune_subtype`、`angio_immune_cluster`。源表 11,080 行中 913 行为空行已剔除。
2. 阶段 2 `stages/2/public/data/survival_dss.csv`（9,691 行 × 6 列）：`Survival` 表；`DSS.time.cr` 为非数值（`#N/A`）的 98 行剔除；列 `patient_barcode`、`aliquot_barcode`、`cancer_type`、`dss_time_days`、`dss_event`（1=疾病特异死亡）、`angio_immune_cluster`。
3. 阶段 3 `stages/3/public/data/cancer_type_cluster_counts.csv`（33 行 × 8 列）：`By Cancer Type` 工作表右侧按癌种汇总的侧表（`C1_n`/`C2_n`/`C3_n`/`Total_n`/`prop_*`，C1/C2/C3 即簇 1/2/3）；左侧样本级表与侧表并排存放，解析时按列切分。
4. 阶段 3 `stages/3/public/data/cluster_all_samples.csv`（11,069 行 × 2 列）：`clusters` 工作表的手 aliquot 级簇标签（`aliquot_barcode`、`angio_immune_cluster`）。
5. 各阶段 `public/data/data_contract.md`：字段与口径说明（不含答案数值）。

## 已知数据缺口

- 三套样本框不一致：全样本框 11,069（`clusters`/侧表）、带免疫亚型注释 10,167（`Thorsson`）、可解析生存 9,691（`Survival`）；`Survival` 与 `Thorsson` 按患者条形码交集 9,597（94 名生存表患者在 `Thorsson` 无记录），簇标签在交集完全一致（9,597/9,597）。
- `Survival` 缺 LAML（173 例在全样本框中 100% 为簇 3，且无生存记录）；`Thorsson` 免疫亚型有 1,041 个 `NA`。
- TCGA 为回顾性、治疗异质的多中心队列；本数据包无分期、无治疗、无复发时间、**无 ICI 治疗或响应数据**（论文的 ICB 队列在作者其他 Zenodo 记录，不在本包）。
- 部分癌种样本量很小（如 LGG 簇 3 仅 2 例、KIRC 簇 3 21 例），癌种内比例不稳定；5 年 DSS 依赖随访尾部少量在险个体（`dss_time_days` 中位 740 天为事件+删失合并的中位观察时间，非 reverse-KM 中位随访；`dss_time_days>=1825` 者仅 1,632/9,691 = 16.8%）。
- 全样本框 `cluster_all_samples.csv` 为 aliquot 级（11,069 条）；阶段 1/2 为患者级（10,167/9,691；生存表 9,691 患者对应 9,691 aliquot），跨表覆盖比例为近似口径。
- 数据仅有 TCGA 公开条形码与分类/生存字段；未做任何再识别；仅用于公开科研数据的方学分析，不提供个体临床建议。
