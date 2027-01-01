# 来源记录

- 论文：Proaño A, Bravard MA, López JW, Lee GO, Bui D, Datta S, Comina G, Zimic M, Coronel J, Caviedes L, Cabrera JL, Salas A, Ticona E, Vu NM, Kirwan DE, Loader M-CI, Friedland JS, Moore DAJ, Evans CA, Tracey BH, Gilman RH; Tuberculosis Working Group in Peru (2017). *Dynamics of Cough Frequency in Adults Undergoing Treatment for Pulmonary Tuberculosis*. Clinical Infectious Diseases 64(9):1174–1181. DOI: https://doi.org/10.1093/cid/cix039
- 数据：Dryad DOI https://doi.org/10.5061/dryad.gv234（v1，2018-01-24）；Zenodo 镜像 record 4935361，DOI https://doi.org/10.5281/zenodo.4935361（`source_data/zenodo_record.json`）。
- 绑定：Zenodo `related_identifiers` 含 `isCitedBy` → 10.1093/cid/cix039；Dryad `primary_article` 同一 DOI；记录标题与论文标题一致；作者与论文作者一致。
- 许可：CC0-1.0（Dryad `license` = CC0-1.0；Zenodo `metadata.license.id` = `cc-zero`）。
- 原始文件（未修改）与 SHA-256（见 `source_data/SHA256SUMS`）：
  - `coughsperday.csv`：`d2afb5c8fe5f52aab7d8ec422063837c9146c2d3b1f8070df2ff42cddfe75153`
  - `24hour.csv`：`85405eb14b8adadeac2c07ac403c1aa6a329b186cd87d7cca35af3aeb8b7950f`
  - `participants.csv`：`5b8cce2be118bc571c35677b7cfbbe69d003d6bcc34d2cca0097bbb8af2100aa`
  - `coughsperhour.csv`（本任务包未发布）：`9f03a09889a4d0b7e928c5a083c658646837486f3ff4bbd1ca783b00d4dbf764`
- 派生说明：
  - 阶段 1 `stages/1/public/data/coughsperday_stage1.csv`：由原始 `coughsperday.csv` 按列截取（保留 12 个咳嗽相关列：`cod_pac_st, cough_day, target_day, target_day2, target_day2_squared, coughs_per_day, epochs_per_day, totalhours, cough_rate, epoch_rate, low_cough, coughconversion`）；行序与数值逐格未改动。SHA-256：`77008b5834efb0cbca56415f23ee8630c53e0913c4c2d95f1c0b339fe3016fa6`。
  - 阶段 2 `stages/2/public/data/coughsperday_stage2.csv`：原始 `coughsperday.csv` 的逐字节拷贝（809 行 × 18 列），SHA-256 与原始一致 `d2afb5c8...e75153`。
  - 阶段 3 `stages/3/public/data/24hour.csv` 与 `participants.csv`：原始文件的逐字节拷贝，SHA-256 与原始一致。
  - 数据字典 `stages/*/public/data/data_dictionary.md` 依据原始 `README_for_*.txt` 编写，并补充已核实的列统计与编码注意项；未改动任何 CSV 数值。
- 验证脚本：`private/verify_reference.py` 只读公开 CSV，输出 `private/verify_output.json`；参考答案数值由该脚本复算。
- 隐私：数据仅含研究编号与人口学/临床字段，无姓名、病历号、联系方式、地址或绝对日期（时间以相对治疗天数表示）。本任务仅用于公开数据的方法学分析，不提供个体临床建议。
- 引用要求：报告中注明论文与数据来源（DOI）及 CC0-1.0 许可；不得把数据声称为本任务原创。
