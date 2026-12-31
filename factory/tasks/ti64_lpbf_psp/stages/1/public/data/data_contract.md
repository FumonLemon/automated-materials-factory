# 阶段 1 数据说明

所有 CSV 由 Zenodo 6587905 的 `Ti-6Al-4V PSP feature table.xlsx` 的 `PSP linkage` 表派生（42 个处理参数组 set 1–42）；未修改原始数值，仅拆分与转 CSV。

## `processing_conditions.csv`

| 列 | 含义 | 单位 |
| --- | --- | --- |
| `set_id` | 处理参数组编号 | 1–42 |
| `power_w` | 激光功率 P | W |
| `scan_speed_mm_s` | 扫描速度 V | mm/s |
| `linear_energy_density_j_m` | 线能量密度 LED | J/m |
| `p_over_sqrt_v` | P/√V | W·m⁻⁰·⁵·s⁰·⁵ |
| `pv_w_m_s` | P×V | W·m/s |

派生口径（与源表 `PSP linkage` 的列名和公式一致）：

- `linear_energy_density_j_m`：源表列名为 `LED (J/m)`，公式 `LED = P [W] × 1000 / V [mm/s]`，等价于 `P / V`（V 取 m/s），单位是 **J/m**（不是 J/mm）。例：set 1，P=275 W、V=800 mm/s → 275×1000/800 = 343.75 J/m = 0.34375 J/mm。若要换算成 J/mm，把该列除以 1000。
- `p_over_sqrt_v`：`P / √(V/1000)`（V 由 mm/s 换成 m/s），单位 W·m⁻⁰·⁵·s⁰·⁵。
- `pv_w_m_s`：`P × V / 1000`（V 由 mm/s 换成 m/s），单位 W·m/s。

## `mechanical_summary.csv`

每行一个 set，列为 PSP 原始表中的均值/标准差：
- `vickers_hv_mean/sd`：Vickers 显微硬度（HV）
- `uts_mpa_mean/sd`：抗拉强度 UTS（MPa）
- `yield_strength_mpa_mean/sd`：屈服强度（MPa）
- `elongation_to_necking_pct_mean/sd`：颈缩延伸率（%）
- `elongation_to_fracture_pct_mean/sd`：断裂延伸率（%）
- `youngs_modulus_gpa_mean/sd`：弹性模量（GPa）

## 源数据未公开的试验条件

原始数据集与论文补充材料没有公开下列条件，报告中应按“未公开”处理、不得假设或编造：层厚、扫描间距/道次、扫描旋转角、基板温度、粉末批次与氧含量；后处理/热历史（是否去应力退火、热等静压 HIP，源表未记录，报告应把“是否 as-built”作为待核实假设）；Vickers 硬度的载荷（kgf）与保载时间、压痕位置；拉伸试样的标距与几何（原表只注明 Round/Flat specimen 子表，未给尺寸）。这些条件影响 prior-beta 晶粒、孔隙形态与强度绝对值，是本数据的条件描述局限。

注意：阶段 1 尚未提供孔隙、晶粒或原始重复表；不要假造这些列。
