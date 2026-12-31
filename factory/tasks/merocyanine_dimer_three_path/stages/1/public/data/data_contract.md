# 阶段 1 数据说明

来源：Zenodo record 7799082（DOI 10.5281/zenodo.7799082，CC-BY-4.0），论文 Vonhausen, Y. & Würthner, F., *Chem. Eur. J.* (2023), DOI 10.1002/chem.202300359。公开 CSV 由 `evidence/architect_datasets.py` 从 `source_data/chem.202300359_AdditionalData.xlsx` 派生，只做工作表拆分与长表转置，**数值未舍入、未筛选、未平滑**。

## `conc_293K.csv`

来源工作表 `Conc.-dep. 293 K`。293 K 下 3 个独立 Data Set（I/II/III），每个 Data Set 8 个总浓度 c0，共 24 条表观摩灭系数谱，每条 1101 个波长点（250–800 nm，0.5 nm 步长）。共 26,424 数据行。

| 列 | 含义 |
| --- | --- |
| `data_set` | 原始工作簿中的 Data Set 标签（I、II、III）；各 Data Set 的配制关系需由解题方自行核对 |
| `c0_M` | 名义总浓度（M） |
| `wavelength_nm` | 波长（nm） |
| `epsilon_M-1cm-1` | 表观摩灭系数 ε（M⁻¹cm⁻¹），作者按 Lambert–Beer 定律由吸光度换算、按溶剂密度温度校正并做 offset 校正 |

各 Data Set 的 8 个 c0 都是约 3 倍稀释序列，范围约 2×10⁻⁷–6×10⁻⁴ M（Data Set II/III 的 c0 与 Data Set I 的关系请自行由数据核对）。ε 在 800–750 nm 基线区可为负（offset 校正结果）；400–650 nm 可见区负值占比很低。

## `global_fit_293K.csv`

来源工作表 `Global Fit` 的 293 K 两列。作者全局拟合给出的单体 M 与二聚体 D 物种摩尔消光系数，仅覆盖 400–650 nm（501 个点，0.5 nm 步长）。共 501 数据行。

| 列 | 含义 |
| --- | --- |
| `wavelength_nm` | 波长（nm） |
| `eps_M_293K` | 293 K 单体物种谱 ε_M（M⁻¹cm⁻¹） |
| `eps_D_293K` | 293 K 二聚体物种谱 ε_D（M⁻¹cm⁻¹） |

注意：

- 该物种谱是作者全局拟合的**产物**，不是独立测量；工作簿不含拟合参数、权重或残差。用它反推 K 只能作一致性/方法学检查。
- 物种谱窗口只有 400–650 nm，而浓度谱覆盖 250–800 nm；任何逐谱二态分解只能在公共窗口（建议 450–600 nm）进行，不能使用 250–400 nm 强吸收带。
- 工作簿内无 ITC 原始数据、无重复测量误差、无仪器/光程等实验元数据（光程已隐含在作者的 ε 换算中）。不得编造。
- 数据含 3 个 Data Set 的独立重复，可用于比较同一温度下 K 的复现性。
