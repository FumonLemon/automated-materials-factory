# 来源记录

- 数据：Zenodo record 12720516，*Dataset of the Advantages of rapid solidification over casting of Mg-0.4Zn-1Y alloy*。
- DOI：https://doi.org/10.5281/zenodo.12720516；记录页：https://zenodo.org/records/12720516
- 许可：CC-BY-4.0（由 source_card.md / source_scorecard.json 核对）。
- 论文：Dvorský, D., Inoue, S.-I., Yoshida, A., Kubásek, J., Duchoň, J., de Prado, E., Školáková, A., Hosová, K., Svora, P., & Kawamura, Y. (2024). *Advantages of rapid solidification over casting of Mg-0.4Zn-1Y alloy*. Journal of Magnesium and Alloys. DOI: https://doi.org/10.1016/j.jma.2024.06.024
- 绑定说明：数据集标题/作者与论文一致，readme 声明数据来自论文 Experimental part。
- 派生说明：公开 CSV 由 `evidence/architect_datasets.py` 从 `source_data/` 派生，未改动数值：
  - `stages/1/public/data/processing_map.csv` ← `Table 1.csv`（latin-1 编码的 0xF8 度符号还原为 `°`）。
  - `stages/1/public/data/mechanical_properties.csv` ← `Table 3.csv`（`?` 是上游对 `±` 的损坏替换，拆为均值与 sd 列；补充 `route` 标签）。
  - `stages/1/public/data/mechanical_ratios.csv` ← `Table 5.csv`（列名规范化，未改数值）。
  - `stages/2/public/data/microstructure.csv` ← `Table 2.csv`（同上编码修复；RSEx DRX 的 `*` 脚注剥离并记入 `notes`）。
  - `stages/2/public/data/corrosion_rates.csv` ← `Table 4.csv`（同上编码修复，`mm?a-1` 标为 `mm_per_a`）。
  - `stages/3/public/data/xrd_patterns.csv` ← `Figure 2.csv`（仅去除 UTF-8 BOM）。
- 未使用的数据：Source card 列出的 10 个 figure PNG 不在 `source_data/` 中；`Figure 7.csv`（变量/单位未文档化、各列末端时刻不等）未纳入公开数据，仅在 reference 局限中说明。
- 引用要求：报告中注明数据来源、论文 DOI 与许可；不得把数据声称为本任务原创。
