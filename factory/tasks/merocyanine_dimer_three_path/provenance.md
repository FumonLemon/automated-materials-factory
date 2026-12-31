# 来源记录

- 数据：Zenodo record 7799082，*Additional Data for "Concentration-, Temperature- and Solvent-Dependent Self-Assembly: Merocyanine Dimerization as a Showcase Example for Obtaining Reliable Thermodynamic Data"*
- 数据 DOI：https://doi.org/10.5281/zenodo.7799082；记录页：https://zenodo.org/records/7799082
- 数据许可：CC-BY-4.0（`source_data/zenodo_record.json` 中 `metadata.license.id = cc-by-4.0`，2026-12-31 核对）
- 数据发布：2023-04-13；单一工作簿 `chem.202300359_AdditionalData.xlsx`（2,921,863 B），9 个工作表
- 文件校验：`source_data/SHA256SUMS.txt`（`shasum -a 256` 核对通过）
  - `chem.202300359_AdditionalData.xlsx`：`33e7745473ed20732b1bebcf3e93e6cebfe725b3019ea982b34601aaac0e2d93`
  - `zenodo_record.json`：`72c2d8d0827f823542ac200e52507ced66f5846868baf693b854d72d849fc30d`
- 论文：Vonhausen, Y., & Würthner, F. (2023). *Concentration-, Temperature- and Solvent-Dependent Self-Assembly: Merocyanine Dimerization as a Showcase Example for Obtaining Reliable Thermodynamic Data*. Chemistry – A European Journal. DOI: https://doi.org/10.1002/chem.202300359
- 绑定说明：Zenodo `related_identifiers` 为 `relation=isSupplementTo`、`identifier=10.1002/chem.202300359`。
- 背景：工作簿包含浓度依赖（288/293/313/333 K）、温度依赖（3 个名义浓度 × 10 温度）、溶剂依赖（CH₂Cl₂/1,4-dioxane 36 个组成）的 UV/Vis 表观摩灭系数谱，以及作者 Global Fit 给出的 M/D 物种谱（400–650 nm）。表内文字注明 ε 由吸光度按 Lambert–Beer 定律换算、按溶剂密度温度校正并做 offset 校正。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py` 从 `source_data/chem.202300359_AdditionalData.xlsx` 派生，**未改动数值**（仅按工作表/Data Set 拆分并转为长表；数值以原 xlsx 单元格浮点值写出，未舍入、未筛选、未平滑）：

| 公开文件 | 源工作表 | 派生操作 | 规模 |
| --- | --- | --- | --- |
| `stages/1/public/data/conc_293K.csv` | `Conc.-dep. 293 K` | 3 个 Data Set 长表 | 24 谱 × 1101 点 = 26,424 行 |
| `stages/1/public/data/global_fit_293K.csv` | `Global Fit`（293 K 两列） | 取 293 K 的 M/D 两列 | 501 行 |
| `stages/2/public/data/conc_288K.csv` | `Conc.-dep. 288K` | 同上 | 26,424 行 |
| `stages/2/public/data/conc_313K.csv` | `Conc.-dep. 313 K` | 同上 | 26,424 行 |
| `stages/2/public/data/conc_333K.csv` | `Conc.-dep. 333 K` | 同上 | 26,424 行 |
| `stages/2/public/data/global_fit_species.csv` | `Global Fit`（全部 4 温度） | 取 288/293/313/333 K 的 M/D 列 | 501 行 |
| `stages/3/public/data/temp_dep_2e-4M.csv` | `Temp.-dep. 2E-4 M` | 3 个 Data Set 长表 | 30 谱 × 1101 = 33,030 行 |
| `stages/3/public/data/temp_dep_2e-5M.csv` | `Temp.-dep. 2E-5 M` | 同上 | 33,030 行 |
| `stages/3/public/data/temp_dep_2e-6M.csv` | `Temp.-dep. 2E-6 M` | 同上 | 33,030 行 |
| `stages/3/public/data/solvent_dep_293K.csv` | `Solv.-dep. 293 K` | 3 个 Data Set 长表 | 36 谱 × 1101 = 39,636 行 |

`evidence/reference_calc.py` 仅从上述公开 CSV 复算参考答案数值（输出见 `logs/reference_calc.txt`）。

## 未纳入公开数据的部分及原因

- 无其他工作表：xlsx 的 9 个工作表全部覆盖（8 张光谱表 + Global Fit）；无遗漏数据。
- 摘要提到 ITC 作为独立参考，但本 Zenodo 包不含 ITC 原始表；任务明确“不得声称可复算 ITC 对比”。
- 工作簿不含 Global Fit 的拟合参数、误差、权重、残差，也不含重复测量不确定度、仪器/光程/样品等实验元数据；不编造、不公开为假设值。
- 源工作簿存在至少一处 c0 标注与谱形不自洽的情况：数值原样保留在公开 CSV 中，按任务要求由解题方在阶段 2 自行审计并记录依据，派生时不静默修正。
- 温度表名义浓度只出现在工作表名，表内无 c0 行：公开 CSV 不补造 c0 列，标定任务留给阶段 3。
