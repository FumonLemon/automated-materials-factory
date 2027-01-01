# 阶段 2 数据说明

同样逐值导出自 Zenodo 16902537 原始 xlsx，数值未改动。阶段 1 的数据仍在 `stages/1/public/data/`，可继续使用。
来源署名：Friedewald, Das, Kirchner, Anhalt, Tang, Luber, Beuerle & Würthner (2026), *Angewandte Chemie International Edition*, DOI 10.1002/anie.3902517；数据许可 CC-BY-4.0。

| 文件 | 来源 | 条件 | 范围 |
| --- | --- | --- | --- |
| `o2view_COOH_pH9_H2O_S5.csv` | `Data_Figure_S5.xlsx` | COOH，pH 9，H2O | 5–50 nmol |
| `o2view_COOH_pH10_H2O_S6.csv` | `Data_Figure_S6.xlsx` | COOH，pH 10，H2O | 5–50 nmol |
| `o2view_COOH_pH7_D2O_S8.csv` | `Data_Figure_S8.xlsx` | COOH，pH 7，D2O | 20–50 nmol |
| `o2view_COOMe_D2O_S7.csv` | `Data_Figure_S7.xlsx` | COOMe，D2O（pH 未标注） | 5–50 nmol |
| `o2view_blank_stage2.csv` | 上列 workbook 的 blank sheet | 空白 | — |
| `o2view_metadata_stage2.csv` | 上列 workbook 的仪器头 | 含 `calibration_factor` 等 | — |

列同阶段 1：`nmol,time_s,oxygen_counts`；`o2view_blank_stage2.csv` 为 `source_file,sheet,time_s,oxygen_counts`（4 个 workbook 的 blank，均为 0.2 s 步长）；`oxygen_counts` 为仪器原始计数。

各 workbook 的 `calibration_factor`：S5 = 0.199452，S6 = 0.192764，S7 = 0.195802，S8 = 0.189826（与阶段 1 的 S3 = 0.225565、S4 = 0.202458 均不相同；全组跨度 0.1898–0.2256，相对最大值约 16%、相对最小值约 19%，S8/S4 差约 6%）。
跨条件比值须用 `slope × calibration_factor` 归一（该 factor 标签为 `umol/ml/min`，此处仅作相对归一约定，不能得绝对速率）。

缺失/异常：S6 部分 sheet 名缺右括号（nmol 仍可解析）；无重复、无误差条；COOMe 无 pH 序列；D2O 条件无 pH 交叉；COOMe D2O 的 pH 未在数据中给出；源数据未记录温度、缓冲液与离子强度、光源波长与光强、反应池体积、D2O 纯度与 pD。
