# 阶段 2 数据说明

- `table2_zn_leaching.csv`：由原 `Table 2.xlsx` 提取（与 Eg 工作簿中的 "Zn leaching effect after CdCl2" 表相同）。列：`device`、`zn_fraction_no_cdcl2`、`zn_fraction_after_cdcl2`（均为 Zn/(Cd+Zn) 比，非归一化 at%）、`leached_fraction`（处理前−处理后，或浸出占比；原表值：Baseline 0.07、PZN06 0.36、PZN07 0.37）。Table 2 不含 Reference 与 PZN14。
- `eg_model_x_grid.csv`：由原 `CdZnS Eg calculation as a function of x.xlsx` 的 `Eg (x)` 表 x=0–1 网格提取（x、E(g) eV）。原表同时给出 ZnS Eg=3.54 eV、CdS Eg=2.42 eV、弯曲系数 b=0.91。
- `eg_workbook_summary.csv`：由原工作簿 `Data` 表 "Data for paper" 块提取。原表列为 Zn、Cd（XPS 原子分数，保留两位小数的值）与 x=[Zn/(Zn+Cd)]；`eqe_edge_nm` 为"EQE"列（nm），`Eg_eqe_eV` 为"Eg (EQE)"列，`Eg_vegard_eV` 为 "Vegard's law" 列。Baseline 行只给出 x=0.63、eqe_edge_nm=430、Eg_eqe_eV=2.91，无 XPS Zn/Cd 分数与 Vegard 值（原表写 "OR"）。
- `partial_pressure_x.csv`：原工作簿 `Partial pressure data` 表。PZn 单位 ×10⁻⁵ atm；Optimum 为作者给出的最优（PZn 11.4，x=0.6），非实测器件行。
- `eqe_spectra.csv`：由原 `EQE.xlsx` "Data" 表提取 29 条光谱，每条 141 点（300–1000 nm，5 nm 步长）。`sample_label` 为原表两栏标题拼接（含 "Sample A"/"Set A" 等标签修饰，部分样品编号在不同块中重复或缺器件编号）；`spectrum_index` 为原表列序。部分块对应器件不在 Table 1/3 中（207/208/211/253/348/362/364 等），且同一器件有多个电池块。
- `xps_window_composition.csv`：由原 `XPS.xlsx` "Window comp data" 表提取。前几列为窗口层 XPS 成分（Zn/S/Cd/Te at%），`layer_*` 为 CdTe 层成分（Cd/Te/S/Cl at%），`DEZn_atm` 为原表分压数值（如 5.99e-5 atm），`DEZn_x1e-5_atm` 为原表末列的值（×10⁻⁵ atm 标度，参考列）。原表样本编号 209/201/370/343 分别对应 Reference/PZN06/PZN07/PZN14。
- 已知限制：
  - Table 2 含 Zn 浸出前后比值，但未说明测量方法（XPS/ICP），也无重复测量误差。
  - `eg_workbook_summary.csv` 中 PZN14 的 x=0.764 由 XPS 窗口 Zn=41.9 at% 与 Cd=13.1 at% 相除得到（42/13 表格值），与 `xps_window_composition.csv` 的 Zn/(Zn+Cd)=0.762 基本一致；PZN06 的 0.235 与 Table 2 的 0.24 基本一致，但两套 x 分母定义（Zn+Cd vs 含 S）不同，引用时须说明。
  - EQE 边缘 Eg 列（3.05/2.63/2.50/2.84/2.91 eV）与 hc/λ（λ=410/475/500/440/430 nm → 3.024/2.610/2.480/2.818/2.883 eV）相差约 0.02–0.03 eV，原表未说明拟合方法。
  - EQE 工作簿中 209 组标签混有 "Control 209" 与 "Reference 209"，且存在未标器件号的块，不能逐一严格映射到 Table 1 器件。
