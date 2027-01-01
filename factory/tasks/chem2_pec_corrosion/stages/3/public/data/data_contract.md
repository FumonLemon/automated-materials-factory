# 阶段 3 数据契约

来源：Zenodo record 19487564（DOI 10.5281/zenodo.19487564，CC-BY-4.0）中的 `Figure 2.xlsx`、`Figure 4.xlsx`、`Figure 5.xlsx`、`Figure S7.xlsx`、`Figure S10.xlsx`、`Figure S8.xlsx`、`Figure S9.xlsx`、`Figure S6.xlsx`；转换为长表/重命名列，数值未改动。

## `xps_fe2p_cu2p_scans.csv`
| 列 | 单位 | 说明 |
| --- | --- | --- |
| `source_file` | — | 原 xlsx 文件名 |
| `sheet` | — | 原 sheet 名（如 `Fig2a.`、`Fig5a.`） |
| `block` | — | 原表顶部块标签（如 `5mM Oxalte`/`10mM Oxalte`/`50mM Oxalate`，原表拼写保留） |
| `element` | — | `Fe2p` 或 `Cu2p` |
| `BE_eV` | eV | 结合能 |
| `CPS` | counts/s | 原始计数强度 |
| `Background` | counts/s | 原表背景列（部分为空） |

**注意**：文件内包含重复扫描（原论文 SI 与正文图的同一数据副本），必须先去重再计数。原始 CPS 未做峰拟合/荷电校正，无灵敏度因子；sheet 到反应条件（前/后、电位、电解液）的映射未写入数据。

## `gc_h2_samples.csv`
| 列 | 单位 | 说明 |
| --- | --- | --- |
| `GC_time_min` | min | 原表 `GC Time (min)` |
| `charge_mA_s_at_row` | mA·s | 该采样行对应的累计电荷（原表 `Charge (mA*s)`，仅 13 个非空值） |
| `electrochem_time_min` | min | 同表电化学时间 |
| `current_density_mA_cm2_at_row` | mA/cm² | 同表电流密度 |
| `H2_peak_area` | — | H2 峰面积 |
| `H2_moles` | mol | 单次进样 H2 摩尔数（13 行） |
| `H2_LOD_moles` | mol | H2 检出限（仅首行给出） |
| `CO_baseline_peak_area` | — | CO 基线峰面积（仅 6 行非空；无 CO 摩尔数列） |
| `CO_LOD_moles` | mol | CO 检出限（仅首行给出） |

**注意**：原表 12011 行电化学记录中仅 13 个 GC 采样事件；采样方式（独立进样环 vs 累积）未说明，做 FE 估算时必须写明假设。
