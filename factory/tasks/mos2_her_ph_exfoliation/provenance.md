# 来源记录

- 数据：Zenodo record 14439034，*Data for: Hydrogen evolution reaction at different pH of 2D MoS2 prepared via liquid-phase exfoliation*
- DOI：https://doi.org/10.5281/zenodo.14439034；记录页：https://zenodo.org/records/14439034
- 许可：CC-BY-4.0（Zenodo `metadata.license.id = cc-by-4.0`；`source_data/zenodo_record.json` 复核）；`source_data/SHA256SUMS.txt` 列 167 个文件（159 CSV + 7 TIF + 元数据）。
- 论文：Jarolímková, J., Neubertová, V., Severa, K., Daniš, S., Cais, J., Lyutakov, O., & Kolská, Z. (2025). *Hydrogen evolution reaction at different pH of 2D MoS₂ prepared via liquid-phase exfoliation*. Surfaces and Interfaces. DOI: https://doi.org/10.1016/j.surfin.2025.106086
- 绑定说明：Zenodo `related_identifiers` 为 `isPublishedIn` → 10.1016/j.surfin.2025.106086；数据标题与论文一致。数据发布 2024-12-13，解压后 166 个数据文件位于 `source_data/data_dichalkogenidy/`。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py` 从 `source_data/` 真实派生，未改数值（仅解析分号/逗号小数、按窗口截取、四舍五入显示）：

| 公开文件 | 源文件 | 派生操作 |
| --- | --- | --- |
| `stages/1/public/data/lsv_metrics.csv` | `Elektrochemie/{Kyselé,Neutrální,Zásadité}/` 6 个 `Přehled_LSV_*.csv` | 解析横向 `V;µA` 多列块，按 pH 归并样品名，计算 n_points、电位窗、参考电位插值电流、i_max 及电位、E@−100/−500 µA；A/B 文件中重复的 Bulk/Pt/GC 两副本数值一致（脚本断言）后只保留一行，共 26 行 |
| `stages/2/public/data/dls_replicates.csv` | `DLS/<样品>/*.csv` 系列汇总文件 | 取每样品 10 次重复的 PDI 与 hydrodynamic diameter（`Status = Succeeded`），共 70 行 |
| `stages/2/public/data/xrd_windows.csv` | `XRD/MoS2_*.csv` | 仅保留 10–20° 与 38–41° 窗口（约 778 点/样品），未做峰拟合/背底扣除/归一化 |
| `stages/2/public/data/raman_window.csv` | `Raman/*.CSV` | 仅保留 350–530 cm⁻¹ 窗口，逗号小数已替换为小数点，未平滑/拟合 |
| `stages/2/public/data/eis_curves.csv` | `Elektrochemie/*/EIS_*.csv` | 逐行取 freq/phase/Idc/Z/Z'/neg_Z''/Cs，保留首行 condition 施加电位；共 21 文件、802 行 |
| `stages/3/public/data/stability_cycles.csv` | `Elektrochemie/Stabilita/Stabilita_*.csv` | 20 个文件、按“文件名起始循环 + 列位置”映射（源表头编号不可靠），逐条 LSV 线性插值到 −0.50 V，共 1,996 条；数值未做 A/µA 换算 |
| `stages/3/public/data/ecsa_scan_means.csv` | `Elektrochemie/*/ECSA_*.csv` | 每文件 18 组 CV，计算每组 mean|i| 与 span，共 378 行 |

每个阶段都附 `data_contract.md` 说明字段、来源与已知限制。

## 未纳入公开数据的部分及原因

- `SEM/*.TIF`：仅图像、无标尺/粒径统计，无法数值化；未公开。
- `Elektrochemie/*/Přehled_LSV_*.csv` 原始全表（含 Pt/GC 的截短窗与空单元格）：只公开派生指标，原始 CSV 仍在 `source_data/` 供追溯。
- `XRD` 完整 10–80° 与 `Raman` 全谱：体量大，只公开任务需要的 (002)/(100) 与 E2g/A1g/Si 窗口。
- 实验条件（扫描速率、电极面积、负载量、电解液浓度、参比电极型号、iR 补偿、A/B 溶剂标签、稳定性样品身份）：源数据未给出，不编造。
- 循环后 XRD/Raman/XPS/SEM/ECSA：源数据没有，不编造。

## 引用要求

报告需注明数据来源（Zenodo 14439034）、论文 DOI（10.1016/j.surfin.2025.106086）与 CC-BY-4.0 许可；不得把数据声称为本任务原创；不得把推断的机制/样品归属写成数据表事实。
