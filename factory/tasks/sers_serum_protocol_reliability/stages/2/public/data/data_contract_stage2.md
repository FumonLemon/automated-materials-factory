# 数据说明（阶段 2 新增）

来源：Zenodo record 11143059 内 `Dataset serum spectra.zip` 中属于 p3 的 15 个 BWTek `.txt`（数值未改动）。

## 新增文件

- `spectra_stage2.csv`：15 条 p3 谱 × 705 波数点 = 10,575 行，列与 `spectra_stage1.csv` 相同（`spectrum_file,sample_id,replicate,protocol,date,wavenumber_cm1,dark_subtracted_counts`）。`protocol=p3`，`date=2022-07-06`，`sample_id` 01–15（3 个制备样品 × 5 个重复编号）。
- `metadata_stage2.csv`：15 行，列与 `metadata_stage1.csv` 相同；含全 2048 像素的 `raw_max_counts`、`raw_max_wavenumber_cm1`、`raw_min_counts`、`negative_points`、`raw_max_counts_400_1800`、`pixels_ge_64000`。

## 已知特征

- p3 的测量日期为 2022-07-06，而阶段 1 的 p1/p2/p5 为 2022-06-13；方案与测量日不完全正交。
- 请自行审计 p3 全范围 raw max 的位置、15 谱间是否恒定、以及 `pixels_ge_64000` 数量；`raw_max_counts` 与 `raw_max_counts_400_1800` 在 p3 上的差异是重要的数据质量线索。
- 与阶段 1 相同：无激光功率/AgNP 浓度/积分时间等参数，无临床元数据；重复为同一制备的 5 次测量。
