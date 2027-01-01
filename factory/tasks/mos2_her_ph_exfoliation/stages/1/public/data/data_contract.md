# 阶段 1 数据说明

来源：Zenodo record 14439034（DOI 10.5281/zenodo.14439034，CC-BY-4.0）中的 `data_dichalkogenidy/Elektrochemie/`，具体为六个 LSV 汇总文件：
`Kyselé/Přehled_LSV_Bulk+A_acid.csv`、`Kyselé/Přehled_LSV_Bulk+B_acid.csv`、
`Neutrální/SérieA+bulk_přehled_LSV_neutral.csv`、`Neutrální/SérieB+bulk_přehled_LSV_neutral.csv`、
`Zásadité/SérieA+bulk_přehled_LSV_zásada.csv`、`Zásadité/SérieB+bulk_přehled_LSV_zásada.csv`。

`lsv_metrics.csv` 由 `evidence/architect_datasets.py` 从上述文件派生（脚本位于 forge 工作区的 `evidence/`，不随题包公开）。原文件是分号分隔、首行为样品名、次行为 `V;µA` 列对的横向多列块；派生时逐个列块解析 (V, i)，跳过无法解析为数字的单元格，未做平滑、未改数值。

## 样品标签

源表头写的是 `Bulk_acid` / `Platina_acid` / `GC_elektroda` / `2AV_acid` / `3AV_acid` / `4AV_acid`（B 文件用 `2BV` 等），中性文件里还有拼写异常 `Bulk_neutral?`、`2AV_neutal`。`sample` 列已归并为 `Bulk`、`Pt`、`GC`、`2A`、`2B`、`3A`、`3B`、`4A`、`4B`。

A/B 两个文件都含 `Bulk`（以及各自有的 `Pt`/`GC` 对照）；这几种共用样品在 A、B 文件中数值完全相同，派生时只保留一行（脚本内有断言检查两份副本一致）。因此 `lsv_metrics.csv` 共 26 行：酸 8 行（7 个材料样品 + Pt），中性 9 行（+Pt、GC），碱 9 行（+Pt、GC）。

## `lsv_metrics.csv` 列

| 列 | 含义 |
| --- | --- |
| `ph` | `acid` / `neutral` / `basic`，分别对应源目录 `Kyselé` / `Neutrální` / `Zásadité` |
| `sample` | 样品代码（见上） |
| `source_file` | 该行取数的源文件名 |
| `n_points` | 该列块中有效 (V, i) 点数 |
| `E_min_V` / `E_max_V` | 该次扫描的最小 / 最大电位（仪器原始参比，单位 V，未换算 RHE） |
| `i_at_ref_uA` | 在 pH 对应参考电位处的线性插值电流（µA）：酸 −0.50 V、中性 −1.00 V、碱 −1.20 V |
| `i_max_uA` | 该次扫描中电流的最小值（最负，µA） |
| `E_at_i_max_V` | 上述 `i_max_uA` 出现的电位 |
| `E_at_i_le_-100uA_V` | 电流首次达到 ≤ −100 µA 时**最高的**电位（扫描从 0 V 向负扫）；从未达到则为空 |
| `E_at_i_le_-500uA_V` | 同上，阈值 −500 µA；从未达到则为空 |

## 原始数据保留的特征（不要悄悄丢弃）

- 电位窗按 pH 不同：酸约 −0.902…0 V、中性 −1.402…0 V、碱 −1.600…0 V；Pt 扫描窗更短（酸 −0.530…0 V、碱 −1.466…0 V，点数 108 / 297 而非 183 / 324），GC 与 Pt 的缺失单元格已在源文件里存在。
- 多数样品的 `i_max_uA` 出现在扫描窗的负端（`E_at_i_max_V = E_min_V`），即电流终点截断；只有酸中 3A 在窗口内部出现电流峰。比较 |i_max| 时必须说明这一点。
- 电位是仪器参比，不是 RHE；数据集中没有扫描速率、电极几何面积、催化剂负载量、电解液浓度、参比电极型号、iR 补偿信息。电流为原始 µA，未按面积/质量归一。
- Pt 在酸中 `i_at_ref_uA` 约 −3118 µA 且在整个 108 点窗口内基本平顶（`i_max_uA` = −3118.1），提示约 3.1 mA 量级的限流/合规电流，不能当作 Pt 的真实 HER 活性；GC（只出现在中性与碱性汇总文件中）电流仅 −4.6 / −7.5 µA（`i_at_ref_uA`）、`i_max_uA` −14.5 / −17.0 µA，可作为背景对照。
- 每个 (ph, sample) 只有一次 LSV，没有重复电极，不能做统计推断（不得声称“显著”）。
