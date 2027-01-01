# 阶段 3 数据说明

`dtp3_bias_terms.csv` 是源数据集（Shearer et al. 2017；Dryad 10.5061/dryad.5ps8j / Zenodo 5002016；CC0-1.0）中的 `dtp3_bias_terms.csv`，逐行复制、只去掉 UTF-8 BOM，数值与空值未改写。派生脚本见 `evidence/architect_datasets.py`。

规模：20,268 行 × 5 列；563 个 `location_id` × 1980–2015（36 年）；`bias_term` 有值 5,890 行、空 14,378 行。

## 列

| 列 | 含义 |
| --- | --- |
| `location_id` | GBD 国家/地区三字母代码（与阶段 1 的 `iso3` 同风格，但不是 ISO3 官方表，需按代码字面连接） |
| `year_id` | 年份，1980–2015（逐年） |
| `GBD_mean` | GBD（Global Burden of Disease）该国家-年的 DTP3 覆盖率估计（0–1） |
| `JRF_admin` | WHO/UNICEF Joint Reporting Form 行政报告口径的 DTP3 覆盖率（0–1） |
| `bias_term` | 偏倚项；在 `GBD_mean` 与 `JRF_admin`（非零）都有的行里等于 `GBD_mean / JRF_admin`；否则为 `NA` |

## 使用注意

- `NA` = 缺失，**不是** 0、也**不是** 1；把缺失当 0 或 1 都会系统性改变均值与排名。使用前请先统计缺失落在哪一列（本表中缺失只来自 `JRF_admin` 缺，需自行复算验证）。
- 偏倚表年份止于 2015，覆盖率快照是 2016：若要把某年 `bias_term` 对到 2016 覆盖情景，须写明所选年份与理由，并把它当作假设而非表内事实。
- 偏倚表是 DTP3（百白破三联）的行政/调查口径差，不是黄热病专属偏倚；把 DTP3 偏倚外推到黄热病覆盖率需要假设。表中没有不确定性区间/标准误。
- 表中没有覆盖率、人口、疫苗库存、成本、发病率或接种活动记录；1 亿剂分配的规则由分析者定义并在报告中写明，本表不含可行剂量约束。
