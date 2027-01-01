# 数据说明（截至阶段 3）

在阶段 1–2 全部文件基础上新增以下三个文件（数值逐字取自 `source_data/`，派生脚本 `evidence/architect_datasets.py`）：

## dv_peaks.csv（203 行，源 `VZ1_035_021_CVUT_D_0005_v1.txt`）

| 列 | 含义 |
|---|---|
| condition | 条件标签 |
| cell | `Cell1` / `Cell2` |
| cycles | 圈号 |
| peak_position | dV 峰位置（由数值范围 ~2.33–2.42 推断单位为 V，ReadMe 未明说） |
| peak_height | 峰高（**单位未公开**） |
| peak_width | 峰宽（**单位未公开**） |

- 这是数据集中唯一带电芯标签（Cell1/Cell2，每条件 2 块）的表；各条件/电芯的序列长度可能不平衡，需自行核对。
- 条件块之间可能存在数值完全相同的重复测试，需自行核对。

## eis_example_spectrum.csv（51 行，源 `VZ1_035_021_CVUT_D_0002_v1.txt`）

列：`exp_re_mohm`、`exp_neg_im_mohm`、`fit_re_mohm`、`fit_neg_im_mohm`（源表头为 `Re(Z) [mΩ]`、`-Im(Z) [mΩ]`，源文件为 latin-1 编码，此处将 Ω 写成 `mohm`）。单条示例谱，无温度/DOD/圈号/电芯标签。

## dv_dq_example.csv（1,120 行，源 `VZ1_035_021_CVUT_D_0004_v1.txt`）

列：`voltage_V`、`capacity_norm`、`dq_dv`。源表头 `dQ/dV [V/Ah]`（ReadMe 也写 `dQ/dV [V/Ah]`），原样保留，不做单位换算。单条示例充电曲线，无温度/圈号/电芯标签。

## 未公开的源文件

- `VZ1_035_021_CVUT_D_0001_v1.txt`（2.16 MB 原始电压–时间循环/RPT 曲线，80,173 行）未放入公开数据：它不含任何条件/电芯标签，且右侧两列是左侧前 29,656 行的精确副本，仅可作覆盖性说明，不作为条件级证据；原始文件仍在 `source_data/` 可追溯。

## 已知缺口（阶段 3）

- DV 峰 height/width 单位未公开；只给出峰位、高度、宽度，无峰拟合残差；40 °C Cell1 与 Cell2 截断不一致，0003 容量表 40 °C 只到 100 圈。
- 示例 EIS/充电曲线无条件标签，不能归因到某一条件，也不能当拟合误差统计。
- 无 post-mortem/SEM/XPS、无电解液/硫利用率、无循环后表征。
