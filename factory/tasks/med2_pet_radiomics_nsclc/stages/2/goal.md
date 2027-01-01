# 阶段 2：加入转移淋巴结特征——增量还是重复？

公开数据（阶段 1 的 79 列 + 本阶段新增 40 列）：
- `data/cohort_tumor_stage1.csv`（同阶段 1）
- `data/cohort_full_stage2.csv`（262 行 × 119 列，完整开发队列表；含 39 个 `Nodes_*`（含 `Nodes_Shape_volumeNumber`）与 `Volume`；列说明见 `data/README.md`）
- `data/README.md`

任务：

1. 计算 39 个 `Nodes_*` 特征的单特征 `Status` AUC 与 `Survival` Spearman 相关，并与阶段 1 的原发肿瘤最佳结果比较（给出前三名及数值）。同时检验淋巴结数目 `Nodes_Shape_volumeNumber` 是否有判别力。
2. 描述原发肿瘤与淋巴结特征的关系：体积（`Tumor_Shape_volume` vs `Nodes_Shape_volume`）、最大 SUV（`Tumor_Stats_max` vs `Nodes_Stats_max`）的相关系数；核查 `Volume` 列与肿瘤/淋巴结体积的数值关系（做差或拟合），判断 `Volume` 是否提供超出两者的独立信息。
3. 检验“独立增量”：在控制原发肿瘤负荷（如控制 `Tumor_Shape_volume`，用偏 Spearman 或按肿瘤体积三分位分层）后，最佳淋巴结特征与 `Survival`/`Status` 的关联是否保留？按肿瘤体积三分位给出分层 AUC，指出是否存在信号随肿瘤体积增大而衰减的现象。
4. 综合判断：淋巴结特征是否优于原发肿瘤单特征、是否独立于原发肿瘤体积、效应量有多大（AUC 与相关系数量级）；并列出仍需的后续校验（如聚合策略敏感性、外部验证、多变量模型与删失定义）。

产物：在阶段 1 产物基础上，新增至少 3 张证据 CSV（淋巴结特征 AUC/Spearman 表、肿瘤-淋巴结相关/共线性表、控制肿瘤体积后的偏相关与分层 AUC 表）、更新代码与报告第 2 阶段小节。必须使用 `cohort_full_stage2.csv`，数字均可复算。
