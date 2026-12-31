# 阶段 1 数据说明

来源：Zenodo record 12634526（DOI 10.5281/zenodo.12634526，CC-BY-4.0）主工作簿 `UiO-66 - PFAS [Batch, Trace, Kinetics, Isotherms].xlsx` 的 `Pristine vs OS Batch` 表。由 xlsx 只读派生为长表，数值未改动。

## `batch_removal.csv`

每行一个 (material, pfas)，共 24 行：4 个母体变体 × pristine/OS 涂层 × 3 种 PFAS（PFOA、PFOS、GenX）。

| 列 | 含义 |
| --- | --- |
| `material` | 源表材料名（UiO-66、UiO-66-OS、UiO-66-NO2、UiO-66-NO2-OS、UiO-66-NH2、UiO-66-NH2-OS、UiO-66-(F)4、UiO-66-(F)4-OS） |
| `parent` | 去掉 `-OS` 的母体名（派生列） |
| `coating` | `pristine` 或 `OS`（由材料名后缀派生） |
| `pfas` | PFOA / PFOS / GenX |
| `removal_fraction` | 源表 `PFOA/PFOS/GenX removed`，0–1 小数（不是百分数） |
| `sd_fraction` | 源表 `PFOA/PFOS/GenX STDEV`，0–1 小数 |

## 条件与已知限制（必须保留在报告中）

- 源汇总表没有记录接触时间、pH、离子强度、初始 PFAS 浓度、搅拌条件；这些条件**未记录**，不得从数值反推或编造。
- 去除率为单时间点批式结果，不是平衡常数或动力学常数；接近检测限时源数据含 `>0.99` 与少量负值（原始批式表中），本表是逐材料汇总值。
- 每材料每 PFAS 的 SD 来自源表；组数少（仅 3 个 PFAS），本阶段不得宣称统计显著。
- 本阶段只释放批式 3 种 PFAS 数据；痕量混合、动力学、等温线与表征数据在后续阶段加入。
- 工作簿中还有 `Pristine UiO-66 Batch`、`PDMS-UiO-66 Batch`、`OS-UiO-66 Batch` 原始行表，本阶段未公开；PDMS 涂层不在本任务主比较范围，仅在阶段 3 的孔隙/PXRD 汇总中作为对照出现。
