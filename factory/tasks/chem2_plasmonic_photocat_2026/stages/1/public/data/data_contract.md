# 数据契约（阶段 1）

来源：Zenodo record 21826883（DOI 10.5281/zenodo.21826883），论文 Fig2 原始 tab 分隔 txt 逐值转为 CSV。

## 文件

| 文件 | 原始文件 | 行数 | 关键列 |
| --- | --- | --- | --- |
| `fig2_a_tof.csv` | Fig2_A (exp-sim) | 110 | Dataset, Temperature_C, RepetitionRate_MHz, PulseSeparation_ns, TOF_s_minus_1, TOF_std_s_minus_1 |
| `fig2_b_eqe.csv` | Fig2_B (exp-linreg) | 60 | Dataset, Temperature_C, RepetitionRate_MHz, PulseSeparation_ns, EQE_percent, EQE_std_percent, H2_per_photon, H2_per_photon_std |
| `fig2_d_tir.csv` | Fig2_D (exp-sim) | 60 | Dataset, TemperatureCondition_C, RepetitionRate_MHz, PulseSeparation_ns, SurfaceTemperature_C, SurfaceTemperature_std_C |

## 约定与已知特征

- 分隔符为逗号；空单元格表示原始文件中该字段为空（不补零）。
- `Dataset` 取值：Fig2_A 有 `experiment` 与 `simulation`；Fig2_B 有 `experiment` 与 `linear regression`；Fig2_D 有 `experiment` 与 `simulation`。模拟/回归行没有 `std` 列。
- `Temperature_C` / `TemperatureCondition_C` 是台面设定温度（°C），`SurfaceTemperature_C` 是 photothermal 模型给出的表面温度（°C，比台面高约 1–8 °C 量级）。两者不能混用；Fig2_D 中列名是 `TemperatureCondition_C`。
- 重复频率设计：13, 15.6, 19.5, 26, 39, 78 MHz（Fig2 实验网格每温度 6 点，共 30 行）；`PulseSeparation_ns` = 1000 / RepetitionRate_MHz。
- 反应为 NH3 分解；`H2_per_photon` 是每入射光子的 H2 产额，不是水分解效率。
- Fig4 数据未公开（原始目录为空），本数据不含 Fig4 内容。
- 所有数值源自公开表，不得改动或补造；不确定度只能使用表中给出的 `std` 列。
