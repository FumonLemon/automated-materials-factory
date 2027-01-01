# Provenance — stellite6_impact_hardness_vs_crater

## 来源绑定

- 数据集：Zenodo record 19105804，DOI `10.5281/zenodo.19105804`（concept `10.5281/zenodo.19105803`）
- 标题：Dataset for "Repeated Impact Resistance of Stellite 6 Hardfacing Layer Produced by Gas Metal Arc Welding"
- 作者：Josef Daniel (ORCID 0000-0002-3045-2935), Hana Šebestová (0000-0003-4445-1324), Libor Mrňa (0000-0002-3928-5619)，Institute of Scientific Instruments, Czech Academy of Sciences
- 论文：DOI `10.1007/s40964-026-01628-5`，Progress in Additive Manufacturing（2026），Zenodo related_identifier `isDescribedBy` 指向该 DOI；数据集标题/作者与论文一致
- 许可：CC-BY-4.0（access_right: open），可复用、可派生，需署名
- 发布日期：Zenodo 2026-03-19；readme release date 2026-03-13
- 本地文件：`source_data/84_readme.txt`、`source_data/numerical_data.xlsx`、`source_data/zenodo_record.json`、`source_data/SHA256SUMS.txt`
- 上游整包：`Dataset_Daniel_ISI.zip` (1,798,901 bytes, md5 5ae2736df85360db93a25cd48bb28ed7)；本地只取 readme 与 numerical_data.xlsx（图 png 未使用）

## 绑定核验

- Zenodo `related_identifiers[0].identifier` = https://doi.org/10.1007/s40964-026-01628-5，relation = isDescribedBy。
- 论文类型（OpenAlex）为 article，满足研究论文门槛。

## 派生方式

- `evidence/architect_datasets.py` 只读 `source_data/numerical_data.xlsx`，逐格导出为 CSV（双精度、无取整/插值/重排）写入 `task_candidate/stages/<n>/public/data/`。
- 映射：Fig.5、Fig.8 → 阶段 1；Fig.12(a/b/c)、Fig.9、Fig.6(a) → 阶段 2；Fig.10、Fig.3(b)、Fig.12 steel 块（h/R 与 IVR）→ 阶段 3。
- `evidence/analyze.py` / `evidence/reference_recompute.py` 产出 `evidence_ledger.md` 与 `evidence/reference_output.txt` 中的全部参考数值；不写 public。
- 数据未清洗，仅列名英文化（如 position、hardness_hv1）；原始列头含义见各阶段 `data_contract.md`。

## 已知数据问题（保留，不修改源数据）

- 基体牌号在 `84_readme.txt`（X12Cr13）与 `numerical_data.xlsx` 的 Fig.10 sheet（S355 steel）中不一致 → 题面统一称 steel，不采信牌号。
- Fig.9 的 600 N bead 块与 Fig.12 同点不一致（最大 19.44%）。
- Fig.6(a) 重复样（8 个，600 N/10000 次）均值低于 Fig.12 同点 ~20%。
- 数据集中无“冲击寿命”列、无相/碳化物/裂纹数据、无工艺参数、无基体 EDS/硬度。

## 署名建议

题包与任何公开产出须署名：Daniel, J., Šebestová, H., & Mrňa, L. (2026). Dataset for "Repeated Impact Resistance of Stellite 6 Hardfacing Layer Produced by Gas Metal Arc Welding" [Data set]. Zenodo. https://doi.org/10.5281/zenodo.19105804（CC-BY-4.0）。
