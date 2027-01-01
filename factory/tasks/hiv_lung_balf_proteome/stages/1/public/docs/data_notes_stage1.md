# 阶段 1 数据说明

公开文件（`data/`）：
- `stage1_clinical_odd_pairs.csv`：28 行 × 5 列（`id`,`Pair`,`fev1`,`fvc`,`fev1fvc`），对应 14 个奇数匹配对（`Pair` = 1,3,5,7,9,11,13,15,17,19,21,23,25,27；全部 26 对中编号缺 16）。
- `stage1_proteome_odd_pairs.csv`：28 行 × 4,254 列（`id` + 4,253 个 `seq.x.y` aptamer 列）。数值为 log 变换后按蛋白中心化/标准化的相对丰度（每列全队列 52 人均值≈0、SD≈1），无缺失。
- `aptamer_annotation.csv`：7,596 行 × 6 列（`SeqID`,`SomaID`,`Target Name`,`Full Name`,`UniProt ID`,`aptamer`）。由原始注释 xlsx 第一张表转成 CSV（数值与文本原样保留，未改字段），末列 `aptamer` 把 `SeqID` 的 `x-y` 转换为 `seq.x.y`，用于与蛋白矩阵列名连接；4,253/4,253 个蛋白矩阵 aptamer 均可映射。

出处与许可：Dryad DOI 10.5061/dryad.tmpg4f52x / Zenodo record 7443359（CC0-1.0）；源文件哈希见 `docs/SHA256SUMS`，原始字段定义见 `docs/source_data_README.md`。本阶段所有行均为原始数据的子集：按 `Pair` 奇偶切分，数值逐字段复制，未缩放、未插补、未合成。

字段定义（`fev1`/`fvc`/`fev1fvc`，来自源 README）：
- `id`：患者编号（1–52 顺序编号），与蛋白矩阵 `id` 对应。
- `Pair`：病例-对照对编号（1–27 但缺 16）。
- `fev1`：一秒用力呼气容积（L）；`fvc`：用力肺活量（L）；`fev1fvc`：FEV1/FVC 比值。
- 注意：**本文件没有显式 case/control 列**，需按 `Pair` 内部 `fev1fvc` 较低者为病例派生。

未包含（将在后续阶段释放）：其余 12 个偶数对的临床与蛋白组（阶段 2）；`art`、`ethnicity`、`age`、`height`、`sex`、`Pack_Years`、`Smoking_Status` 7 个协变量列（阶段 3）。
