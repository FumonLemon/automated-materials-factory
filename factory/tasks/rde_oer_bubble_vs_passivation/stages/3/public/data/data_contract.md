# 阶段 3 数据说明

来源：`Fig.3.xlsx`（sheet `Fig.3C`、`Fig.3D`）、`Fig.5.xlsx`（`Fig.5F`、`Fig.5G`）、`Fig.7.xlsx`（`Fig.7F`、`Fig.7G`、`Fig.7H`）。全部由 `evidence/architect_datasets.py` 派生，数值未改动（`longterm_trace_envelope.csv` 为分箱汇总，见下）。

## `cycle_initial_potential.csv`

源 sheet `Fig.3C`、`Fig.3D`，每个 sheet 内 RDE 与 iRDE 两组各 6 个循环，源列名均为 `Einitial(RHE) / V`。24 行：`source_panel`、`mode`（RDE / iRDE）、`cycle`（1–6）、`reported_value`（源值原样）、`source_column_label`。

- `iRDE` 在数据文件中只是标签，未展开；源数据集的 Zenodo 关键词与论文摘要（DOI 10.1021/acscatal.4c05447）表明作者使用 inverted RDE（倒置旋转圆盘电极，利用浮力移除气泡滞留）。这是文献背景，不是数据表内信息。
- **数据质量**：`Fig.3D` 的 `reported_value` 量级为 3.0×10⁻⁵ 至 2.5×10⁻⁴，与列名 `Einitial(RHE) / V`（RHE 下 OER 初始电位应为 ~1.6 V）不符；单位/物理量不明。不要把 `Fig.3D` 的绝对值当作电压计算漂移伏数；可以指出其量级异常，若讨论其相对变化须明确标注为“量纲不明下的相对量”。
- 只有 6 个点、无重复、无误差条；RDE / iRDE 的条件也没有记录。

## `eds_oxygen.csv`

源 `Fig.5F`：`t / min`（0、5、10、43、53）、`[O]EDS / wt%`、`error / wt%`，分 `catalyst-free` 与 `catalyst-coated` 两个区域。10 行：`t_min`、`region`、`O_wt_pct`、`error_wt_pct`、`source_panel`。

- sheet 内没有写明基底材料、样品数量或 EDS 取点方式。结合论文语境（Ti 基底钝化）可推测测量对象是 Ti 基底表面，但**这是推断**，报告中必须说明无法从数据文件确认区域位于哪种样品上。
- 每个时间点一个均值 + 误差，5 个时间点不是连续动力学曲线。

## `raman_gd.csv`

源 `Fig.5G`：`t / min`、`(G/D) Raman intensity / a.u.`、以及第三列。10 行：`t_min`、`region`、`GD_intensity_au`、`error_reported`、`source_panel`。

- 源表第三列表头写的是 `error / wt%`，但该表数值量级（0.003–0.025）与 G/D 比值同量级，且被标注为 Raman 强度（a.u.）；这是源文件的单位误标或模板复制痕迹。这里原样保留为 `error_reported`，不要引作 wt%。

## `longterm_trace_envelope.csv`

源 `Fig.7F`：两个体系 `ECDIrOx-Ti-iRDE` 与 `IrOxNP-Ti-iRDE`，`t / h`、`E(RHE) / V`。原表 719,836 行；这里把时间换算为 s 后分箱为包络：

- `ECDIrOx-Ti-iRDE` 用 **60 s** 箱（原轨迹 0–19.997 h，原采样约 0.1 s）；
- `IrOxNP-Ti-iRDE` 用 **1 s** 箱（原轨迹 0–0.412 h，原采样约 0.1 s）。

列：`catalyst`、`bin_width_s`、`t_s`（箱起点，s）、`n`（箱内原始点数）、`E_mean_V`、`E_min_V`、`E_max_V`。峰值与越限判断用 `E_max_V`；受分箱限制，`t_s` 的定位精度为 1 s（NP）或 60 s（ECD）。分箱宽度不同是因为两条轨迹时长差 50 倍；分析时须注明。

## `catalyst_comparison.csv`

源 `Fig.7G`（`SICPMS`）与 `Fig.7H`（`catalyst lifetime at 2 mgIrcm-2`）。2 行：`catalyst`（NP / ECD）、`sicpms`（源值原样，单位未给出）、`lifetime_h`（源值，h）。

- 每材料仅 1 个值，无重复、无误差条；`lifetime` 的定义（截止电位？何时判定失效？）与载量以外的条件未给出。
- `Fig.7F` 与 `Fig.7H` 的数值不自洽：7F 中 ECD 在 Ti-iRDE 上持续 20 h 且 E 最高仅 2.67 V，7H 却报 ECD 寿命 1.433 h（2 mgIr cm⁻²）；而 NP 在 7F 的终点 0.412 h 与 7H 的 0.4 h 接近。数据集未给出载量/判据差异，不要编造解释，应作为未解决的数据一致性问题报告。
