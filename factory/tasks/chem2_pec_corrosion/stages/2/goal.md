# 阶段 2 目标：界面 pH 与碳酸根/碳酸氢根相对响应

本阶段新增数据（`data/`，见 `data/data_contract.md`）：
- `interfacial_ph.csv`：Figure 7 的 SERS 界面 pH 与体相 pH（条件 a、b 各 10 个电位点，含误差列）及同电位电流密度。
- `sers_carbonate_bicarbonate.csv`：Figure S11 的碳酸根/碳酸氢根 SERS 峰面积与报告的比值（条件 a、b 各 10 点）。
- `sers_fixed_ph_spectra.csv`：Figure 6a 固定 pH 序列的 SERS 谱（6 个 pH，960–1120 cm⁻¹）。

在阶段 1 的基础上回答：
1. 计算每个条件各电位点的 ΔpH = pH_SERS − pH_bulk。界面碱化在哪个电位/条件下最强？给出 ΔpH 范围、均值、极值电位及 ΔpH 与电位的 Pearson 相关系数。误差列与 ΔpH 的量级相比如何，结论是否稳健？
2. 对 `sers_carbonate_bicarbonate.csv` 检查“报告的比值”能否由同行的两列峰面积复算（carbonate_area / bicarbonate_area）。条件 a 与条件 b 是否自洽？给出定量诊断（不一致行数、报告值/重算值倍数范围），并指出哪一列可以当作可靠的碳酸根/碳酸氢根代理。
3. 用固定 pH 标定谱提取 1008–1024 cm⁻¹（碳酸氢根）与 1064–1074 cm⁻¹（碳酸根）两峰的峰高，计算 I_carb/I_bicarb 随 pH 的变化，并内插出 I_carb = I_bicarb 的交叉 pH（说明用峰高还是峰高比、结果约多少）。
4. 综合回答：阴极极化时界面是否碱化、碳酸根相对信号是否随电位增强、碳酸根/碳酸氢根比与 ΔpH 的相关性如何（同电位配对，n=10）。交叉 pH 与阶段 1 的电位窗口一起暗示了什么？本阶段新增信息为什么迫使下一步去检查表面组成和实际产物（而不是只凭 SERS 就定论）？

输出：更新 `submission/report.md` 阶段 2 小节（含数值、相关性、S11b 自洽性审计与局限）；脚本可复算 `data/` 中所有数值。
