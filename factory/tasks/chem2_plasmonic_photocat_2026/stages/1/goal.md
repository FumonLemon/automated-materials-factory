阶段 1：探索与发现（固定平均功率下的温度 × 重复频率序列）。

公开数据（`stages/1/public/data/`）：
- `fig2_a_tof.csv`：`Dataset`（experiment/simulation）、`Temperature_C`（台面温度，254/273/299/333/373 °C）、`RepetitionRate_MHz`（6 档）、`PulseSeparation_ns`、`TOF_s_minus_1`、`TOF_std_s_minus_1`。
- `fig2_b_eqe.csv`：同设计，另有 `EQE_percent`、`EQE_std_percent`、`H2_per_photon`、`H2_per_photon_std`。
- `fig2_d_tir.csv`：同设计，列 `TemperatureCondition_C`（即台面设定温度）、`SurfaceTemperature_C`、`SurfaceTemperature_std_C`（模拟表面温度 TIR，单位 °C）。
- `data_contract.md`：字段、单位、Dataset 分组与已知数据特征。

任务：
1. 审计数据结构：分别统计每个文件的 `Dataset` 分组行数与缺失/NaN 分布；确认哪些列只对 experiment 行有定义、哪些是模拟或线性回归输出。明确声明后续定量分析只用 `Dataset=experiment` 行，不得把模拟/回归行与实验行合并平均。
2. 固定平均功率的重复频率效应：对 5 个台面温度，逐一计算 78 MHz 与 19.5 MHz（以及全 6 档 rep 的单调性/斜率）的 TOF 比值与 EQE 比值，并报告各自 stdev 的相对大小。列出完整数值表，并判断 TOF 比与 EQE 比是否一致、增益如何随温度变化。
3. 检验纯光热假设：对每个温度计算 78 MHz 与 19.5 MHz 的模拟表面温度差 ΔTIR 及其不确定度；把 ΔTIR（K）与 TOF 增益倍数并排比较，定量讨论“同样的平均功率、表面温度仅差几 K”是否能解释观测到的增益。至少给出一个可证伪的判据，说明什么数据/结果会让你放弃“非热/时间分布效应”的解释。
4. 温度标度：计算并对比各 rep 下 TOF 随台面温度的表观温度敏感性（如 ln TOF vs 1/T 的斜率或相邻温度倍率），检查 78/19.5 MHz 增益在高温端变小的现象，并提出至少两个竞争解释（例如热背景主导 vs 低温端非线性/脉冲间效应更强）。

写出 `submission/report.md` 本阶段部分与 `evidence/` 下的汇总表（至少含每个温度的 TOF_78、TOF_19.5、比值、EQE 比值、TIR_78、TIR_19.5、ΔTIR）和可复现代码。不得混用台面温度与模拟表面温度；不得声称本阶段已证明任何微观机制；不得编造原始时间轨迹或重复测量。
