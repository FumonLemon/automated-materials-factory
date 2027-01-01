# 阶段 1 数据说明

`districts_2016_coverage.csv` 由 Shearer et al. 2017 的数据集（Dryad 10.5061/dryad.5ps8j，Zenodo 5002016；CC0-1.0）之 `number_to_vaccinate&coverage_endemic&low_risk_1970_2016.csv` 派生：只保留 2016 年字段并重命名列（`COUNTRY_ID`→`iso3`，`country_name`→`country`，`district_name`→`district`，`GAUL_CODE`→`gaul_code`），数值未改写、未清洗、未插值。派生脚本见 `evidence/architect_datasets.py`。

规模：10,594 行 × 11 列；每行 1 个二级行政区（`gaul_code` 唯一，10,594 个）；48 个国家；2016 年总人口 1,242,509,551。

## 列

| 列 | 含义 |
| --- | --- |
| `iso3` | 国家 ISO3 代码（源表 `COUNTRY_ID`；含 `GUF` 等非主权地区） |
| `country` | 国家名（英文，源表原文） |
| `district` | 二级行政区名（英文，源表原文；部分为 `Administrative unit not available`） |
| `gaul_code` | GAUL 二级行政区唯一码 |
| `total_population_2016` | 2016 年该区县人口（源表给出的投影值，人口可小于 1，也可为 0） |
| `coverage_targeted_2016` | 情景 A：接种活动被正确归属到目标区县时的“曾接种比例”（0–1） |
| `coverage_untargeted_unbiased_2016` | 情景 B：活动实际覆盖人群与报告不同、未做报告偏倚校正 |
| `coverage_untargeted_biased_2016` | 情景 C：在情景 B 基础上再乘 DTP3 报告偏倚项 |
| `number_to_vaccinate_targeted_2016` | 达到 80% 阈值仍需接种人数（情景 A） |
| `number_to_vaccinate_untargeted_unbiased_2016` | 同上（情景 B） |
| `number_to_vaccinate_untargeted_biased_2016` | 同上（情景 C） |

## 使用注意

- 三个情景名与“曾接种比例”含义与论文 Methods 一致；表中**没有**任何“黄热病风险区 / 低风险区”分类列、没有发病率、死亡、接种活动记录、疫苗成本/库存、行政归属或人群免疫信息，不得自造这些字段。
- `number_to_vaccinate_*_2016` 为整数（源表取整），并非严格等于 `pop × max(0, 0.8 − cov)`；需自行核对并解释偏差。
- 源表未做任何质量校验，存在人口量级异常与 0 人口行；这些值保留原样，须由分析者自行审计并在报告中说明影响，不得擅自改数（可做保留/剔除两种口径的对比）。
- `total_population_2016` 是 2016 年人口；后续阶段给出的历史年份覆盖率同样只用这一套 2016 人口加权，不是历史人口。
- 覆盖率是“曾接种比例”的回溯估计，不等于免疫保护力；数据为生态学聚合，不能推断个体接种状态。
