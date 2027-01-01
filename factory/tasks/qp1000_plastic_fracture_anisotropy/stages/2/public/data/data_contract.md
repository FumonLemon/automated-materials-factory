# 数据契约 — 阶段 2：Lankford r 值

文件：`lankford_r.csv`（79 数据行、16 列）。

## 来源

原始文件 `source_data/QP1000_Uniaxial_Biaxial_Strain_Stress_R.csv` 的第 14–29 列（原始列名在 30 列表中重复出现 `RD_True_Pl_Strain` 等 4 个应变名）。由 `evidence/architect_datasets.py` 取出这 16 列，仅做两件事：
1. 删除 4 个全空行（原始 647 行中 r 块只占前 79 行）；
2. 把重复的应变列名 `<方向>_True_Pl_Strain` 重命名为 `<方向>_R_Strain`（`RD/DD/TD/Biaxial`）。
数值未改、未插值、未平滑。

## 字段

| 列 | 含义 | 单位 |
| --- | --- | --- |
| `RD_R_Strain` | r 评估用真塑性应变（非阶段 1 单轴塑性应变） | − |
| `RD_R_Value` | RD 方向 Lankford r 值 | − |
| `RD_R_Value_Err_Low`, `RD_R_Value_Err_Upp` | r 值的下/上误差列 | − |
| `DD_R_Strain`, `DD_R_Value`, `DD_R_Value_Err_Low`, `DD_R_Value_Err_Upp` | DD 方向同上 | − |
| `TD_R_Strain`, `TD_R_Value`, `TD_R_Value_Err_Low`, `TD_R_Value_Err_Upp` | TD 方向同上 | − |
| `Biaxial_R_Strain`, `Biaxial_R_Value`, `Biaxial_R_Value_Err_Low`, `Biaxial_R_Value_Err_Upp` | 双轴块，口径未记录 | − |

## 已知限制（使用前必读）

- 各方向块长度不同（RD 79、DD 78、TD 72、Biaxial 71），行号不共享；必须按方向取列后剔除空值。
- r 块应变范围：RD/DD/TD 约 0.01–0.17，Biaxial 约 0.05–0.40（每方向 71–79 点），与阶段 1 单轴 `True_Pl_Strain` 数值不同；不能混用。
- 误差列中存在 Low > Upp 的行；仅作量级参考，不要当严格置信区间。
- `Biaxial_R_Value` 在数据文件/README 中没有定义公式；不可直接等同 Hill48 的 r 参数。
- 无重复测量、无 45° 以外的 r 值、无 EBSD/织构、无 Q&P 980。
