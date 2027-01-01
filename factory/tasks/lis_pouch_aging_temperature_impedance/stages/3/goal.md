# 阶段 3：验证与决策

在阶段 1–2 数据基础上，新增公开 `dv_peaks.csv`（0005，203 行：每个条件 × Cell1/Cell2 的 dV 峰 position/height/width）、`eis_example_spectrum.csv`（0002，51 行实验+拟合 EIS 示例）、`dv_dq_example.csv`（0004，1,120 行一条示例充电曲线与 dQ/dV）。

任务：

1. 对 `dv_peaks.csv` 逐 (condition, cell) 复算：点数、圈范围、`peak_position`/`peak_height`/`peak_width` 首→末变化；自行核对各条件 Cell1/Cell2 序列长度是否平衡并列出不一致项。
2. 比较 5 个温度条件的峰位变化方向：哪些温度上移、哪个温度下移，并检查与阶段 1 各温度 HV 占比变化是否方向一致（只作一致性观察，不得宣称因果）。
3. 计算每个条件的 Cell1/Cell2 在公共圈号上的平均 |Δpeak position| 与最大 |Δ|，比较快充组与温度组的大小（注明每组仅 2 电芯，不做显著性检验）；检查各条件末圈 peak height/width 是否存在 Cell 间异常分歧以及 Cell 级截断。
4. 用 `eis_example_spectrum.csv`：报告点数、实验与拟合的 Re 范围和最大 −Im，并比较实验与拟合 Re 的偏差作为该示例谱拟合质量的信息（仅示例，不能外推为全部条件的拟合误差统计）；指出它是一条无温度/DOD/圈号标签的示例谱，不能归因到某条件。
5. 用 `dv_dq_example.csv`：报告点数、电压范围、dQ/dV 范围与峰数；指出它是单条示例曲线、无圈号/条件标签，且表头单位 `dQ/dV [V/Ah]` 与 ReadMe 的 `[V/Ah]` 一致但与物理量纲可疑（应注明为原样记录，不做换算）；说明它不能替代全部条件的 dV 定量比较。
6. 做最终决策表：把每条待检验说法（shuttle 排序寿命；低温早衰是界面/扩散阻抗而非 shuttle；30 °C 阻抗优势；HV 平台是早期指标；快充 vs 快放不对称；40 °C 寿命排名；细胞分歧）标为“支持 / 否定 / 未决”，并写出依据数值与阈值；同时列出全部局限（无 post-mortem/SEM/电解液；单位缺失；errorbar 与 CE 定义缺失；单/双电芯无统计重复；0008/0009 无电芯标签；重复块；40 °C 删失；疑似异常点；DOD15 vs 10 % DOD）。
7. 写出至少两条可执行且可证伪的后续实验（如低温 EIS/DRT 与温度依赖、锂负极 post-mortem/SEM/XPS、对称电池或参比电极拆分界面、带重复电芯的 DOE、循环后 EIS/硫利用率），每条给出“支持哪种机制 vs 否定哪种机制”的判据。

写出最终 `submission/report.md` 与证据表/可复算脚本。
