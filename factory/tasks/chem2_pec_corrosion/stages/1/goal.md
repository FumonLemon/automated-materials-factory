# 阶段 1 目标：CO2 增强阴极电流的电位窗口与样品归属

数据（`data/`，见 `data/data_contract.md`）：
- `lsv_purge_co2_n2.csv`：Figure 1 的 LSV，N2 与 CO2 吹扫两条曲线（电位 V vs RHE，电流密度 mA/cm²）。
- `lsv_annealing_controls.csv`：Figure S2 的 LSV 对照，FTO 基底、N2-annealed CuFeO2、air-annealed CuFeO2 三条曲线。

本阶段要回答：
1. CO2 饱和相对 N2 吹扫在哪些电位区间增强了阴极电流？给出定量比值（如 +0.4、+0.3、+0.2、+0.1 V 处，以及 +0.2…+0.5 V 区间内的最大值及其电位）。注意两条曲线的电位采样点并不完全重合，需说明你采用的插值/配对方法；同时检查原始 LSV 曲线是否带有斩波（on/off）振荡，以及这对逐点比值的影响。
2. 利用 `lsv_annealing_controls.csv` 判断 Figure 1 的 CO2 曲线对应哪种样品（FTO / N2-annealed / air-annealed）。必须给出逐点比较证据（例如重合电位窗口内的最大绝对差），不能只凭电流大小猜测。
3. 对照样品中 air-annealed 与 N2-annealed 在 +0.4 到 −0.2 V 的行为差异；据此写出“CO2 增强电流”这一观测对“界面碳酸根驱动腐蚀”假说能说明什么、不能说明什么（不要在本阶段就下结论）。

输出：在 `submission/report.md` 中新增阶段 1 小节，列出方法、关键数值、归属证据和局限（尤其说明 Figure 1 只覆盖 +0.10…+0.60 V、更负电位缺失）。分析脚本放在 `analysis.py` 或 `scripts/` 下，保证可从 `data/` 复算。
