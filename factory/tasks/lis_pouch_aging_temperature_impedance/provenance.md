# 来源记录

- 数据：Zenodo record 16527416，*Dataset for "Experimental Study on Cycle Aging of 3.4 Ah Lithium-Sulfur Pouch Cells: Temperature and Current Investigation"*（Capková et al., 2025-07-22）
- DOI：https://doi.org/10.5281/zenodo.16527416；记录页：https://zenodo.org/records/16527416
- 许可：CC-BY-4.0（Zenodo `metadata.license.id = cc-by-4.0`；`source_data/zenodo_record.json` 复核）
- 论文：Capková, D. et al. (2025). *Experimental study on cycle aging of 3.4 Ah lithium–sulfur pouch cells: Temperature and current investigation*. Chemical Engineering Journal. DOI: https://doi.org/10.1016/j.cej.2025.170341
- 绑定说明：Zenodo `related_identifiers` 为 `isPublishedIn` → 10.1016/j.cej.2025.170341；数据标题与作者与论文一致（见 `source_card.md`、`source_data/zenodo_record.json`）。
- 文件校验：`source_data/SHA256SUMS.txt` 列出全部 10 个文件（ReadMe + 9 个 txt 数据文件）；`evidence/analyze.py` 只读 `source_data/` 复算，关键数值见 `evidence_ledger.md`。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py` 从 `source_data/` 真实派生，数值逐字保留（仅解析制表符/拉丁-1 的小数格式、去掉空列、按条件块展开为长表）：

| 公开文件 | 阶段 | 源文件 | 派生操作 |
|---|---|---|---|
| `stages/1/public/data/capacity_plateau.csv` | 1 | `VZ1_035_021_CVUT_D_0003_v1.txt` | 解析 10 个条件块的 9 列（Cycles、容量 Mean/Errorbar、HV Mean/Errorbar、LV Mean/Errorbar、CE Mean/Errorbar），105 行 |
| `stages/1/public/data/shuttle_current.csv` | 1 | `VZ1_035_021_CVUT_D_0006_v1.txt` | 解析 10 个条件块的 Cycles、Shuttle current，60 行 |
| `stages/2/public/data/resistance_10_70dod.csv` | 2 | `VZ1_035_021_CVUT_D_0007_v1.txt` | 解析 10 个条件块的 5 列（Cycles、10 %/70 % DOD Mean/Errorbar），102 行 |
| `stages/2/public/data/eis_resistance_temperature.csv` | 2 | `VZ1_035_021_CVUT_D_0008_v1.txt` | 解析 5 个温度块的 9 列（Cycles、DOD15 Re/Rint/Rct/Rdiff、DOD70 四项），28 行 |
| `stages/2/public/data/eis_resistance_current.csv` | 2 | `VZ1_035_021_CVUT_D_0009_v1.txt` | 解析 5 个倍率块的 9 列，19 行 |
| `stages/3/public/data/dv_peaks.csv` | 3 | `VZ1_035_021_CVUT_D_0005_v1.txt` | 解析 10 条件 × Cell1/Cell2 块（Cycles、Peak position/height/width），203 行 |
| `stages/3/public/data/eis_example_spectrum.csv` | 3 | `VZ1_035_021_CVUT_D_0002_v1.txt` | 取实验/拟合的 Re(Z)、−Im(Z) 四列（mΩ；Ω 字符写为 mohm），51 行 |
| `stages/3/public/data/dv_dq_example.csv` | 3 | `VZ1_035_021_CVUT_D_0004_v1.txt` | 取 Voltage [V]、Capacity [-]、dQ/dV 三列，1,120 行 |

每个阶段附 `data_contract.md` 说明字段、单位状态与已知异常。验证脚本 `evidence/verify_public.py` 只读公开 CSV 复算 `private/reference.md` 中的数值（输出见 `evidence/verify_output.txt`）。

## 未纳入公开数据的部分及原因

- `VZ1_035_021_CVUT_D_0001_v1.txt`（2.16 MB，80,173 行原始电压–时间循环/RPT 轨迹）：无条件/电芯标签，右两列是左两列前 29,656 行的精确副本，无法做条件级统计，未公开；原件保留在 `source_data/`。
- 未公开单位换算：shuttle current、resistance、EIS、DV peak height/width 单位在源 ReadMe 未给出，不编造。
- errorbar 定义、CE 定义、归一化容量基线、电芯重复数、40 °C 之后的寿命：源数据未给，不编造。
- 无 post-mortem/SEM/XPS/电解液/硫利用率数据：源数据没有，不编造。

## 引用要求

报告需注明数据来源（Zenodo 16527416）、论文 DOI（10.1016/j.cej.2025.170341）与 CC-BY-4.0 许可；不得把数据声称为本任务原创；不得把推断的机制写成数据表事实。
