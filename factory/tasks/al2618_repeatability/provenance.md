# 来源记录

- 数据：Zenodo record 6787085（v1），“Brinell-Hardness (HBW 2.5/62.5) of Al-alloy EN AW-2618A after different aging times and temperatures”。
- DOI：https://doi.org/10.5281/zenodo.6787085；记录页：https://zenodo.org/records/6787085
- 许可：CC-BY-4.0（2026-12-29 通过 Zenodo API 核对 metadata.license.id=cc-by-4.0）。
- 相关论文：Rockenhäuser et al., Data in Brief 46 (2023) 108830, DOI 10.1016/j.dib.2022.108830。
- 派生说明：本任务包从原始 `Brinell_hardness_ENAW2618A.xlsx` 的 `Average` / `Individual values` 工作表筛选生成 CSV（仅保留负载无关时效试样 HP-*）。T61 初始状态单独放在 `individual_T61.csv`，其 `temperature_c`/`time_h` 保留原始 `#N/A` 字段以表明它不是时效条件。硬度为权威统计量；压痕直径列已与硬度按 HBW 2.5/62.5 公式（D=2.5 mm、F=612.9 N、0.102 系数）核对，`dmean_mm=(d1_mm+d2_mm)/2`，由硬度取整造成的最大重算偏差小于 0.6 HBW。
- 引用要求：报告中注明数据来源与许可；不得把数据声称为本任务原创。
