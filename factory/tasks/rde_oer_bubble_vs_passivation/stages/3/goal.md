阶段 3：加入表面、几何对照与长时数据。新增公开：
- `cycle_initial_potential.csv`（`Fig.3C`、`Fig.3D`：RDE vs iRDE 各 6 个循环的初始电位）；
- `eds_oxygen.csv`（`Fig.5F`：0–53 min、catalyst-free 与 catalyst-coated 区域的 EDS 氧含量）；
- `raman_gd.csv`（`Fig.5G`：同时间点的 G/D 拉曼强度比）；
- `longterm_trace_envelope.csv`（`Fig.7F`：ECDIrOx-Ti-iRDE 与 IrOxNP-Ti-iRDE 的长时间 E(t) 包络，分箱 60 s / 1 s）；
- `catalyst_comparison.csv`（`Fig.7G` SICPMS 与 `Fig.7H` 2 mgIr cm⁻² 寿命）；
以及 `data_contract.md`。此前阶段的 CSV 仍在工作区。

任务：
1. 几何对照：由 `Fig.3C` 计算 RDE 与 iRDE 从第 1 到第 6 循环的初始电位总漂移、逐循环增量及两者比值（并给出起始电位差）；判断“去除气泡滞留的 iRDE 应显著降低漂移”这一气泡假设预测是否成立。对 `Fig.3D` 先做量级检查：其值 10⁻⁵–10⁻⁴ 与列名 `Einitial(RHE) / V` 不符，须指出该异常并说明能否/如何引用（若引用其相对变化，须标注量纲不明）。
2. 表面随时间：报告 `eds_oxygen.csv` 与 `raman_gd.csv` 在 0/5/10/43/53 min 的变化（两区域分别给出起止值与 43 min 值）；指出在数据文件未注明样品/基底的情况下，“这些数值直接归属 Ti 表面氧化”是推断而非表内事实，并说明区域差异（coated vs free）可能混入催化剂层自身氧信号。Raman 表第三列的 `error / wt%` 单位与量纲问题须指出。
3. 长时与催化剂对比：用 `longterm_trace_envelope.csv` 的 `E_max_V` 计算两条轨迹首次超过 2.5 / 3 / 5 V 的时间、结束时电位与最大值；对比 `catalyst_comparison.csv` 的 SICPMS 比与寿命比。讨论“SICPMS 越高寿命越长”与“SICPMS 是降解量”的预期方向是否一致；指出 `Fig.7F` 的 ECD 轨迹（20 h、最高 2.67 V）与 `Fig.7H` 的 ECD 寿命 1.433 h 不自洽，而 NP 的 0.412 h 与 0.4 h 接近；数据集能否解释此差异？
4. 综合决策：结合三阶段全部证据，给出“电位飙升主要来自气泡堵塞还是 Ti 基底钝化”的可证伪判断，写明支持点、反证/未决点（例如 RDE 漂移略大于 iRDE 是否仍给气泡留有小角色；`Fig.2D` Au 的尖峰与负读数更像记录异常而非物理气泡事件；无重复、无条件元数据），以及至少两条具体可执行的后续验证（如 iRDE 上比较 Au/Ti 基底、电解液 ICP-MS 测 Ti、带重复的表面 XPS/EDS 时间序列、`Fig.7H` 寿命判据的原始定义）。
5. 明确列出所有未公开/未解决项（测量条件、`SICPMS/Sgal` 与寿命定义、`Fig.3D` 量纲、`Fig.5` 样品归属、`Fig.7F` vs `7H` 差异）。

更新 `submission/report.md` 与 `evidence/`。不得把推断写成数据表事实，不得宣称统计显著或因果；结论须允许“基底钝化为主、不能完全排除气泡次作用”这类有条件的表述，并给出使其被证伪的条件。
