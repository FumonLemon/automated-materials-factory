# 来源记录

- 数据：Zenodo record 12634526，DOI https://doi.org/10.5281/zenodo.12634526；记录页 https://zenodo.org/records/12634526
- 许可：CC-BY-4.0（`source_data/zenodo_record.json` 中 `metadata.license.id = cc-by-4.0`，2026-12-31 核对）
- 绑定论文：Ilić, N., Tan, K., Mayr, F., Hou, S., Aumeier, B. M., et al. (2024). *Trace Adsorptive Removal of PFAS from Water by Optimizing the UiO-66 MOF Interface*. Advanced Materials. DOI https://doi.org/10.1002/adma.202413120。Zenodo `related_identifiers` 为 `isSupplementTo` → 该 DOI。
- 原始文件（`source_data/`，未改动）：主工作簿 `UiO-66 - PFAS [Batch, Trace, Kinetics, Isotherms].xlsx`（9 个工作表）、`UiO-66 - PFAS [Regeneration].xlsx`（4 个工作表）、两个 PXRD CSV、六个 N2 77 K CSV、一个 DVS CSV、`SHA256SUMS.txt`、`zenodo_record.json`。
- 派生说明：由 Zenodo 原始文件只读派生为各阶段 `public/data/*.csv`，数值未改写，仅做 reshape、单位/文本清洗（如源汇总表 `19. 8%` → 0.198）和派生列（`parent`、`coating`、`loading_level`、窗口峰值摘要等）。各阶段 `data_contract.md` 记录字段定义与局限；题包只要求基于公开 CSV 提交可复现代码，不要求重建原始派生脚本。
  - 阶段 1：`batch_removal.csv` ← `Pristine vs OS Batch` 汇总表。
  - 阶段 2：`trace_removal.csv` ← `Trace pristine vs OS`；`kinetics_timeseries.csv`、`kinetics_psor2.csv` ← `Kinetics UiO 48h`；`pfas_identity.csv` 为化学命名常识表（非数据集字段，已注明）。
  - 阶段 3：`isotherm_pfoa.csv`、`isotherm_model_params.csv` ← `Isotherm UiO-66 & OS`；`regeneration_cycles.csv` ← `Performance overview & plots`；`regeneration_recovery.csv` ← `Final plots`；`n2_uptake_summary.csv`、`dvs_water_summary.csv`、`pxrd_peaks.csv` ← 同名 CSV 的原始列解析与窗口峰值摘要（无单位表头，只做相对比较）。
- 引用要求：报告中注明数据来源与许可（CC-BY-4.0），不得把数据声称为本任务原创。
- 已知限制：论文正文/SI 未下载，实验条件（接触时间、pH、离子强度等）无法补齐，按“未记录”处理；源数据异常（文本笔误、负值、>1、N2 文件间不一致/疑似复制列）在各阶段 `data_contract.md` 与参考答案中保留说明。
