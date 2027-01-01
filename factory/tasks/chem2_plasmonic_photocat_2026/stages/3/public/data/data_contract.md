# 数据契约（阶段 3）

来源：Zenodo record 21826883（DOI 10.5281/zenodo.21826883），论文 Fig3_A/B/D 与 Fig5_B 原始 tab 分隔 txt 逐值转为 CSV。

## 文件

| 文件 | 原始文件 | 行数 | 分组 |
| --- | --- | --- | --- |
| `fig3_a_tof.csv` | Fig3_A (exp-sim) | 132 | experiment 36（6 功率×6 rep）, simulation 96 |
| `fig3_b_eqe.csv` | Fig3_B (exp-linreg) | 72 | experiment 36, linear regression 36 |
| `fig3_d_tir.csv` | Fig3_D (exp-sim) | 72 | experiment 36, simulation 36 |
| `fig5_b_fixed_pulse_energy.csv` | Fig5_B (exp-sim) | 36 | experiment 18（3 脉冲能量×6 功率）, simulation 18 |

## 约定与已知特征

- `PowerDensity_W_cm2` 与 `Power_mW` 一一对应（100 mW ≈ 34.80 W/cm²；50 mW ≈ 17.40 W/cm²）。
- Fig3 实验网格：Power_mW = 50, 60, 70, 80, 90, 100；RepetitionRate_MHz = 13, 15.6, 19.5, 26, 39, 78。
- Fig5_B 中每个 `PulseEnergy_nJ` 档固定脉冲能量，`RepetitionRate_MHz` 随 `Power_mW` 线性变化：1.28 nJ → 39.0625–78.125 MHz；2.56 nJ → 19.53125–39.0625 MHz；3.84 nJ → 13.0208–26.0417 MHz。
- Fig5_B 所有实验行的 `TON_per_pulse_std` 为 NaN（原始数据如此）；simulation 行中唯一 NaN 在 1.28 nJ / 100 mW 的 `TON_per_pulse` 处，不属于实验数据。
- `simulation` 与 `linear regression` 行是模型/拟合输出，不得与 `experiment` 行混合求平均或拟合。
- TON/pulse 量级约 1e-11–1e-9；实验点在 ~25–35% 散布内，不应把相邻小差异当显著。
- Fig5_B 与 Fig3_A/B/C 在 100 mW/78 MHz 等条件有重复点，跨表连接须按条件键，不得按行拼接重复计数。
