# 阶段 2 数据说明

文件：`cohort_full_stage2.csv`（262 行 × 119 列，无缺失、列名唯一）

在阶段 1 的 79 列（`Status`、`Survival`、77 个 `Tumor_*`）之外，新增：

| 列组 | 数量 | 说明 |
| --- | ---: | --- |
| `Nodes_*` | 39 | 转移淋巴结 FDG-PET 影像组学特征：`Nodes_Shape_volumeNumber`（受累淋巴结个数）、`Nodes_Shape_volume`、`Nodes_Stats_*`（peak/max/mean/median/entropy/uniformity/rms）、`Nodes_GLCM_*`、`Nodes_RLGL_*`、`Nodes_IVH_*`、`Nodes_Shape_surfVolRatio` |
| `Volume` | 1 | 原表自带的整体体积累计列（精确计算口径未在数据中给出说明） |

来源同阶段 1（Carvalho 等，PLoS ONE 2018；Dryad 10.5061/dryad.752153b / Zenodo 4944122，CC0-1.0）；本文件为原始 `Radiomics.PET.features.csv` 的完整拷贝，数值与行顺序未修改。

注意：
- `Status`/`Survival` 无事件/删失定义；每行无患者 ID。
- 特征量纲差异大，且特征间高度相关（纹理/IVH 成组冗余），多重比较与共线性需自行处理。
- `Nodes_Shape_volumeNumber` 在本表（= 所有转移淋巴结合并为一个结构的特征）下等于受累淋巴结个数（1–16、均值 3.04）；该解释不可推广到按单个节点聚合的策略（同一患者在 `LargestNode` / `NodeMaximumSUV` 下该列会不同），详见阶段 3 说明。
- 源数据未提供体积/SUV 的单位、PET 采集与重建参数、分割软件版本，仅能做相对比较，不宜做绝对阈值解读。
- 阶段 1 文件仍在工作区，可用于前后对照。
