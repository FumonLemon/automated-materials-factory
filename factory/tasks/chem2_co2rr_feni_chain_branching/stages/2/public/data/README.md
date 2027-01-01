# 数据说明（阶段 2）

来源：Zenodo 15300306，`Source Data_Fig. 3.xlsx`、`Fig. 4.xlsx`、`Fig. 5.xlsx`（CC-BY-4.0）。数值原样复制，未变换。

| 文件 | 原 sheet | 单位 / 字段 |
| --- | --- | --- |
| `aldehyde_reduction.csv` | `Fig. 3a acetaldehyde/propionaldehyde/butylaldehyde R` | FE（%）与 s.d.；`hydrocarbon_production_rate_nmol_min_cm2` 为烃产率 |
| `aldehyde_cofeed_rates.csv` | `Fig. 3e,f Aldehyde-CO2R` | 产率 nmol min−1 cm−2；列 FAD_CO2R / AAD_CO2R / CO2R |
| `probe_cofeed_product_rates.csv` | `Fig. 5a` 等 | 带异构体产物产率，列同上（FAD/AAD/CO2R） |
| `iodide_cofeed_rates.csv` | `Fig. 4a,b iodide-CO2R` | 产率 nmol min−1 cm−2；列 CH3I_CO2R / C2H5I_CO2R |
| `acetylene_cofeed_rates.csv` | `Fig. 4 f,g C2H2-CO2R production` | 产率 nmol min−1 cm−2；列 C2H2_CO2R / CO2R |
| `fad_branching_ratios.csv` | `Fig. 5c` | 比值；列 FAD_50mM_CO2R / FAD_150mM_CO2R / CO2R |
| `aad_acetylene_branching_ratios.csv` | `Fig. 5d` 及 Fig. 4 支化 | 比值；列 AAD_50mM_CO2R / AAD_150mM_CO2R / C2H2 两浓度 / CO2R；空值表示原表未给 |
| `isotope_13co2_hcho.csv` | `Fig. 5e` 13CO2+HCHO | `fraction` 为作者给出的同位素体占比（每个 product 下 4 个值之和 ≈1）；含 50/150 mM 两个 HCHO 浓度 |

注意：13C 分数是作者在源表中直接给出的拟合占比，不是可独立反卷积的原始质谱；除 `isotope_13co2_hcho.csv` 外，产率表各 block 为并列条件，勿跨 block 相加。
