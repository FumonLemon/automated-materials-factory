# 阶段 1 数据说明

`thorsson_patient_table.csv` 由 Subramanian et al. 2023 的数据集（Dryad 10.5061/dryad.v41ns1s11，Zenodo record 12000155；CC0-1.0）之 `angio-immune-clusters.xlsx` 的 `Thorsson` 工作表派生：按 `Angio-Immune Cluster` 非空筛选有效行（10,167 行），仅重命名列（`TCGA Participant Barcode`→`patient_barcode`、`TCGA Study`→`cancer_type`、`Immune Subtype`→`immune_subtype`、`Angio-Immune Cluster`→`angio_immune_cluster`），数值未改写、未插值。派生脚本见 `build_public_data.py`（仓库根目录）。

规模：10,167 行 × 4 列；33 个癌种（`cancer_type`）；`patient_barcode` 唯一（10,167 个）。

## 列

| 列 | 含义 |
| --- | --- |
| `patient_barcode` | TCGA 参与者条形码（如 `TCGA-OR-A5J1`） |
| `cancer_type` | TCGA 研究的癌种代码（33 个，如 BRCA、KIRC、LAML） |
| `immune_subtype` | Thorsson 免疫亚型：`C1`–`C6`，或 `NA`（缺失） |
| `angio_immune_cluster` | 泛癌 angio-immune 簇标签：`1`、`2`、`3` |

## 使用注意

- 本表只包含 `Thorsson` 工作表中簇标签非空的样本（10,167）；源 xlsx 的 `clusters` / `By Cancer Type` 工作表覆盖更多样本（后一阶段提供），因此本表**不是**原始研究的全样本框。任何"全样本框"结论都需在后续阶段核对。
- `immune_subtype` 的 `NA` 是源表原值（缺失免疫亚型注释），不是字符串 "NA" 的数值化，不得当作 0 或删除后不说明。
- 表中**没有**生存时间/事件、分期、治疗、免疫检查点阻断（ICB）治疗或响应等字段；这些信息不在本阶段数据中，不得自行构造或推断。
- 簇标签来自作者对 TCGA 表达谱的聚类（angio-immune signatures），不是随机分组或实验干预，描述性分析不能做因果推断。
- 数据只有 TCGA 公开样本条形码、癌种代码与分类标签，无任何个人身份信息。
