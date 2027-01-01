# 数据说明（阶段 3）

来源：Zenodo 15300306，`Source Data_Fig. 6.xlsx`、`Fig. 7.xlsx`（CC-BY-4.0）。数值原样复制，未变换。

| 文件 | 原 sheet | 单位 / 字段 |
| --- | --- | --- |
| `pulse_grid.csv` | `Fig. 6a,b contour plots` | `tc_s`/`ta_s` 为阴极/阳极脉冲时长（s）；其余为支化比相对静态的增幅（%） |
| `pulse_condition_products.csv` | `Fig. 6c/d` | 13 个条件（static + 12 组脉冲）的产物 PPM 与比值、增幅（%） |
| `chain_distribution_static_pulsed.csv` | `Fig. 6c` | 产物 PPM、M (g/mol)、`PPMxM`、`mass_fraction_Wn`；condition ∈ {static, pulsed} |
| `pulsed_branching_ratios.csv` | `Fig. 6d` | 比值；列 pulsed_CO2R / pulsed_FAD_50mM_CO2R / pulsed_FAD_150mM_CO2R |
| `deuteration_kie.csv` | `Fig. 7a,d KIE` | 多 set 的 `rate_D2O`、`rate_H2O`、`KIE_H_over_D`（rate_H2O/rate_D2O） |
| `deuteration_fe.csv` | `Fig. 7c FE` | D2O 与 H2O 中各类产物 FE（%）与 s.d. |
| `deuteration_chain_distribution.csv` | `Fig. 7b` | 同 `chain_distribution_static_pulsed.csv` 的结构，solvent ∈ {D2O, H2O} |

注意（源数据 quirk）：`Fig. 6c` 静态表与 `Fig. 7b` 的 total 只汇总 C1–C4 质量，故静态 ΣWn = 1.0316；脉冲条件 C5 的 PPM 留空（ΣWn = 1.0），因此 α = exp(slope of ln(Wn/n) vs n) 应按同一碳数范围拟合，并明确你所用的 n 范围（静态 C1–C4 得 0.368；含 C5 得 0.352）。拟合结论需注明范围。
