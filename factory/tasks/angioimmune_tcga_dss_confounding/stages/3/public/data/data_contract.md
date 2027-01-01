# 阶段 3 数据说明

两个文件均由同一数据集之 `angio-immune-clusters.xlsx` 派生，数值未改写：

- `cancer_type_cluster_counts.csv`（33 行 × 8 列）：来自 `By Cancer Type` 工作表右侧按癌种汇总的侧表（与左侧样本级表并排存放；每癌种给出 C1/C2/C3 计数、Total 与比例）。`C1_n`/`C2_n`/`C3_n` 即簇 1/2/3 的样本数，`Total_n` 为合计，`prop_*` 为源表给出的比例（0–1）。侧表合计 11,069 个样本，33 个癌种。
- `cluster_all_samples.csv`（11,069 行 × 2 列）：来自 `clusters` 工作表的全样本框 aliquot 级簇标签；`aliquot_barcode` 唯一（11,069 个），`angio_immune_cluster` ∈ {1,2,3}。

派生脚本见 `build_public_data.py`（仓库根目录）。

## 列

| 文件 | 列 | 含义 |
| --- | --- | --- |
| `cancer_type_cluster_counts.csv` | `cancer_type` | 癌种代码（33 个） |
| | `C1_n` / `C2_n` / `C3_n` | 该癌种中簇 1/2/3 的样本数 |
| | `Total_n` | 该癌种总样本数（三簇合计） |
| | `prop_C1` / `prop_C2` / `prop_C3` | 该癌种中簇 1/2/3 的比例（0–1） |
| `cluster_all_samples.csv` | `aliquot_barcode` | TCGA aliquot 条形码 |
| | `angio_immune_cluster` | 簇标签：`1`、`2`、`3` |

## 使用注意

- `By Cancer Type` 原表前两行都是表头、样本级表（左）与癌种汇总侧表（右）并排，若从源 xlsx 直接解析必须按列切分；本文件已切好，仅保留侧表。
- 全样本框 11,069 例与阶段 1 的 10,167 例（带免疫亚型注释的子集）、阶段 2 的 9,691 例（可解析生存时间的子集）**不一致**；三者关系必须由分析者在报告中审计，不能混用分母。
- `cancer_type_cluster_counts.csv` 只有簇标签计数，没有生存/治疗/分期信息；本阶段没有新增任何 ICB 治疗或响应数据（论文的 ICB 队列不在本数据包内）。
- 全帧簇标签是 aliquot 级；阶段 2 生存表带 `aliquot_barcode` 与 `patient_barcode`，连接前须说明使用的键与重复情况。
- 数据只有 TCGA 公开条形码与分类标签，无个人身份信息。
