# 来源与派生说明（provenance）

## 论文与数据

- 论文：Carvalho S, Leijenaar RTH, Troost EGC, van Timmeren JE, Oberije C, van Elmpt W, de Geus-Oei LF, Bussink J, Lambin P. *18F-fluorodeoxyglucose positron-emission tomography (FDG-PET)-Radiomics of metastatic lymph nodes and primary tumor in non-small cell lung cancer (NSCLC) – A prospective externally validated study*. PLoS ONE. 2018;13(3):e0192859. DOI: 10.1371/journal.pone.0192859
- 数据：Dryad DOI 10.5061/dryad.752153b（v1，2019-02-06）；Zenodo 镜像 record 4944122，DOI 10.5281/zenodo.4944122。
- 许可：CC0-1.0（Dryad API 返回 CC0-1.0；Zenodo `metadata.license.id` = `cc-zero`）。
- 绑定：Dryad/Zenodo 标题为 `Data from: 18F-fluorodeoxyglucose ... NSCLC – A prospective externally validated study`，与论文标题一致；Zenodo `related_identifiers` 含 `isCitedBy` → `10.1371/journal.pone.0192859`；论文 Data Availability 明确给出 Dryad DOI；变量（tumor/LN 影像组学、Status、Survival）与论文 Methods 一致。
- 去标识化：公开数据仅行级影像组学特征与 `Status`/`Survival`，无姓名、病历号、联系方式、日期、DICOM 或机构标识；未做再识别；仅用于公开科研数据的方法学分析。

## 源文件（未修改，位于 `source_data/`）

| 文件 | 字节 | SHA-256 |
| --- | ---: | --- |
| `Radiomics.PET.features.csv` | 363,730 | `87b105f29070f1651b6f60d4ea064a1edd3f230e457c51176f358e0d783c663d` |
| `Nodes.subAnalysis.xlsx` | 437,657 | `ead6d2b8cd6bcb9ccbaffe16b412b1da21bb415428b3ef02660e8afa7c5ac297` |
| `zenodo_record.json` | 8,468 | `0eab30d8eabf6bc54eaf563eebb063cc0cf1a517ccf997e8e1bd83e076728569` |

哈希与 `source_data/SHA256SUMS` 一致。

## 阶段公开数据与派生

| 公开文件 | 派生方式 |
| --- | --- |
| `stages/1/public/data/cohort_tumor_stage1.csv` | 从 `Radiomics.PET.features.csv` 取 `Status`、`Survival` 与 77 个 `Tumor_*` 列（262 行 × 79 列），数值与行顺序未改 |
| `stages/2/public/data/cohort_full_stage2.csv` | `Radiomics.PET.features.csv` 完整拷贝（262 行 × 119 列），数值未改 |
| `stages/3/public/data/nodes_subanalysis.xlsx` | `Nodes.subAnalysis.xlsx` 完整拷贝（3 工作表，各 89 行含表头 × 118 列） |
| `stages/3/public/data/nodes_merged_structure.csv` 等 3 个 CSV | 用 openpyxl（`data_only=True`）将对应工作表无损转储为 CSV，数值未改 |

公开文件不含参考答案、私有结论或 leak marker `NSCLC_PET_NODE_REF_7Q2M9`。

## 已知限制

- 仅开发队列（262 例）；论文 50 例外部队列未公开。
- `Status`/`Survival` 未附事件/删失定义，只能按 `Status=1` 为死亡/不良事件的假设做判别/秩相关分析。
- 88 例聚合表无 ID 与结局列，无法与 262 例连接或用于生存分析。
