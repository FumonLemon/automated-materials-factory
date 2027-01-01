# 阶段 3 数据说明

逐值导出自 Zenodo 16902537 的 `Data_Figure_S9_a/b.txt`、`Data_Figure_S10_a/b.txt`，数值未改动。
来源署名：Friedewald, Das, Kirchner, Anhalt, Tang, Luber, Beuerle & Würthner (2026), *Angewandte Chemie International Edition*, DOI 10.1002/anie.3902517；数据许可 CC-BY-4.0。

| 文件 | 来源 | 类型 | 列 |
| --- | --- | --- | --- |
| `cv_DF107_ph7.csv` | `Data_Figure_S9_a.txt` | CV | `potential_V,current_A`；6400 点，4 段，100 mV/s，0→1.6→0→1.6→0 V |
| `cv_DF119_ph7.csv` | `Data_Figure_S10_a.txt` | CV | 同上 |
| `dp_DF107_TFE_pH7.csv` | `Data_Figure_S9_b.txt` | DP | `potential_V,current_A`；400 点，步长 4 mV |
| `dp_DF119_pH7_TFE.csv` | `Data_Figure_S10_b.txt` | DP | 同上 |
| `voltammetry_metadata.csv` | 各 txt 表头 | — | `source_file,experiment_type,data_file_name,date_time,n_points,scan_rate,step_E,number_of_segments,analyte,analyte_conc,solvent,supporting_electrolyte,pH,we_material,we_area,reference_electrode` |

关键限制：`analyte`、`analyte_conc`、`solvent`、`supporting_electrolyte`、`pH`、`we_material`、`we_area`、`reference_electrode` 在原始表头中**全部为空**。文件只给出两个样品编号（DF107、DF119），无法确认它们与 COOH/COOMe 的对应关系，也不能算电流密度。`date_time` 与 `data_file_name` 中的 `ph7`/`TFE` 是仅有条件线索。
