# 来源与派生说明（provenance.md）

## 数据与论文

- source_id：`med2_yellow_fever_coverage`
- 论文：Shearer, F. M., Moyes, C. L., Pigott, D. M., Brady, O. J., Marinho, F., Deshpande, A., Longbottom, J., Browne, A. J., Kraemer, M. U. G., O'Reilly, K. M., Hombach, J., Yactayo, S., de Araújo, V. E. M., da Nóbrega, A. A., Mosser, J. F., Stanaway, J. D., Lim, S. S., Hay, S. I., Golding, N., & Reiner, R. C. (2017). *Global yellow fever vaccination coverage from 1970 to 2016: an adjusted retrospective analysis*. The Lancet Infectious Diseases, 17(11), 1209–1217. DOI https://doi.org/10.1016/S1473-3099(17)30419-X。
- 数据：Dryad DOI https://doi.org/10.5061/dryad.5ps8j（v1，2018-07-25）；Zenodo 镜像 record 5002016，DOI https://doi.org/10.5281/zenodo.5002016。
- 许可：CC0-1.0（Dryad API `CC0-1.0`；Zenodo `metadata.license.id = cc-zero`）。
- 绑定：Zenodo 记录标题 `Data from: Global yellow fever vaccination coverage from 1970 to 2016: an adjusted retrospective analysis` 与论文一致；`related_identifiers` 含 `isCitedBy` → `10.1016/s1473-3099(17)30419-x`；同一作者团队；字段（3 情景、1970–2016、GAUL 区县、需接种人数、DTP3 偏倚项）与论文 Methods 一致。
- 校验：`source_data/SHA256SUMS` 覆盖两个 CSV（`dtp3_bias_terms.csv`、`number_to_vaccinate&coverage_endemic&low_risk_1970_2016.csv`）；`zenodo_record.json` 不在清单内，单独 sha256 = `b160d05598ea91f3a5b7a2f07cfcd08b60aac10456274962835a8b728723eb00`。源文件大小 2,153,927 B + 677,159 B + 9,351 B ≈ 2.83 MB。

## 公开文件如何进入三阶段

所有 `stages/*/public/data/*.csv` 均由 `source_data/` 的真实文件派生（`evidence/architect_datasets.py`），数值未改写、未清洗、未插值；`source_data/` 未修改：

| 阶段 | 文件 | 来源与派生 |
| --- | --- | --- |
| 1 | `districts_2016_coverage.csv`（10,594 × 11） | 源表全部 10,594 行，仅保留 2016 年字段；列重命名（`COUNTRY_ID`→`iso3`、`country_name`→`country`、`district_name`→`district`、`GAUL_CODE`→`gaul_code`），其余列名仅统一小写，数值原样 |
| 2 | `coverage_history_1970_2010.csv`（10,594 × 18） | 源表全部 10,594 行，仅保留 `iso3`、`district`、`gaul_code` 与 1970/1980/1990/2000/2010 × 3 情景覆盖率；与阶段 1 按 `gaul_code` 一一对应 |
| 3 | `dtp3_bias_terms.csv`（20,268 × 5） | 源 `dtp3_bias_terms.csv` 逐行复制，仅去 UTF-8 BOM；`NA`/空串保持缺失原样 |

- 各阶段 `data_contract.md` 为依据字段审计新写的说明（不含源表未提供的信息）。
- `private/reference.md` 中数值由公开 CSV 复算（`evidence/architect_datasets.py` → `evidence/derived_stats.json`，并独立复核），不含未公开数据。
- 三阶段递进释放：2016 快照 → 1970–2010 历史 → 1980–2015 DTP3 偏倚表；早期阶段文件在后续阶段保持可见。

## 原数据已知问题（题面与验收中显式保留）

- 论文报告 393.7–472.9 M 需接种人数，公开表按 48 国全部区县求和为 548.8–688.4 M；公开表无“风险区/低风险区”分类列，无法精确复现论文口径，题包不要求复现该总数。
- `STP` 两行（GAUL 25303/25304）覆盖率相同（32.36%）、人口 1.57 M 与 38.76 M，后者为明显量级异常（圣多美全国人口约 0.2 M）。
- 1 行 `total_population_2016 = 0`（COL Isla，GAUL 13659）。
- `number_to_vaccinate_*` 为取整整数，5 行不满足 `|隐含阈值−0.8|≤0.01`。
- `dtp3_bias_terms.csv` 中 `bias_term` 缺失 14,378/20,268（全部因 `JRF_admin` 缺失），缺失以 `NA`/空串表示。
- 覆盖率为区县级回溯估计（“曾接种比例”），非免疫保护；2016 人口投影用于全部历史加权与分配。
