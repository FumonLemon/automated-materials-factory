# 阶段 2：假设与研究——探针分子与 13C 标记

新增公开数据（`stages/2/public/data/`，与阶段 1 同一反应器/样品 F-Ni-1）：

- `aldehyde_reduction.csv`：乙醛/丙醛/丁醛单独还原的烯烃、烷烃、H2、醇 FE 与烃产率（−0.7/−0.8/−1.0 V）
- `aldehyde_cofeed_rates.csv`：FAD（甲醛）/AAD（乙醛）共进料 vs 纯 CO2R 的 C2–C6 烃产率（nmol min−1 cm−2）
- `probe_cofeed_product_rates.csv`：FAD/AAD 共进料下带异构体的产物（异丁烷/正丁烷/1-丁烯/2-丁烯/异丁烯/异戊烷/正戊烷/1-戊烯/2-戊烯）产率
- `iodide_cofeed_rates.csv`：CH3I、C2H5I 共进料的 C2–C6 产率
- `acetylene_cofeed_rates.csv`：C2H2 共进料的 C3H6/C3H8/C5H10/C5H12/丙醛/正丙醇/烯丙醇
- `fad_branching_ratios.csv`、`aad_acetylene_branching_ratios.csv`：支化/线性比值（异丁烷/正丁烷、异丁烯/1-丁烯、异戊烷/正戊烷、戊烯异构体/1-戊烯等）
- `isotope_13co2_hcho.csv`：13CO2 + HCHO（50、150 mM）下 C2H4、C3H6 各同位素体占比

任务：

1. 判断“醛作为中间体”是否能由醛单独还原的产物分布支持（比较醇与烃的 FE）。
2. 计算 FAD/AAD 共进料相对纯 CO2R 的产物产率倍数，以及 FAD 50/150 mM 相对 CO2R 的支化比倍数。
3. 计算 13C 标记中“至少含一个甲醛来源碳”的 C2/C3 占比；说明甲醛碳进入了烃骨架还是只被还原为醇/氧化。
4. 综合回答：链增长与支化主要来自 *CO 与不饱和 C1/C2 中间体偶联，还是 *CH2 加氢？
5. 更新 `submission/report.md` 与 `evidence/` 汇总表；新增数据必须改变/细化阶段 1 的初步判断。
