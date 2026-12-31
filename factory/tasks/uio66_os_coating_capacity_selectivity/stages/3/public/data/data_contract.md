# 阶段 3 数据说明

来源：Zenodo record 12634526（DOI 10.5281/zenodo.12634526，CC-BY-4.0）。除 `isotherm_*` 与 `regeneration_*` 来自两个 xlsx 工作簿外，N2/DVS/PXRD 来自同名 CSV。此前阶段的 CSV 仍在工作区。

## `isotherm_pfoa.csv`

源表 `Isotherm UiO-66 & OS`，只有 PFOA（单组分），池体积 V=0.025 L。4 材料 × 6 个投加量水平 × 3 重复 = 72 行。

| 列 | 含义 |
| --- | --- |
| `material` | UiO-66、UiO-66-F4、UiO-66-OS、UiO-66-F4-OS |
| `loading_level` | 1–6，由源表行顺序每 3 行一组派生（源表没有重复编号字段） |
| `source_sample_id` | 源表 Sample ID（保留原样；F4 块有 `I1-1c`、`I1-5c` 这样疑似复制粘贴的 ID，不能当分组键） |
| `loading_mg` | 源表 `Sorbent Loading [mg]` |
| `ce_ug_L` | 源表该样本的 `Actual Concentration (µg/L)`（实测平衡浓度 Ce，单次测量） |
| `qe_ug_g` | 源表该样本的 `qe (µg/g)`（单次计算吸附量） |

说明：源表另有 `Ce,average [µg/L]` 与 `qe,average [µg/g]` 列，但它们在 Excel 中的行位置与各重复行不对齐（平均列只出现在部分行、对应的是别的投加量组）。本 CSV 保留每个重复的实测 Ce/qe；组均值请你按 `loading_level` 自行从 3 个重复计算。`qe` 是源表已算好的 µg/g，不要用 Ce 重新反推除非说明公式；源表未给出 qe 的完整计算式。

## `isotherm_model_params.csv`

4 行，每材料一行，转写源表模型块（线性化与非线性 Freundlich/Langmuir 两套拟合、Kd 与 K_molar）。列名含义：

- `r2_linearized_freundlich` / `r2_linearized_langmuir`：线性化拟合 R²（6 个投加量组均值点）。
- `kf_linearized_freundlich`、`n_linearized_freundlich`、`kl_linearized_langmuir`、`qmax_linearized_langmuir_ug_g`。
- `r2_nonlinear_freundlich`、`r2_nonlinear_langmuir`、`kf_nonlinear_freundlich`、`n_nonlinear_freundlich`、`kl_nonlinear_langmuir`、`qmax_nonlinear_langmuir_ug_g`：非线性求解器结果。
- `kd_L_per_kg`、`log_kd_L_per_kg`、`k_molar`：源表读出的 Kd（L/kg）、log Kd 与 K_molar（定义/单位未在表中说明）。

注意：`qmax` 是模型外推输出，可远高于实测 qe；KF/KL 的单位与归一化在源表未注明。不得把 qmax 当实测饱和容量。

## `n2_uptake_summary.csv`

对每个 `N2 77 K Isotherms_*.csv` 的每条等温线，按交替 x（P/P0）/y（原始吸附量）列解析后取：`n_points`、`p_over_p0_max`、`max_uptake_raw`、`uptake_at_p0_1_raw`（最近点）、`uptake_at_p0_9_raw`。列名带 `_raw` 表示源 CSV 表头**没有单位**，无法确认 cm³/g 或 mmol/g，也不做 BET 计算；只允许相对比较。`source_file` 标明来源文件（供核对）。注意多个文件含相同 pristine 系列且数值不一致（例如 UiO-66 pristine 在一个文件为 15.42、另一个为 17.70；一个 F4 文件的 pristine 列与 UiO-66 列完全相同），这些必须作为数据质量问题报告。

## `dvs_water_summary.csv`

`DVS isotherms_UiO-66-X_PDMS and OS coated variants.csv` 的 12 条水蒸气等温线汇总（同样交替 x/y，无单位表头）：`max_water_uptake_raw`、`water_uptake_at_p0_5_raw`、`water_uptake_at_p0_9_raw`。系列名保留源名（含 `UiO66OSads`、`UiO-66-NO2-OS ads` 等不同写法）。只能报告相对变化，不能当绝对水吸附容量。

## `pxrd_peaks.csv`

两个 PXRD CSV（交替 2θ/强度列）的每条谱：在 6.5–8.0°、8.0–9.5°、11.0–13.0° 三个窗口内取最大强度点，给出峰位 2θ、峰强、以及 8–9.5° / 11–13° 窗口峰值相对 6.5–8.0° 窗口峰值的比值（`ratio_8_to_7_window`、`ratio_12_to_7_window`）。只给窗口摘要，未给全谱。注意各系列归一化基准不完全一致（例如 PDMS 处理的 F4/NH2/NO2 在 6.5–8° 窗口最大值约 0.85–0.86 而非 1.0），所以跨系列比较峰强比要谨慎；无峰位精修/峰宽/结晶度拟合。

## `regeneration_cycles.csv`

源表 `Performance overview & plots`：4 材料（`UiO-66-H`、`UiO-66-F4`、`OS-UiO-66-H`、`OS-UiO-66-F4`）× 5 循环 × 3 PFAS = 60 行。`adsorption_fraction` 与 `regeneration_fraction` 是 0–1 小数（源表列名写 `Performance [%]` 但实际是小数）；附 `adsorption_sd_fraction`、`regeneration_sd_fraction`。源数据存在 >1 的再生率（质量平衡/归一化噪声）与首循环偏低，需报告而非剔除。

## `regeneration_recovery.csv`

源表 `Final plots` 的初步洗脱回收率：4 材料 × 3 溶剂（MeOH、MeOH-NaCl、Acetone）= 12 行，`pfoa_recovery_fraction`、`pfos_recovery_fraction`、`genx_recovery_fraction`、`total_recovery_fraction`（0–1 小数；>1 为源数据现象）。材料名映射：源表 `UiO-66-H-OS` = 再生表中的 `OS-UiO-66-H`，`UiO-66-F4-OS` = `OS-UiO-66-F4`。源表未给出回收率计算公式与循环预处理细节（除初步实验外）。
