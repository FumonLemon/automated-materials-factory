# 阶段 2 数据说明

来源与派生方式同阶段 1：Zenodo record 7799082（CC-BY-4.0），数值未舍入、未筛选、未平滑。

## 新增浓度序列

`conc_288K.csv`、`conc_313K.csv`、`conc_333K.csv` 分别来自工作表 `Conc.-dep. 288K`、`Conc.-dep. 313 K`、`Conc.-dep. 333 K`。每个文件 3 个 Data Set × 8 个 c0 × 1101 个波长点（250–800 nm，0.5 nm），各 26,424 数据行，列结构与 `stages/1/public/data/conc_293K.csv` 完全相同：

`data_set,c0_M,wavelength_nm,epsilon_M-1cm-1`

各温度各 Data Set 的 c0 都是约 3 倍稀释序列，范围为约 1.9×10⁻⁷–7.3×10⁻⁴ M；三个 Data Set 的配制关系请自行核对。

**数据审计要求**：浓度标注来自源工作簿原样；任务要求按 `goal.md` 逐列检查 c0 与谱形、相邻浓度及复算 K 的一致性。发现不一致时，应给出交叉验证证据和显式修正/剔除记录，不得静默改数。

## 新增物种谱

`global_fit_species.csv` 来自 `Global Fit` 工作表全部四列温度（501 个波长点，400–650 nm），共 501 数据行，列：

`wavelength_nm,eps_M_288K,eps_D_288K,eps_M_293K,eps_D_293K,eps_M_313K,eps_D_313K,eps_M_333K,eps_D_333K`

这些 M/D 物种谱是作者 Global Fit 产物，仅覆盖 400–650 nm；不含拟合参数、误差或残差，不能用于独立验证 Global Fit 的模型阶数或加权方案。

## 其他

- 无 ITC 原始数据，不能复算 ITC 热力学参数。
- 无重复测量不确定度、无实验元数据；不得编造。
- 阶段 1 的 293 K 浓度与物种谱仍在工作区，可与本阶段文件联合使用。
