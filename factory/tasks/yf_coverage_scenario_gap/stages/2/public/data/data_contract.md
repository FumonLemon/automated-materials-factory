# 阶段 2 数据说明

`coverage_history_1970_2010.csv` 由同一数据集（Shearer et al. 2017；Dryad 10.5061/dryad.5ps8j / Zenodo 5002016；CC0-1.0）的 `number_to_vaccinate&coverage_endemic&low_risk_1970_2016.csv` 派生：只保留 1970/1980/1990/2000/2010 五个年份 × 三种情景的覆盖率字段与区县标识，重命名列（`COUNTRY_ID`→`iso3`，`district_name`→`district`，`GAUL_CODE`→`gaul_code`），数值未改写、未清洗、未插值。派生脚本见 `evidence/architect_datasets.py`。

规模：10,594 行 × 18 列（3 个标识列 + 15 个覆盖率列），与阶段 1 的 `districts_2016_coverage.csv` 行一一对应、`gaul_code` 集合完全相同，可按 `gaul_code` 连接。

## 列

| 列 | 含义 |
| --- | --- |
| `iso3` | 国家 ISO3 代码 |
| `district` | 二级行政区名 |
| `gaul_code` | GAUL 二级行政区唯一码 |
| `coverage_targeted_{1970,1980,1990,2000,2010}` | 情景 A（targeted）在相应年份的“曾接种比例” |
| `coverage_untargeted_unbiased_{1970,1980,1990,2000,2010}` | 情景 B（untargeted-unbiased） |
| `coverage_untargeted_biased_{1970,1980,1990,2000,2010}` | 情景 C（untargeted-biased） |

## 使用注意

- 2016 年覆盖率在阶段 1 的 `districts_2016_coverage.csv` 里；本文件不含 2016，也不含人口——人口仍用 `total_population_2016`（同一 2016 人口加权所有年份，是数据口径，不是历史人口；报告须写明）。
- 年份间隔为 5 年（1970–2010）后接 2016，不是逐年序列；两点之间不得做线性插值来“补年”。
- 历史覆盖率是回溯估计（基于 1939–2016 年接种活动记录与人口投影），不是当年现场监测；大量区县 1970 年为 0，分层分析前需先看分布，避免把退化基线当作“低覆盖组”。
- 与阶段 1 一样，无风险区分类、无发病率/死亡、无成本/库存、无个体信息。
