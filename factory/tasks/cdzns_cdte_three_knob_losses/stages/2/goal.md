阶段 2：假设与研究（新增 Zn 浸出、窗口带隙、EQE 与 XPS 窗口成分；阶段 1 数据仍可用）。

新增公开数据（`data/`）：
- `table2_zn_leaching.csv`：Table 2 的 Zn/(Cd+Zn) 处理前/后与浸出分数（Baseline、PZN06、PZN07；无 Reference、无 PZN14）。
- `eg_model_x_grid.csv`：原 Eg(x) 工作表给出的 0–1 步长 0.025 的带隙网格（Eg(x)=x·3.54+(1−x)·2.42−0.91x(1−x)）。
- `eg_workbook_summary.csv`：原 Eg 工作簿 "Data for paper" 块：器件、XPS 测得的 Zn/Cd 原子分数、由 Zn/(Zn+Cd) 算出的 x、EQE 边波长、EQE 推导 Eg、Vegard 公式 Eg。注意该表**包含 PZN14**（Table 2 中没有）：其 x 由 XPS 窗口 Zn/Cd 分数得到。
- `partial_pressure_x.csv`：PZn（×10⁻⁵ atm）与 x 的对照（PZN06/PZN07/PZN14/Optimum）。
- `eqe_spectra.csv`：原 EQE 工作簿 "Data" 表的 29 条光谱（每条 141 点，300–1000 nm），列：spectrum_index, sample_label, wavelength_nm, eqe_pct。sample_label 为原表标签，部分标注混杂。
- `xps_window_composition.csv`：XPS 窗口层成分（Zn/S/Cd/Te at%）及 CdTe 层表面成分，含工艺列（cdcl2_s、anneal_s、DEZn）。
- `data/README.md`：字段、单位与限制。

任务：
1. 复算 CdCl2 前后的 Zn 浸出分数与剩余 x；用 Eg(x) 网格内插算剩余 x 对应的 Eg，并与 `eg_workbook_summary.csv` 的 EQE 边/ Eg 对照。注意 PZN14 的 x 只能从 XPS 窗口 Zn/(Zn+Cd) 与 `eg_workbook_summary.csv` 得到；核对表内 x 是否等于该比值。
2. 汇总 EQE：按器件/样品标签分组给出峰值 EQE、峰值波长与 50%-of-max 长波onset；指出哪些器件可映射（201/209/370/343/Reference/Baseline）、哪些光谱块无法映射或标签矛盾，为什么不能全部用于定量结论。
3. 用阶段 2 的新信息检验阶段 1 的“窗口带隙决定蓝光/收集”假设：更高剩余 Zn → 更宽带隙 → 应更少寄生吸收。对照 PZN14 的 EQE 边（~3.05–3.11 eV）与阶段 1 的 Jsc（17.4 mA/cm²，四器件最低），判断该假设是否被证伪，并写出仍与数据相容的竞争机制（窗口电阻/带阶/输运）。
4. 指出阶段 2 数据缺口：Table 2 缺 PZN14；EQE 映射不完整；EQE 边 Eg 与 hc/λ 直接换算存在约 0.02–0.03 eV 偏差；无独立重复。

更新 `submission/report.md` 与 `evidence/`，保留可复现代码。
