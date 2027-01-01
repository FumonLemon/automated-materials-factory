# 参考答案（私有）

Leak marker: `NSCLC_PET_NODE_REF_7Q2M9`

数据：Carvalho 等（PLoS ONE 2018;13(3):e0192859；DOI 10.1371/journal.pone.0192859）淋巴结阳性 NSCLC 开发队列，Dryad 10.5061/dryad.752153b / Zenodo 4944122，CC0-1.0。所有数值可由 `stages/{1,2,3}/public/data/` 复算（见 `verify_reference.py`，覆盖主要数值）。

## 阶段 1：原发肿瘤单特征（`cohort_tumor_stage1.csv`，262 行 × 79 列）

- 队列：262 例；`Status=1` 189 例、`Status=0` 73 例；`Survival` 范围 0.01–8.14 年、中位 1.54；按 Status 分层中位：Status=1 为 1.00（0.01–6.39），Status=0 为 3.37（2.01–8.14）。
- 77 个 `Tumor_*` 特征单特征 AUC 全距约 0.4391–0.5508；最佳直接判别 `Tumor_Stats_uniformity` AUC **0.5508**、Spearman **−0.0211**；最佳对称判别 `Tumor_Stats_md` AUC 0.4391（对称 0.5609）；与生存 Spearman 全距仅 −0.102（`Tumor_Shape_maxDiameter3D`）至 +0.0806（`Tumor_RLGL_runPercentage`）。
- 77 个特征中 25 个 |AUC−0.5|≥0.05（即多数特征接近随机）；直接 AUC 第二名 `Tumor_Shape_maxDiameter3D` 0.5479（Spearman −0.102）。
- 结论：原发肿瘤单变量影像组学在本队列中判别力很弱（最佳 AUC≈0.55，生存相关 |ρ|≤0.10），不足以支撑单独预后判断。后续需要淋巴结特征、整体负荷与聚合策略信息。

## 阶段 2：加入淋巴结特征（`cohort_full_stage2.csv`，262 行 × 119 列）

**淋巴结单特征（39 个 `Nodes_*`）最佳**：

| 特征 | AUC (Status=1) | Spearman(Survival) |
| --- | ---: | ---: |
| `Nodes_RLGL_runLengthNonuniformity` | **0.6241** | **−0.2865** |
| `Nodes_GLCM_entrop2` | 0.6172 | −0.2542 |
| `Nodes_Shape_volume` | 0.6164 | −0.2630 |
| `Nodes_GLCM_sumAvg` | 0.6066 | −0.2292 |
| `Nodes_Stats_max` | 0.5822 | −0.2282 |
| `Nodes_Shape_volumeNumber`（淋巴结个数） | 0.4712 | −0.1097 |
| `Volume`（整体负荷） | 0.5989 | −0.2210 |

- 淋巴结最佳 AUC 0.6241 的点估计高于肿瘤最佳 0.5508（Δ≈0.073，未做多重比较校正或置信区间，属探索性比较）；最高对称判别为 `Nodes_Shape_surfVolRatio`（AUC 0.3639，方向为低值对应 Status=1，对称 0.6361）。
- 肿瘤 vs 淋巴结：体积 Pearson r = **−0.044**（Spearman −0.124，几乎独立）；最大 SUV Pearson r = **0.241**（Spearman 0.257）；淋巴结体积 vs 个数 Pearson r = 0.117（Spearman 0.267）。
- `Volume` 的精确定义可复算：**`Volume` = `Tumor_Shape_volume` + `Nodes_Shape_volume`**（262 例最大绝对差 ≈5.0×10⁻⁸，浮点舍入级别）。因此 `Volume` 不是独立测量，而是两者之和；其 AUC 0.5989 介于两者之间，不能作为“独立于两者”的证据。
- 控制原发肿瘤体积 `Tumor_Shape_volume` 的偏 Spearman（与 `Survival`）：`Nodes_RLGL_runLengthNonuniformity` **−0.2962**、`Nodes_Shape_volume` **−0.2725**、`Nodes_GLCM_entrop2` **−0.2568**（控制 `Volume` 后分别为 −0.2233 / −0.1953 / −0.2083）——淋巴结信号不是肿瘤体积的代理。
- 按肿瘤体积三分位（按 `Tumor_Shape_volume` 排序三等分，每组 88/87/87）分层 AUC 显示衰减：`Nodes_RLGL_runLengthNonuniformity` T1 **0.698** / T2 **0.625** / T3 **0.508**；`Nodes_Shape_volume` 0.699 / 0.614 / 0.493；`Nodes_GLCM_entrop2` 0.668 / 0.635 / 0.520。高肿瘤体积层内淋巴结信号接近随机。
- 结论：淋巴结特征提供优于原发肿瘤、且大致独立于原发肿瘤体积的单变量信号；但效应量中等（AUC≈0.62，|ρ|≈0.29），高肿瘤负荷层内衰减，且为单变量分析，不等同论文的 LASSO/Cox C-index（论文报告肿瘤 0.53、淋巴结 0.62、联合 0.62；外部验证 0.54/0.56/0.59）。

## 阶段 3：聚合策略敏感性与预后排序（`nodes_subanalysis.xlsx` / 3 个派生 CSV）

- 三表均为 88 行 × 118 列、0 缺失、列名与列序一致；列名为 118 个去前缀淋巴结特征（`Shape`/`Stats`/`GLCM`/`GLSZM`/`RLGL`/`IVH`）。与阶段 2 CSV 的 39 个 `Nodes_*` 列按“去 `Nodes_` 前缀”比对有 **38 列同名**；CSV 的 `Nodes_Stats_peak` 在聚合表中无同名列，聚合表另含 80 个 CSV 中没有的特征列（含全套 `GLSZM_*`、`IVH_AVRI/RVRI/TLGRI`、`Shape` 变体等）。同名的 38 列中有 **36 列数值口径与队列一致**，2 个 RLGL 列（`RLGL_grayLevelNonuniformity`、`RLGL_runLengthNonuniformity`）不同（例：merged 第 1 行 `RLGL_runLengthNonuniformity`=0.6998，队列第 1 例 `Nodes_RLGL_runLengthNonuniformity`=195.34）。

### 行对齐与队列匹配

- **三表按行对齐（同一行 = 同一患者）**：`MergedStructure` 与 `NodeMaximumSUV` 的 `Stats_max` 逐行全部相等（88/88）；同一行 `MergedStructure.Shape_volume` ≥ `LargestNode.Shape_volume` 且 ≥ `NodeMaximumSUV.Shape_volume`（88/88）；`LargestNode` 与 `NodeMaximumSUV` 有 **56/88 行 118 列整行完全相同**（这些患者的最大体积淋巴结恰为最高 SUV 淋巴结）。因此按行逐单元格比较成立。
- **`MergedStructure` 与 262 例队列可匹配**：用 36 个口径一致的共用列逐例精确匹配（相对容差 1e-7），88 行中 **78 行**匹配到唯一队列患者、**10 行**无匹配（merged 第 7/10/11/21/25/33/64/70/82/85 行）、0 多重匹配。即队列的 `Nodes_*` 特征来自 `MergedStructure` 策略，78/88 例可逐例还原到 `Status`/`Survival`。
- 78 例匹配子集：`Status` 1=57、0=21；`Survival` 0.09–6.17、中位 1.59。

两两一致性（10,384 个单元格 = 88×118）：

| 比较 | 相同单元格 | 相同率 | 非相同单元格平均相对差 | 特征 Pearson 均值 | 特征 Pearson 中位数 |
| --- | ---: | ---: | ---: | ---: | ---: |
| LargestNode vs NodeMaximumSUV | 6,703 | **64.55%** | 0.373 | 0.8522 | 0.926 |
| LargestNode vs MergedStructure | 768 | **7.40%** | 0.237 | 0.8265 | 0.932 |
| NodeMaximumSUV vs MergedStructure | 911 | **8.77%** | 0.227 | 0.8370 | 0.945 |

（相对差口径：对每个特征，先在其数值不相同的单元格上取 |a−b|/max(|a|,|b|) 的均值，整列无差异的特征不计入；再对 118 个特征取均值。若改用“相同单元格记 0”口径则第三行为 0.223。）

按特征家族的平均 Pearson（括号内为该家族最低特征 r）：

| 家族 (列数) | Largest vs MaxSUV | Largest vs Merged | MaxSUV vs Merged |
| --- | --- | --- | --- |
| Shape (13) | 0.849 (0.571) | **0.622 (−0.013)** | **0.602 (−0.130)** |
| Stats (16) | 0.890 (0.572) | 0.872 (0.416) | 0.911 (0.483) |
| GLCM (22) | 0.790 (0.330) | 0.845 (0.483) | 0.846 (0.324) |
| GLSZM (11) | **0.794 (0.568)** | **0.641 (0.115)** | **0.603 (−0.041)** |
| RLGL (11) | 0.807 (0.696) | 0.915 (0.833) | 0.870 (0.776) |
| IVH (45) | 0.895 (0.470) | 0.884 (0.474) | 0.923 (0.699) |

- 结论：三表整体相关不低（均值 r≈0.83–0.85），但逐单元格一致率很低（7.4%–64.6%），说明“同一患者、同一特征”的数值随聚合策略显著改变；`Shape` 与 `GLSZM` 家族最不稳定（最低 Pearson 低至 −0.13），`IVH`/`Stats`/`RLGL` 相对稳健。

### 预后排序对聚合策略的敏感性（78 例匹配子集，探索性）

在 78 例可匹配患者上分别计算三种策略下代表特征的 `Status` AUC 与 `Survival` Spearman：

| 特征 | Merged AUC / ρ | Largest AUC / ρ | MaxSUV AUC / ρ |
| --- | ---: | ---: | ---: |
| `RLGL_runLengthNonuniformity` | 0.593 / −0.186 | 0.571 / −0.124 | **0.493** / −0.138 |
| `GLCM_entrop2` | 0.627 / −0.206 | 0.588 / −0.171 | 0.611 / −0.151 |
| `Shape_volume` | 0.574 / −0.128 | 0.573 / −0.137 | **0.637** / −0.115 |
| `Stats_max` | 0.590 / −0.192 | 0.601 / −0.167 | 0.590 / −0.192 |
| `Shape_surfVolRatio` | 0.390 / +0.139 | 0.435 / +0.180 | 0.370 / +0.150 |
| `Stats_entropy` | 0.619 / −0.202 | 0.595 / −0.156 | 0.598 / −0.176 |
| `Shape_volumeNumber` | 0.429 / −0.174 | 0.508 / −0.046 | 0.459 / +0.086 |
| `RLGL_runPercentage` | 0.590 / −0.194 | 0.566 / −0.118 | 0.490 / −0.134 |

- 118 个特征 `Status` AUC 的跨策略 Spearman：Merged vs Largest **0.757**、Merged vs MaxSUV **0.559**、Largest vs MaxSUV **0.621**；各策略 |AUC−0.5| 前 10 特征两两重叠 **0/10**。各策略最强单特征：Merged `GLCM_maxProb` AUC 0.354（对称 0.646）、Largest `IVH_RVRI_60` 0.371、MaxSUV `GLSZM_highIntensityLargeAreaEmphasis` 0.698。
- 解读：同一患者的特征值随聚合策略改变（单元格一致率 7.4%–64.6%），并改变单特征预后指标（如 `RLGL_runLengthNonuniformity` AUC 0.593→0.571→0.493，`Shape_volume` 0.574→0.573→0.637）与特征排序（AUC 秩相关仅 0.56–0.76，前 10 无重叠）。因此要固定聚合策略；但子集仅 78 例（且 10 行无法匹配），以上为探索性描述，不构成外部验证或正式多变量结论。

### `Shape_volumeNumber` 的核对

- 该列在 `MergedStructure` 与队列 `Nodes_Shape_volumeNumber` 完全一致（匹配的 78/78 行），分布 1–16、均值 3.04，可在 MergedStructure 口径下解释为“受累淋巴结个数”。
- 但在 `LargestNode` / `NodeMaximumSUV` 中同一患者的该列不同：Merged vs Largest 仅 **9/88** 相同、Merged vs MaxSUV 仅 **5/88** 相同（Largest 有 68/88 为 1、MaxSUV 有 73/88 为 1）。因此它是随聚合结构变化的形态计数，**不能**当作患者级“受累淋巴结个数”跨策略比较；阶段 2 的 `Nodes_Shape_volumeNumber` 解释只适用于 MergedStructure 口径，其 AUC≈0.471 的“淋巴结个数无判别力”结论也只在该口径下成立。

## 总体结论与局限

- 支持：在本开发队列中，淋巴结 PET 影像组学（体积、GLCM 熵、RLGL 游程不均匀度）单变量预后区分点估计高于原发肿瘤（AUC 0.624 vs 0.551，Δ≈0.073，未做多重比较校正/置信区间，属探索性比较）；肿瘤与淋巴结体积几乎不相关（r=−0.044），控制肿瘤体积后淋巴结-生存关联仍存在（偏 ρ≈−0.27 至 −0.30）。
- 不支持/不能宣称：外部验证（50 例验证集未公开）；正式 Cox/时间依赖 AUC/C-index（`Status`/`Survival` 无事件/删失定义，仅能按 Status=1 视为事件做判别/秩相关）；多变量增量（未复现 LASSO/Cox）；机制性因果；个体临床建议。
- 聚合策略：同一患者的淋巴结特征值随聚合策略显著改变，78 例子集上的单特征 AUC/秩相关与 118 特征排序也随之改变（跨策略 AUC 秩相关仅 0.56–0.76、前 10 无重叠），因此结论必须固定聚合策略；但 78/88 匹配、10 行无匹配，不能据此宣称策略优劣。
- 额外陷阱：`Volume` 恰为肿瘤+淋巴结体积之和；`Shape_volumeNumber` 只在 MergedStructure 口径下是受累淋巴结个数，跨策略不可比。
