# 数据契约 — 阶段 1：单轴/双轴流动曲线

文件：`uniaxial_biaxial_flow.csv`（647 数据行、14 列）。

## 来源

原始文件 `source_data/QP1000_Uniaxial_Biaxial_Strain_Stress_R.csv`（Zenodo 14609769，30 列、647 行）。由 `evidence/architect_datasets.py` 只取第 0–13 列（原始列名前 14 个），数值未改、未插值、未平滑、未重排；原始行末个别空白保留。原始文件该 14 列块的尾部有 4–16 行空白（RD/DD/TD 工程块长度不同）。

## 字段

| 列 | 含义 | 单位 |
| --- | --- | --- |
| `RD_Eng_Strain_%`, `RD_Eng_Stress_MPa` | RD（轧向）工程应变/工程应力 | %, MPa |
| `DD_Eng_Strain_%`, `DD_Eng_Stress_MPa` | DD（对角 45°）工程应变/应力 | %, MPa |
| `TD_Eng_Strain_%`, `TD_Eng_Stress_MPa` | TD（横向）工程应变/应力 | %, MPa |
| `RD_True_Pl_Strain`, `RD_True_Stress_MPa` | RD 真塑性应变/真应力 | −, MPa |
| `DD_True_Pl_Strain`, `DD_True_Stress_MPa` | DD 真塑性应变/真应力 | −, MPa |
| `TD_True_Pl_Strain`, `TD_True_Stress_MPa` | TD 真塑性应变/真应力 | −, MPa |
| `Biaxial_True_Pl_Strain`, `Biaxial_True_Stress_MPa` | 双轴（胀形）真塑性应变/真应力 | −, MPa |

## 已知限制（使用前必读）

- 表为多块合并：某方向列只在其自身数据块长度内有值，之后为空；不同方向行号不对应同一试样时刻，**按列名取列后各自剔除空值**，不要按行强行对齐。
- 应变列存在小幅非单调数字噪声（末位舍入），插值前需按应变排序。
- 只含 QP1000；数据集标题提到的 Q&P 980、平面应变数据不在文件中。
- 每个方向只有 1 条曲线，无重复/误差条；无试样尺寸、无 DIC、无显微组织。
- 原始文件的另 16 列（Lankford r 块，含重复表头）不在本阶段公开，阶段 2 提供。
