# 数据说明（截至阶段 2）

在阶段 1 的 `capacity_plateau.csv`、`shuttle_current.csv` 基础上新增以下三个文件（数值逐字取自 `source_data/`，派生脚本 `evidence/architect_datasets.py`）：

## resistance_10_70dod.csv（102 行，源 `VZ1_035_021_CVUT_D_0007_v1.txt`）

| 列 | 含义 |
|---|---|
| condition | 条件标签 |
| cycles | 圈号（每 20 圈） |
| r10_mean / r10_errbar | 10 % DOD 电阻 Mean/Errorbar |
| r70_mean / r70_errbar | 70 % DOD 电阻 Mean/Errorbar |

**单位未公开**（示例 EIS 谱图轴标 mΩ，但本表本身未标）；errorbar 定义未公开。

## eis_resistance_temperature.csv（28 行，源 `VZ1_035_021_CVUT_D_0008_v1.txt`）

条件为 5 个温度；列为 `cycles`，随后 `dod15_re / dod15_rint / dod15_rct / dod15_rdiff` 与 `dod70_re / dod70_rint / dod70_rct / dod70_rdiff`。

- 源表头写 **DOD15 / DOD70**（不是 10 %/70 % DOD）；与 0007 的 10 %/70 % DOD 不可视为同一测量条件。
- 采样圈稀疏：10 °C 0/20/40/80；20 °C 0/20/40/60/80/100；30 °C 0/20/40/60/80/100；40 °C 0/20/40/60；50 °C 0/10/40/50/60/70/80/100（缺 20/30）。
- 无电芯标签；单位未公开。
- 个别条件的 Rdiff70 / Rint70 序列中可能存在局部异常点（含起点近零），需自行识别并在报告中说明处理方式，不要直接当物理变化。
- 条件块之间可能存在数值完全相同的重复测试，需自行核对。

## eis_resistance_current.csv（19 行，源 `VZ1_035_021_CVUT_D_0009_v1.txt`）

条件为 5 个倍率（`0.1C/0.2C`、`0.1C/0.5C`、`0.1C/1C`、`0.2C/0.2C`、`0.3C/0.2C`），列结构同上（DOD15 / DOD70）。采样圈：0.1C/0.2C 0–100（同 30 °C）；0.1C/0.5C 0–40；0.1C/1C 0–60；0.2C/0.2C 0–40；0.3C/0.2C 0–20。无电芯标签，单位未公开。

## 已知缺口（阶段 2）

- resistance/EIS 单位未公开；等效电路由作者拟合，无 DRT/独立扩散测量。
- 0008/0009 无电芯标签，无法判断是单电芯、均值还是单次拟合。
- 0007 的 0.1C/0.5C 数据止于 100 圈而容量表到 160 圈；40 °C EIS 止于 60 圈。
