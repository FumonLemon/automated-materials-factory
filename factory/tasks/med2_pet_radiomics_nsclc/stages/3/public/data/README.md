# 阶段 3 数据说明

新增文件：
- `nodes_subanalysis.xlsx`：原始工作簿（来自 Dryad/Zenodo 源数据，未修改），含 3 个工作表
- `nodes_merged_structure.csv`、`nodes_largest_node.csv`、`nodes_node_maximum_suv.csv`：上述 3 表的无损 CSV 转储（表头 = 第 1 行，88 行数据）

| 工作表 / CSV | 行 × 列 | 含义 |
| --- | --- | --- |
| `MergedStructure` / `nodes_merged_structure.csv` | 88 × 118 | 将同例所有转移淋巴结合并为一个结构后提取的特征 |
| `LargestNode` / `nodes_largest_node.csv` | 88 × 118 | 取体积最大淋巴结提取的特征 |
| `NodeMaximumSUV` / `nodes_node_maximum_suv.csv` | 88 × 118 | 取 SUV 最高淋巴结提取的特征 |

列名去掉 `Nodes_` 前缀后为 118 个淋巴结特征（`Shape_*`、`Stats_*`、`GLCM_*`、`GLSZM_*`、`RLGL_*`、`IVH_*`），无缺失。

## 注意事项（口径与已知陷阱）

- **无患者 ID 列**：三表都没有 `ID` 列，也没有 `Status`/`Survival` 列；因此不能直接 join。但可以逐列核对三表之间、以及它们与阶段 2 `cohort_full_stage2.csv` 的 `Nodes_*` 列（去前缀后 38 个同名特征）的数值是否一致，再用数值口径一致的列做“逐例精确匹配”；同名不等于同口径（例如部分 `RLGL_*` 列在队列表与聚合表中取值量纲不同），匹配前必须逐列比对。
- **三表是否按行对齐**：结构上 `MergedStructure` 是“所有淋巴结的合并结构”，`LargestNode` / `NodeMaximumSUV` 只取单个节点，因此可以用同一行上的 `Stats_max`、`Shape_volume` 等关系去验证行序是否对应同一患者；不要把“无 ID”直接等同于“无法对齐”。
- **`Shape_volumeNumber` 不能默认当“患者级淋巴结个数”跨策略使用**：该列在 `MergedStructure` 与队列 `Nodes_Shape_volumeNumber` 上一致（其取值 1–16、均值 3.04，符合受累淋巴结个数）；但在 `LargestNode` / `NodeMaximumSUV` 中，同一患者该列常与 `MergedStructure` 不同（多数为 1，也有 >1）。使用前必须说明它随聚合策略变化，不可跨策略比较，也不可用它代表患者级受累淋巴结计数。
- **相对差口径**（阶段 3 一致性表使用）：对每个特征，先在其数值不相同的单元格上取 `|a−b| / max(|a|,|b|)` 的均值（整列完全相同、无非相同单元格的特征不计入）；再对 118 个特征取均值。不要用“把相同单元格记为 0”或“把所有非相同单元格合并求均值”的替代口径，数值会不同。
- **无采集/单位说明**：源数据未提供体积与 SUV 的单位、PET 采集与重建参数、分割软件版本；绝对体积/SUV 只做相对比较，不要做临床阈值解释。

来源同阶段 1（Carvalho 等，PLoS ONE 2018；Dryad 10.5061/dryad.752153b / Zenodo 4944122，CC0-1.0）。CSV 转储由 `evidence/` 脚本从 xlsx 直接导出，数值未修改。
