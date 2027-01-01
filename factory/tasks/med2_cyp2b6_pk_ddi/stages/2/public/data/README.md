# 阶段 2 数据说明

来源：同上研究数据的基因型工作簿 `source_data/Genotypes_Patients_Volunteers.xlsx`（Sheet1），302 个研究编号的 CYP2B6 c.516G>T（rs3745274）基因型，原样派生成 CSV（未修改基因型值）。

## 文件

`cyp2b6_genotypes.csv` — 302 行 × 3 列：

| 列 | 含义 |
| --- | --- |
| `subject_id` | 研究编号（患者块 BC65001–BC65250 共 150 人；志愿者块 BC65101–GS65302 共 152 人；两块编号范围有交错） |
| `group` | `patient` 或 `volunteer`，取自原表列块位置（A–B 列 = 患者块，C–D 列 = 志愿者块） |
| `CYP2B6_516G_T_genotype` | `GG`（快代谢/野生型）、`GT`（杂合）、`TT`（慢代谢纯合） |

## 说明

- 原表为“患者块 + 志愿者块”并列结构（`Patient ID | genotype | Volunteer ID | genotype`），两块的编号范围有交错；**不能按编号前缀推断分组**（例如 `BC65100` 来自患者块、`BC65200` 来自志愿者块），以 `group` 列（原表块位置）为准。
- 302 个编号含全部筛选/入组人群，不止 PK 子集；进入 PK 子集的 62 人全部能唯一匹配，无缺失。
- PK 子集仅纳入了 GG 与 TT 携带者（研究设计按基因型预先分层），GT 携带者虽在基因型表中但未进入密集 PK 采样。
- 本阶段未新增 LF/DLF 药代数据。
