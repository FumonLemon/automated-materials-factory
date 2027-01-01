# 阶段 3：淋巴结聚合策略的敏感性——策略是否改变特征值，也改变预后排序？

公开数据（累计）：
- `data/cohort_tumor_stage1.csv`、`data/cohort_full_stage2.csv`
- `data/nodes_subanalysis.xlsx`（3 个工作表：`MergedStructure`、`LargestNode`、`NodeMaximumSUV`，各 88 行 × 118 列淋巴结特征，无缺失）
- `data/nodes_merged_structure.csv`、`data/nodes_largest_node.csv`、`data/nodes_node_maximum_suv.csv`（上述 3 表的无损 CSV 转储，内容与 xlsx 完全一致）
- `data/README.md`（列出三表列名口径、相对差定义与已知注意事项）

任务：

1. 核对三表结构与列名是否一致（行数、列数、缺失、列顺序/列集合）。说明它们与阶段 2 的 `Nodes_*` 列在命名与数量上的对应关系（去 `Nodes_` 前缀后有 38 个同名特征；其中 2 个 RLGL 列的数值口径与队列不同，其余 36 列一致），并逐列核对哪些列可用于匹配。

2. 验证三表是否按行对齐（同一行 = 同一患者），给出可核查证据。至少检查：
   - 同一行 `Stats_max` 在 `MergedStructure` 与 `NodeMaximumSUV` 是否一致；
   - 同一行 `Shape_volume` 是否满足 `MergedStructure` ≥ `LargestNode` 且 ≥ `NodeMaximumSUV`；
   - `LargestNode` 与 `NodeMaximumSUV` 整行完全相同的行数。
   结论应说明“按行逐单元格比较”是否成立、依据是什么。

3. 把 `MergedStructure` 与 262 例队列连接：用数值口径一致的 `Nodes_*` 列（去前缀后同名，逐列核对后确定列集合）逐例匹配，给出匹配到的唯一患者数、无匹配行数、多重匹配数，并说明匹配容差与匹配列集合。为匹配成功的患者附上 `Status`/`Survival`，说明该子集的例数、`Status` 构成与 `Survival` 范围/中位。

4. 量化聚合策略对**特征值**的影响：两两比较三表，逐单元格相同率、逐特征 Pearson（均值与中位数）、非相同单元格平均相对差（口径见 `data/README.md`：对每个特征先在其不相同的单元格上取 |a−b|/max(|a|,|b|) 的均值，整列无差异的特征不计入，再对特征取均值），并按特征家族（`Shape`、`Stats`、`GLCM`、`GLSZM`、`RLGL`、`IVH`）汇总，找出最敏感与最稳健的家族。

5. 量化聚合策略对**预后排序**的影响：在匹配所得的队列子集上，对三种策略分别计算至少 `RLGL_runLengthNonuniformity`、`GLCM_entrop2`、`Shape_volume`、`Stats_max`、`Shape_surfVolRatio`、`Stats_entropy` 的 `Status` AUC 与 `Survival` Spearman；比较同一特征在三种策略下的数值差异；再计算 118 个特征 AUC 在策略两两之间的 Spearman 相关，以及各策略下 |AUC−0.5| 前 10 特征的重叠数，判断“特征排序”是否随策略改变（子集较小，结论须标注为探索性）。

6. 核对 `Shape_volumeNumber` 的含义：该列在 `MergedStructure` 与队列 `Nodes_Shape_volumeNumber` 是否相同？在 `LargestNode` / `NodeMaximumSUV` 中同一患者是否仍相同？据此判断它能否作为患者级“受累淋巴结个数”跨策略解释，并说明可接受与不可接受的表述（不得跨聚合策略比较该列，也不得把它当作跨策略不变的患者级计数）。

7. 给出最终综合判断：结合阶段 1–3，回答“转移淋巴结 PET 影像组学是否提供独立于原发肿瘤的预后信号”；聚合策略敏感性对结论与后续建模有何约束；明确本数据的限制（开发队列、无外部验证、无删失定义、无多变量 C-index 复现、匹配子集较小且有部分行未匹配、`Shape_volumeNumber` 跨策略不可比）。

产物：在阶段 1–2 基础上，新增至少 3 张证据 CSV（三表两两一致性总表、按特征家族与逐特征的不稳定性表、三策略下预后指标对照表）、可复现代码与包含最终结论的报告。
