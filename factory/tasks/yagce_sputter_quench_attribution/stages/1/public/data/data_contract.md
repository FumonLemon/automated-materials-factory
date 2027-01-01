# 数据说明 — 阶段 1

来源：Zenodo record 18682255（DOI 10.5281/zenodo.18682255），论文 Písařík et al., *Optical Materials* 2026, 117970，CC-BY-4.0。派生脚本 `evidence/architect_datasets.py`。

## pl_summary.csv

源文件 `Fig07_PL+Thickness+Ce_concentration.csv`（分号分隔、逗号小数，已转标准 CSV；数值未改）。

| 列 | 含义 | 单位 |
| --- | --- | --- |
| `sample` | 样品标签 A–H | — |
| `pl_summary_au` | 该样品的 PL 汇总强度（源文件列名 `PL intensity`） | a.u. |
| `thickness_nm` | 膜厚 | nm |
| `ce_pct` | 铈含量（源文件列名 `Ce concentration`，表头单位标 `%`） | %（原子分数百分数） |

## pl_spectra.csv

源文件 `Fig08_PL_data.csv`（已转标准 CSV；数值未改、未平滑、未归一化）。

| 列 | 含义 | 单位 |
| --- | --- | --- |
| `wavelength_nm` | 发射波长，195–1042.5 nm，步长 0.5 nm，1,696 点 | nm |
| `A` … `H` | 对应样品的室温 PL 强度 | a.u. |

## 已知限制（源数据集自身，非本任务引入）

- 每样品一条谱，无重复、无误差棒。
- 强度为任意单位，未给出仪器响应校正或跨样品归一化说明。
- 数据集中没有 PL 的激发波长、功率、狭缝、收集几何（反射/透射）与样品面积。
- 没有沉积条件、样品在基片上的位置、测量顺序。
- 全部样品为退火态薄膜（源 Readme：annealed YAG:Ce thin films）。
- 源 Readme 标明的文件名为 `Fig08_PL_intensity.csv`，实际文件名为 `Fig08_PL_data.csv`。
