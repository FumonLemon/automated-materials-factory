# 数据契约（阶段 2）

来源：Zenodo record 21826883（DOI 10.5281/zenodo.21826883），论文 Fig2_E / Fig2_F 原始 tab 分隔 txt 逐值转为 CSV。

## 文件

| 文件 | 原始文件 | 行数 | 分组 |
| --- | --- | --- | --- |
| `fig2_e_photo_vs_thermo.csv` | Fig2_E (photo-thermo) | 36 | photocatalysis 30（6 rep × 5 TIR）, thermocatalysis 6（525–650 K） |
| `fig2_f_arrhenius.csv` | Fig2_F | 72 | photocatalysis experiment 30, photocatalysis linear regression 30, thermocatalysis experiment 6, thermocatalysis linear regression 6 |

## 约定与已知特征

- `TIR_K` 是 photothermal 模型给出的表面温度（K），不是台面温度；Fig2_E 中热催化行的 `RepetitionRate_MHz` 与 `PulseSeparation_ns` 为 NaN（热催化不涉及光脉冲）。
- `InverseTemperature_1000_per_K` 列是 1000/T（K^-1）；可自行用 TIR_K 复算（差异应仅来自列中给定精度）。
- `fig2_f_arrhenius.csv` 中 `* linear regression` 行是作者用实验点做的拟合直线输出，std 列为空，不得当作独立实验点参与拟合或平均。
- 光催化各 rep 的 TIR 覆盖约 519–650 K；热催化仅覆盖 525–650 K。超出热催化覆盖范围的 TIR 不得外推。
- 原始文件来自 Fig2_E/F，与阶段 1 的 Fig2_D/A 在相同条件处有重复点（如 78 MHz 最低温 TIR 533.025 K），跨表连接须按 (rep, T) 键而非行拼接。
- 反应为 NH3 分解；不得使用未公开的瞬态光谱、原始时间轨迹或重复测量。
