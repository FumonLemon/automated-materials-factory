# 阶段 2 数据契约

来源：Zenodo record 19487564（DOI 10.5281/zenodo.19487564，CC-BY-4.0）中的 `Figure 7.xlsx`、`Figure S11.xlsx`、`Figure 6.xlsx a)`；仅重命名列并合并为长表，数值未改动。

## `interfacial_ph.csv`
| 列 | 单位 | 说明 |
| --- | --- | --- |
| `condition` | — | 原始表名 `a)` 或 `b)`（两条件电解液/体相 pH 不同，但条件说明未公开） |
| `potential_V_vs_RHE` | V vs RHE | 施加电位 |
| `j_mA_cm2` | mA/cm² | 同电位电流密度（正负号保留原表） |
| `pH_SERS` / `pH_SERS_err` | — | SERS 推算界面 pH 及误差 |
| `pH_bulk` / `pH_bulk_err` | — | 体相 pH 及误差 |

条件 a、b 各 10 行，电位采样点不同，分析时按 `condition` 分组。

## `sers_carbonate_bicarbonate.csv`
| 列 | 说明 |
| --- | --- |
| `condition` | `a` 或 `b` |
| `potential_V_vs_RHE` | 施加电位 |
| `carbonate_area` | 碳酸根 SERS 峰面积（原始表 `left`） |
| `bicarbonate_area` | 碳酸氢根 SERS 峰面积（原始表 `right`） |
| `ratio_reported_left` / `ratio_reported_right` | 原表两列报告比值（两列数值相同） |

**注意**：原表给出比值列，但未说明比值的定义；是否等于 carbonate_area / bicarbonate_area 需要自行核验，不得假定一致。

## `sers_fixed_ph_spectra.csv`
第一列 `wavenumber_cm-1`（960.8–1119.2 cm⁻¹），其余 6 列为固定 pH 7.97、8.47、8.91、9.52、10.03、10.43 下的 SERS 强度（原表强度未归一化，含负基线波动）。行数 168 行。

## 缺失信息（不得编造）
条件 a/b 的体相 pH 可从 `pH_bulk` 读出（a ≈ 8.6–8.7，b ≈ 7.6–7.9），但电解液组成、缓冲剂、光照、电极面积、SERS 归一化方式均未公开。
