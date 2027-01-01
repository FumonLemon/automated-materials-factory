# 阶段 2：pH 与溶剂同位素

## 目标

阶段 1 只看到“COOH 优势随浓度缩小”。本阶段新增 pH 9、pH 10（COOH）与 D2O（COOH pH 7、COOMe）序列，用来检验两个由“氧化物中继”机制导出的预测：

- P1：羧酸中继需要去质子化 / 或质子转移在决速步 → 提高 pH 应加快，D2O 应给出明显正常 KIE（D2O 慢于 H2O）。
- P2（阶段 1 提出的竞争解释）：高浓度存在非中继/聚集路径 → 若成立，COOMe 的响应模式应与 COOH 不同。

## 新增数据

`stages/2/public/data/`（阶段 1 的数据继续可用）：

- `o2view_COOH_pH9_H2O_S5.csv`（COOH，pH 9，5–50 nmol）
- `o2view_COOH_pH10_H2O_S6.csv`（COOH，pH 10，5–50 nmol）
- `o2view_COOH_pH7_D2O_S8.csv`（COOH，pH 7，D2O，20–50 nmol）
- `o2view_COOMe_D2O_S7.csv`（COOMe，D2O，5–50 nmol）
- `o2view_blank_stage2.csv`、`o2view_metadata_stage2.csv`（各自 `calibration_factor`）、`data/README_stage2.md`

## 要交付的分析

1. **同浓度 pH 比**：用与阶段 1 相同的 burst 定义与 `calibration_factor` 归一，算 pH9/pH7、pH10/pH7 在 20/30/40/50 nmol 的比值；报告方向与浓度依赖（低浓度是否更敏感）。
2. **溶剂同位素比**：D2O/H2O 的归一 burst 比，COOH（20–50 nmol）与 COOMe（25–45 nmol，对齐 S3）分别算；报告高浓度极限值与两种催化剂是否一致。
3. **校准因子检查**：列出各 workbook 的 `calibration_factor` 差异（全组 0.1898–0.2256，相对最大值约 16%、相对最小值约 19%；相邻比较如 S8/S4 约 6%，COOMe D2O/H2O 用的 S7/S3 约 15%），说明它不能解释本阶段观察到的倍数差异。
4. **机制修正**：判断 P1 是否被数据推翻（方向、幅度、浓度依赖），给出一个修正后的机制图景（含至少两种仍存活的竞争解释），并说明阶段 3 应检验哪一条。
5. **必须声明的限制**：pH 序列只有 COOH；COOMe 无 pH 序列；D2O 条件无 pH 交叉、COOMe D2O 的 pH 未标注；无重复、无误差条；单条曲线差异不能直接等同于基元步骤 KIE。

本阶段的输出必须改变下一步：指明哪些竞争解释需要外部证据（电化学）才能区分。
