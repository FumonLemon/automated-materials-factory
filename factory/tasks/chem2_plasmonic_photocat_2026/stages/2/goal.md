阶段 2：机制判别（同表面温度的光催 vs 热催，及 Arrhenius 表观活化能）。

新增公开数据（`stages/2/public/data/`，阶段 1 文件仍可用）：
- `fig2_e_photo_vs_thermo.csv`：`Dataset`（`photocatalysis` 30 行 = 6 rep × 5 温度；`thermocatalysis` 6 行 = 525–650 K 单曲线，rep 列为 NaN）、`RepetitionRate_MHz`、`PulseSeparation_ns`、`TIR_K`、`TIR_std_K`、`TOF_s_minus_1`、`TOF_std_s_minus_1`。
- `fig2_f_arrhenius.csv`：`Dataset` 四组（`photocatalysis experiment`、`photocatalysis linear regression`、`thermocatalysis experiment`、`thermocatalysis linear regression`），含 `TIR_K`、`TIR_C`、`InverseTemperature_1000_per_K`、`TOF_s_minus_1` 等。
- `data_contract.md`：字段与分组说明。

任务：
1. 审计新增数据：确认 Fig2_E 中热催化 6 点覆盖的 TIR 范围、光催化各 rep 的 TIR 范围；检查 Fig2_F 四组行数与 `Dataset` 命名，明确哪些属于实验点、哪些是作者线性回归输出（回归行不得当作独立实验数据）。
2. 同 TIR 光/热对比：只用 `experiment` 类行，对光催化每个 (rep, TIR) 点，在热催化 6 点折线内内插得到同 TIR 的 TOF（只允许内插，超出 525–650 K 范围的点不得外推，须单独标出并说明）。计算每个 rep 下的 photo/thermo 比值及倍数范围，报告 78 MHz 与最低 rep 的完整比值表。判断纯光热“同表面温度同速率”的预测是否成立。
3. 表观活化能：对热催化实验 6 点、以及每个 rep 的光催化实验 5 点，分别对 ln(TOF) vs 1000/T_K 做最小二乘直线拟合，报告 Ea（kJ/mol）、R² 和温度覆盖范围（用 R=8.314 J/mol/K）。比较光催化与热催化的 Ea，以及 Ea 随 rep 的变化；说明为什么这是表观斜率而不是单一基元势垒的直接证明。
4. 综合阶段 1–2：把“固定平均功率下的 ΔTIR/TOF 增益”与“同 TIR 的 photo/thermo 比值”结合起来，写出对纯光热 vs 非热过程的证据链与剩余不确定性。特别评估 TIR 是模拟表面温度（Fig2_D/E/F 的 exp-sim 混合标签）这点如何限制结论，并给出下一阶段要用功率/脉冲能量数据检验的具体预测（至少两个可证伪预测，指出若成立/不成立各意味着什么）。

写出 `submission/report.md` 本阶段部分与 `evidence/` 汇总表（同 TIR 比值表 + 各系列 Ea/R²/点数/温度范围）和可复现代码。不得混用台面温度与 TIR；不得把回归行当实验；不得外推热催化曲线；不得声称 TIR 是直接测得。
