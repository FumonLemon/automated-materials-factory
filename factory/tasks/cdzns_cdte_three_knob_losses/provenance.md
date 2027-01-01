# 来源记录

- 数据：Zenodo record 265506，数据集 DOI https://doi.org/10.5281/zenodo.265506，标题 "Effects of Cd1-xZnxS alloy composition and post-deposition air anneal on ultra-thin CdTe solar cells produced by MOCVD" 的配套数据；9 个 xlsx 与 `SHA256SUMS.txt`、`zenodo_record.json` 位于题源 `source_data/`。
- 数据许可：CC-BY-4.0（Zenodo 记录 `cc-by-4.0`）。
- 论文：Materials Chemistry and Physics (2017)，DOI https://doi.org/10.1016/j.matchemphys.2017.01.067。
- 绑定说明：Zenodo `related_identifiers` 以 `compiles` 关系绑定论文 DOI 10.1016/j.matchemphys.2017.01.067；数据文件名带论文 DOI；creators 与论文作者（Clayton 等）一致。
- 派生说明（生成脚本 `evidence/build_public.py`，位于题源目录，仅标准库，只读 `source_data/`）：
  - 阶段 1：`table1_process.csv`、`table3_device_metrics.csv` 由原 Table 1/Table 3 xlsx 逐行提取（保留原表 ± 字符串与 PZn 文本）；`jv_curves.csv` 由 `J-V curves.xlsx` 4 个器件 sheet 逐块逐列提取（含光/暗态，原始单位 V、mA/cm²）。
  - 阶段 2：`table2_zn_leaching.csv` 由 `Table 2.xlsx` 提取；`eg_model_x_grid.csv` 与 `eg_workbook_summary.csv`、`partial_pressure_x.csv` 由 `CdZnS Eg calculation as a function of x.xlsx` 对应表提取；`eqe_spectra.csv` 由 `EQE.xlsx` "Data" 表全部 29 条光谱长表化；`xps_window_composition.csv` 由 `XPS.xlsx` "Window comp data" 表提取。
  - 阶段 3：`xps_depth_profiles.csv` 由 `XPS.xlsx` 4 个 raw 深度表解析（剔除时间为空的汇总行）；`xrd_patterns.csv` 由 `XRD diffraction peaks.xlsx` 4 个器件表提取（跳过首行文件头）；`w_per_gte_benchmark.csv` 由 `W per g-Te.xlsx` `Sheet1` 12 行有效数据提取。
  - 未纳入公开阶段的原始表/图：Excel 图表 sheet（空缓存）、`EQE.xlsx` 的 `Sheet1` 辅助计算表、`W per g-Te.xlsx` 的两段表头说明行、`SHA256SUMS.txt`、`zenodo_record.json`（均未被修改）。
  - 参考答案复算脚本：`evidence/ref_numbers.py`（仅读 `task_candidate/stages/*/public/data/*.csv`）。
- 引用要求：报告须注明数据来源（Zenodo 265506）与许可（CC-BY-4.0），不得声称为本任务原创数据。
