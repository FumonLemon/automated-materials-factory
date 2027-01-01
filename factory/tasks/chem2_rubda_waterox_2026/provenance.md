# 数据来源与派生说明

## 论文与数据

- 论文：Friedewald, D. A. P., Das, G., Kirchner, P. H., Anhalt, O., Tang, D., Luber, S., Beuerle, F., & Würthner, F. (2026). *Enzyme-Like Synthetic Cleft for Light-Driven Water-Oxidation Catalysis via an Oxide Relay Pathway*. Angewandte Chemie International Edition. DOI: 10.1002/anie.3902517
- 数据集：Zenodo record 16902537，DOI 10.5281/zenodo.16902537（concept DOI 10.5281/zenodo.16902536），发布 2026-05-22，共 13 个文件（7 xlsx + 4 txt + SHA256SUMS + zenodo_record），约 4.46 MB。
- 许可：CC-BY-4.0（Zenodo `metadata.license.id = cc-by-4.0`）。本任务包对数据的再分发与派生均遵守署名要求：保留论文作者、DOI 与来源说明，并标注所有转换步骤。

## 绑定关系

Zenodo `metadata.related_identifiers` 中 `relation = isSupplementTo`、`identifier = 10.1002/anie.3902517`；数据集描述注明 "Additional Data to report: https://doi.org/10.1002/anie.3902517"。校验记录：`source_card.md`、`evidence_ledger.md`。

## 源文件与校验

`source_data/` 保留原始下载，`SHA256SUMS.txt` 为 12 项数据文件的 SHA-256（文件名相对 `source_data/`，`shasum -a 256 -c SHA256SUMS.txt` 12 项全部 OK；连同 `SHA256SUMS.txt` 本体共 13 个文件）。任务包构建过程未修改 `source_data/` 任何文件。

## 派生步骤（仅格式转换，数值未改动）

| 公开文件 | 源 | 转换 |
| --- | --- | --- |
| `stages/1/public/data/table1_initial_rates.csv` | `Data_Figure_4a.xlsx` → `Table 1` | `/` → 空字段；列名改为 `c_WOC_uM` 等；未插值、未舍入 |
| `stages/1/public/data/o2view_COOMe_H2O_S3.csv` | `Data_Figure_S3.xlsx`，sheet `Measurement 2..10` | 每 sheet 取 `Time`、`Oxygen 1` 两列，附加 sheet 名解析出的 `nmol`（取 `Measurement N(X nmol)` 中的 X） |
| `stages/1/public/data/o2view_COOH_pH7_H2O_S4.csv` | `Data_Figure_S4.xlsx`，`Measurement 2..8` | 同上 |
| `stages/1/public/data/o2view_blank_H2O.csv` | `Data_Figure_S3/S4.xlsx` blank sheet | 取 `Time`、`Oxygen 1`、`source_file`、`sheet`；时间列实测步长 0.2 s（blank 表头标签行在源文件里错位） |
| `stages/1/public/data/o2view_metadata.csv` | 各 workbook 顶部仪器头 | 逐 sheet 记录 `calibration_factor`、`calibration_offset`、`gain`、`qy_normfactor`、`qy_liquid_label`、`recording_date`、`sample_time_s`；blank 的 nmol 与 calibration_factor 留空 |
| `stages/2/public/data/o2view_COOH_pH9_H2O_S5.csv` | `Data_Figure_S5.xlsx` | 同 S3 规则（5–50 nmol） |
| `stages/2/public/data/o2view_COOH_pH10_H2O_S6.csv` | `Data_Figure_S6.xlsx` | 同上；原 sheet 名部分缺右括号，nmol 仍按 `(N nmol` 解析 |
| `stages/2/public/data/o2view_COOH_pH7_D2O_S8.csv` | `Data_Figure_S8.xlsx` | 同上（20–50 nmol） |
| `stages/2/public/data/o2view_COOMe_D2O_S7.csv` | `Data_Figure_S7.xlsx` | 同上（5–50 nmol） |
| `stages/2/public/data/o2view_blank_stage2.csv` | S5–S8 的 blank sheet | 同阶段 1 blank 规则 |
| `stages/2/public/data/o2view_metadata_stage2.csv` | S5–S8 仪器头 | 同阶段 1 metadata 规则 |
| `stages/3/public/data/cv_DF107_ph7.csv` | `Data_Figure_S9_a.txt` | 取两列 `E (V)`、`I (A)` → `potential_V,current_A`；6400 点顺序不变 |
| `stages/3/public/data/cv_DF119_ph7.csv` | `Data_Figure_S10_a.txt` | 同上 |
| `stages/3/public/data/dp_DF107_TFE_pH7.csv` | `Data_Figure_S9_b.txt` | 同上；400 点 |
| `stages/3/public/data/dp_DF119_pH7_TFE.csv` | `Data_Figure_S10_b.txt` | 同上 |
| `stages/3/public/data/voltammetry_metadata.csv` | 四个 txt 的表头 | 原样保留各字段；空字段保持为空（analyte、electrode、area 等） |

## 未使用的源数据

- `Data_Figure_4a.xlsx` 的 `Measurement 1 (blank)`、`Measurement 4(15 nmol)` 未单独导出（S3 已含 15 nmol COOMe H2O 且来自同条件独立 workbook；4a 的 15 nmol 与 S3 的 15 nmol 不是测量重复，本任务不将其混为重复样本）。
- `zenodo_record.json` 仅用于元数据核对，未进入 public。
- 无额外派生指标写入 public（所有 onset/burst/拟合均为任务要求受试者自行计算；private 中只有 `verify_reference.py` 的参考实现）。

## 已知缺口（承自源数据，未修饰）

- 源数据未记录实验条件：温度、缓冲液种类与浓度/离子强度、光源波长与光强、光照/暗态前处理、反应池体积、D2O 纯度与 pD。跨 workbook 比较无法确认这些条件一致；报告中相关机制推断只能作条件性陈述。
- O2view `Oxygen` 为 counts；counts → µmol/L 完整公式源数据未给出（只有 `calibration_factor`、`qy_normfactor = 1e6`、`qy_liquid_label = umol/ml/min`）。`calibration_factor` 标签是速率量纲却被用作归一卷子，属分析约定，只允许相对比较。
- 光照开启时刻无 event marker；blank sheet 的仪器头标签/数值行错位（`sample_time_s=5` 实为 `Live Rate Over(sec)`），实际时间步长均为 0.2 s。
- 无重复测量、无误差条。
- COOMe 无 pH 9/10 序列；COOH 无 pH 7 的 5–15 nmol；D2O 无 pH 交叉；COOMe D2O 的 pH 未标注。
- 伏安样品身份（DF107/DF119）、浓度、溶剂、电解质、电极材料与面积在源表头为空。
- 数据包无 NMR、¹⁸O 标记、单晶数据。
