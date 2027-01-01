# 验收条件

所有数字要求可由 `stages/{1,2,3}/public/data/*` 复算；报告中每个数字须注明来源文件与计算口径（AUC 方向、Spearman、偏相关/分层方式）。允许等价实现（如对称 AUC 与直接 AUC 并列说明），但关键数值须一致。

## 结构产物

- [ ] 报告覆盖三个阶段，含可复现代码（脚本可读取 public 数据重跑）与至少 6 张证据 CSV：队列概况、77 个肿瘤特征 AUC/Spearman、39 个淋巴结特征 AUC/Spearman、相关/共线性（含 `Volume` 核查）、偏相关与分层 AUC、聚合一致性总表与按家族不稳定性表。
- [ ] 阶段 1 产物仅使用 `cohort_tumor_stage1.csv`（不得出现 `Nodes_*`、`Volume` 或聚合表内容）。
- [ ] 阶段 2 产物在阶段 1 基础上新增淋巴结特征、`Volume` 核查与独立性分析，全部基于 `cohort_full_stage2.csv`。
- [ ] 阶段 3 产物新增三表结构核对、行对齐证据、与 262 例队列的匹配及 78 例子集、特征值与预后排序的一致性分析、家族比较，并给出综合结论与局限。
- [ ] 数据文件未被修改（哈希/行数一致）；不出现任何占位符或编造数值。

## 阶段 1 必达数值

- [ ] 队列 262 例；`Status` 1=189、0=73；`Survival` 中位 1.54（0.01–8.14）；按 Status 中位 1.00 vs 3.37。
- [ ] 最佳原发肿瘤直接 AUC：`Tumor_Stats_uniformity` ≈0.5508（Spearman ≈−0.021）；对称最佳 `Tumor_Stats_md`（AUC≈0.4391，对称≈0.5609）；肿瘤特征 Spearman 全距约 −0.102 至 +0.081。
- [ ] 明确指出原发肿瘤单变量区分力弱（最佳 AUC≈0.55，绝大多数特征接近随机），不能支撑单独预后判断。

## 阶段 2 必达数值

- [ ] 淋巴结最佳 AUC：`Nodes_RLGL_runLengthNonuniformity` ≈0.6241（Spearman ≈−0.2865）；其后 `Nodes_GLCM_entrop2` ≈0.6172、`Nodes_Shape_volume` ≈0.6164；`Nodes_Stats_max` ≈0.5822；`Nodes_Shape_volumeNumber` ≈0.4712（无判别力）。
- [ ] 肿瘤 vs 淋巴结体积 Pearson r≈−0.044；最大 SUV r≈0.241；淋巴结体积 vs 个数 r≈0.117（Pearson/Spearman 口径须注明）。
- [ ] 发现 `Volume` = `Tumor_Shape_volume` + `Nodes_Shape_volume`（最大绝对差 ~5×10⁻⁸），并指出其不是独立测量（AUC≈0.5989）。
- [ ] 控制肿瘤体积后淋巴结信号保留：偏 Spearman（`Nodes_RLGL_runLengthNonuniformity` 与 Survival）≈−0.2962；`Nodes_Shape_volume` ≈−0.2725；`Nodes_GLCM_entrop2` ≈−0.2568（允许控制方式等价但须说明）。
- [ ] 分层 AUC 说明衰减：按肿瘤体积三分位，`Nodes_RLGL_runLengthNonuniformity` ≈0.698 / 0.625 / 0.508（允许分层边界不同，但须显示高肿瘤体积层内接近随机）。
- [ ] 明确 AUC≈0.62 为单变量效应，不等同论文多变量 C-index，且无删失/事件定义不可做正式 Cox/时间依赖 AUC。

## 阶段 3 必达数值

- [ ] 三表各 88 行 × 118 列、0 缺失、列名与列序一致；与队列 `Nodes_*` 去前缀后有 38 个同名特征，其中 36 列数值口径一致、2 个 RLGL 列（`RLGL_grayLevelNonuniformity`、`RLGL_runLengthNonuniformity`）不同。
- [ ] 给出三表按行对齐的证据：`Stats_max` 在 Merged 与 MaxSUV 逐行相等 88/88；`Merged.Shape_volume` ≥ `LargestNode.Shape_volume` 且 ≥ `NodeMaximumSUV.Shape_volume`（88/88）；`LargestNode` 与 `NodeMaximumSUV` 整行完全相同 56/88 行。
- [ ] 队列匹配：用 36 个口径一致的共用列逐例匹配，88 行中 78 行匹配到唯一队列患者、10 行无匹配、0 多重匹配；78 例子集 `Status` 1=57、0=21，`Survival` 0.09–6.17、中位 1.59。
- [ ] 相同率：Largest vs MaxSUV 6,703/10,384 ≈64.55%；Largest vs Merged 768/10,384 ≈7.40%；MaxSUV vs Merged 911/10,384 ≈8.77%。
- [ ] 特征 Pearson 均值 ≈0.852 / 0.827 / 0.837（中位≈0.926 / 0.932 / 0.945）；非相同单元格平均相对差 ≈0.373 / 0.237 / 0.227（口径：对每个特征先在其数值不相同的单元格上取 |a−b|/max(|a|,|b|) 均值、整列无差异的特征不计入，再对 118 个特征取均值；口径须在报告注明）。
- [ ] 家族层面指出 `Shape` 与 `GLSZM` 最不稳定（最低 Pearson 分别低至约 −0.013 / −0.130 / 0.115 / −0.041），`IVH`/`Stats`/`RLGL` 相对稳健（均值 r≈0.87–0.92）。
- [ ] 78 例子集上的三策略预后指标（`Status` AUC / `Survival` Spearman）至少给出：`RLGL_runLengthNonuniformity` ≈0.593/0.571/0.493（Merged/Largest/MaxSUV）、`GLCM_entrop2` ≈0.627/0.588/0.611、`Shape_volume` ≈0.574/0.573/0.637、`Stats_max` ≈0.590/0.601/0.590；118 个特征 AUC 的跨策略 Spearman ≈0.757（Merged–Largest）/ 0.559（Merged–MaxSUV）/ 0.621（Largest–MaxSUV），各策略 |AUC−0.5| 前 10 特征两两重叠 0/10。须标注为 78 例探索性结果。
- [ ] `Shape_volumeNumber`：在 MergedStructure 与队列 `Nodes_Shape_volumeNumber` 一致（78/78 匹配行），但在 Largest/MaxSUV 下同一患者常不同（Merged vs Largest 仅 9/88 相同、Merged vs MaxSUV 仅 5/88 相同）；明确它不可跨策略当作患者级“受累淋巴结个数”比较。
- [ ] 最终结论同时满足：(a) 淋巴结单变量信号点估计高于原发肿瘤且大致独立于肿瘤体积（未做多重比较校正/置信区间）；(b) 效应量中等、高肿瘤负荷层衰减、无外部验证与多变量建模；(c) 聚合策略改变特征值也改变 78 例子集上的单特征预后指标与特征排序，建模须固定聚合策略，且 78/88 匹配、10 行无匹配，不能宣称策略优劣。
