# 数据说明（阶段 2 新增）

## 新增文件

- `Exp2_Steady_State.csv`, `Exp3_Steady_State.csv`, `Exp4_Steady_State.csv`
  — 与阶段 1 的 `Exp1_Steady_State.csv` 完全相同的列定义与 23 点轴向网格（z, y_H2, y_CO2,
  y_CH4, y_CO, y_N2, T）。同样逐值转写自原始 txt，未做任何换算。
- `experiment_conditions.csv` — 四次实验的标称条件：
  `experiment, T_in_setpoint_K, flow_L_per_h, catalyst, gas_analysis`。

## 关于 `experiment_conditions.csv`

- 该表由 Zenodo record 17358086 的 `metadata.description`（实验列表）转录，**不是**原始 txt
  文件中的列；`T_in_setpoint_K` 是入口温度的**设定值**，不是测点读数（测量值见各稳态文件的
  `T` 列 z = 0 行，两者不必相等）。
- 流量单位为原始记录所写的 L/h；数据集未注明气体基准状态（标况或实测工况）。
- `Exp2` 与 `Exp4` 入口温度设定值相同（633 K），流量分别为 5.1 与 10.1 L/h。
- 数据集仍不含：进料配比、催化剂装量与粒径、床层长度/直径/空隙率、压力、扫描耗时、误差棒、
  y_H2O（干基/湿基口径未记录）、催化剂预处理/还原历史与 time-on-stream、四次实验是否同一装填。
