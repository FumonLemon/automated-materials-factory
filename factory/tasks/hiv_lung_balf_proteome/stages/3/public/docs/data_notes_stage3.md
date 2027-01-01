# 阶段 3 数据说明

新增公开文件（`data/`）：
- `stage3_clinical_full_covariates.csv`：52 行 × 12 列，完整临床表。列：`id`、`Pair`、`art`、`ethnicity`、`fev1`、`fvc`、`fev1fvc`、`age`、`height`、`sex`、`Pack_Years`、`Smoking_Status`。其中 `id`,`Pair`,`fev1`,`fvc`,`fev1fvc` 与阶段 1/2 已公开的相同；本阶段新增 7 列：`art`、`ethnicity`、`age`、`height`、`sex`、`Pack_Years`、`Smoking_Status`。

字段定义（来自源 README，原文可读 `docs/source_data_README.md`）：
- `art`：研究时是否接受抗逆转录病毒治疗（Yes/No）。
- `ethnicity`：自报种族/族裔（去标识化粗分类：`Black, Non-Hispanic` / `White, Hispanic/Latino` / `Asian/Pacific Islander`）。
- `age`：年龄二分类（`<=50` / `>50`）；`height`：身高二分类（`<=170cm` / `>170cm`）——源数据已做去标识化分箱，原始连续值不可得。
- `sex`：`Male` / `Female`。
- `Pack_Years`：吸烟包年（每日吸烟包数 × 吸烟年数；0 表示无吸烟史）。
- `Smoking_Status`：`Yes`=现吸烟；`Former`=既往吸烟；`Never`=从不吸烟（CSV 实际取值；源 README 写作 `No`，已按数据实际取值标注）。
- 无姓名、病历号、日期、地址、自由文本等可识别信息。

来源与派生：来自同一 Dryad/Zenodo 数据集的 `Clinical_Data_ERJ_Open.csv`（SHA-256 见阶段 1 的 `docs/SHA256SUMS`），整表逐字段复制为 52 行 × 12 列，未修改任何值。蛋白组矩阵请由阶段 1 与阶段 2 的公开文件合并（`id` 连接，共 52 人、4,253 个 aptamer）。

注意：临床表**没有显式 case/control 列**；仍需按 `Pair` 内 `fev1fvc` 较低者为病例派生（26 例 vs 26 例）。
