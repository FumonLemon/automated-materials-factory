# 阶段 1 数据契约

来源：Zenodo record 19487564（DOI 10.5281/zenodo.19487564，CC-BY-4.0）中的 `Figure 1.xlsx` 与 `Figure S2.xlsx`；仅重命名列并转 CSV，数值未改动。

## `lsv_purge_co2_n2.csv`
| 列 | 单位 | 说明 |
| --- | --- | --- |
| `potential_N2_V_vs_RHE` | V vs RHE | N2 吹扫 LSV 电位（降序，+0.60 → +0.10 V） |
| `j_N2_mA_cm2` | mA/cm² | N2 吹扫阴极电流密度（负值） |
| `potential_CO2_V_vs_RHE` | V vs RHE | CO2 吹扫 LSV 电位（约 +0.59 → +0.10 V） |
| `j_CO2_mA_cm2` | mA/cm² | CO2 吹扫阴极电流密度（负值） |

两组独立采样，电位点不完全重合（N2 500 点、CO2 493 点，逐点比较前需插值）。共 500 行数据。

## `lsv_annealing_controls.csv`
| 列 | 单位 | 说明 |
| --- | --- | --- |
| `potential_FTO_V_vs_RHE` / `j_FTO_mA_cm2` | V vs RHE / mA/cm² | FTO 基底对照 |
| `potential_N2anneal_V_vs_RHE` / `j_N2anneal_mA_cm2` | V vs RHE / mA/cm² | N2 退火 CuFeO2 |
| `potential_airanneal_V_vs_RHE` / `j_airanneal_mA_cm2` | V vs RHE / mA/cm² | 空气退火 CuFeO2 |

三组独立采样（799/799/747 点），范围约 −0.20…+0.60 V（air-annealed 至 +0.546 V）。

## 缺失信息（不得编造）
原数据无 README：电解液组成与浓度、pH、光照、扫速、电极面积、样品编号映射均未写入表格。报告中应标注“未公开”。
