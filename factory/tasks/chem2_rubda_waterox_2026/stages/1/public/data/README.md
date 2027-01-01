# 阶段 1 数据说明

所有值由 Zenodo record 16902537（DOI 10.5281/zenodo.16902537）的原始 xlsx 逐值导出，只做格式转换（xlsx → csv），数值未改动、未平滑。
来源署名：Friedewald, Das, Kirchner, Anhalt, Tang, Luber, Beuerle & Würthner (2026), *Angewandte Chemie International Edition*, DOI 10.1002/anie.3902517；数据许可 CC-BY-4.0。

| 文件 | 来源 | 列 / 单位 |
| --- | --- | --- |
| `table1_initial_rates.csv` | `Data_Figure_4a.xlsx` sheet `Table 1` | `c_WOC_uM`（µM）、`rate_COOH_nmol_s` / `rate_COOMe_nmol_s`（nmol s⁻¹）。空字段 = 原始表为 `/`（COOMe 25 µM 缺失），不是 0。 |
| `o2view_COOMe_H2O_S3.csv` | `Data_Figure_S3.xlsx`，Measurement 2–10 | `nmol`（加入量，5–45）、`time_s`（s，0.2 s 采样）、`oxygen_counts`（仪器原始计数，**不是 µM**）。 |
| `o2view_COOH_pH7_H2O_S4.csv` | `Data_Figure_S4.xlsx`，Measurement 2–8 | 同上，COOH pH 7 H2O，20–50 nmol。 |
| `o2view_blank_H2O.csv` | `Data_Figure_S3/S4.xlsx` 的 blank sheet | `source_file,sheet,time_s,oxygen_counts`；时间列实测步长 0.2 s（与 measurement 相同），S3 blank 0–949 s，S4 blank 0–601 s。 |
| `o2view_metadata.csv` | 上列各 workbook 的仪器头 | `condition,source_file,sheet,nmol,sample_time_s,calibration_factor,calibration_offset,gain,qy_normfactor,qy_liquid_label,recording_date`。blank 行 nmol 为空、无 `calibration_factor`。blank sheet 的仪器头在源文件里标签/数值行错位：`sample_time_s=5` 实为 `Live Rate Over(sec)` 的值，`calibration_offset` 的 0.225565/0.202458 来自错位后的 `Calibration Factor` 行；归一以轨迹与 metadata 非空字段为准。 |

要点：
- `calibration_factor` 每个 workbook 内恒定、workbook 之间不同（S3 = 0.225565，S4 = 0.202458）。跨条件比较须乘各自 factor 归一，或只看同 workbook 内比值。
- 原始文件未给出 counts → µmol/L 的完整换算公式（仅有 `qy_liquid_label = umol/ml/min` 与 `qy_normfactor = 1e6`），**不能**据此算绝对 nmol O2/s。
- 光照开启时刻未用 event marker 标注；从轨迹看约在 45–65 s 开始上升，属推断。baseline / onset / burst 窗口由分析者定义（建议按阶段 1 goal 的标准定义：baseline 0–40 s、onset > mean+5σ、burst = 30–125 s 起点 20 s 窗最大正 OLS 斜率、步长 5 s）。
- 无重复测量、无误差条。
- 源数据未记录：温度、缓冲液种类与浓度/离子强度、光源波长与光强、反应池体积、D2O 纯度与 pD。
