阶段 3：机制边界（功率×重复频率网格与固定脉冲能量）。

新增公开数据（`stages/3/public/data/`，阶段 1–2 文件仍可用）：
- `fig3_a_tof.csv`：`Dataset`（experiment/simulation）、`Power_mW`（50–100 mW，10 mW 步）、`PowerDensity_W_cm2`（17.4–34.8）、`RepetitionRate_MHz`（6 档）、`PulseSeparation_ns`、`TOF_s_minus_1`、`TOF_std_s_minus_1`（exp 36 行 + sim 96 行）。
- `fig3_b_eqe.csv`：同设计，`EQE_percent`、`EQE_std_percent`、`H2_per_photon`、`H2_per_photon_std`（exp 36 + linear regression 36）。
- `fig3_d_tir.csv`：同设计，`TIR_C`、`TIR_std_C`（exp 36 + sim 36）。
- `fig5_b_fixed_pulse_energy.csv`：`Dataset`（experiment 18 + simulation 18）、`PulseEnergy_nJ`（1.28/2.56/3.84）、`Power_mW`（50–100）、`PowerDensity_W_cm2`、`RepetitionRate_MHz`、`PulseSeparation_ns`、`TON_per_pulse`、`TON_per_pulse_std`（实验行 std 全为 NaN）。
- `data_contract.md`：字段与分组说明。

任务：
1. 审计新增数据：统计各组行数、缺失值；确认 Fig3_A/B/D 的 6×6 实验网格与 Fig5_B 的 3 脉冲能量 × 6 功率网格，注意 Fig5_B 固定脉冲能量时功率与 rep 成正比（P = E_pulse × rep）。确认 Fig5_B 实验行是否有可用误差列。
2. 功率标度：只用实验行，对每个 rep 在 50–100 mW 上做 log-log 拟合 TOF ∝ P^k 与 EQE ∝ P^m，报告 k、m、R² 及 50→100 mW 的 TOF/EQE 倍数。检查 k、m 是否等于 1、是否随 rep 系统变化，并定量检验同期 TIR 随功率的变化幅度（如 78 MHz 下 50 vs 100 mW 的 TIR 与 std）是否足以通过热活化解释超线性；若不足以，写出你的定量论证。
3. 固定脉冲能量 vs 固定平均功率：在 Fig5_B 中，对每种 E_pulse 计算 TON/pulse 随 rep（即随平均功率）的倍数与 log-log 斜率（报告 R² 与无误差棒的限制）；再在固定平均功率 100 mW 处比较 1.28 nJ@78.125 MHz、2.56 nJ@39.0625 MHz、3.84 nJ@26.0417 MHz 三种脉冲能量的 TON/pulse，报告三者均值与相对差异。判断在本数据范围内哪个变量（平均功率/脉冲数 vs 单脉冲能量）主导 TON/pulse，并明确该结论的适用边界（无 std、仅 3 个脉冲能量、仅 NH3 分解）。
4. 最终机制综合：把阶段 1（固定平均功率的 rep 增益与 ΔTIR）、阶段 2（同 TIR 的 photo/thermo 比值与 Ea）和阶段 3（功率超线性与脉冲能量互换性）合成一个自洽机制图景，至少讨论：(a) 纯光热被哪些证据排除、哪些证据仍受 TIR 模拟假设限制；(b) 多光子/热载流子/脉冲间弛豫三类解释各自能解释什么、不能解释什么；(c) 给出 2–3 个可证伪的后续实验判据（如瞬态吸收/发射测温、独立表面测温、不同光子通量下脉冲间隔扫描）以及各自预期结果；(d) 明确列出数据与结论的局限（图级汇总、单点 stdev、无重复、Fig4 缺失、TON/pulse 噪声等）。

写出 `submission/report.md` 本阶段部分与 `evidence/` 汇总表（k/m 表、TIR 表、Fig5_B 对比表）和可复现代码。不得把 simulation/linear regression 行混入实验拟合；不得给 Fig5_B 编造误差棒或把 TON/pulse 小差异当显著；不得外推到其它反应或材料。
