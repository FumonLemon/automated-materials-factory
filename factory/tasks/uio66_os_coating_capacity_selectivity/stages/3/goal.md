阶段 3：加入平衡容量、孔隙/水竞争、结构稳定性与循环再生。新增公开：`isotherm_pfoa.csv`（4 材料 × 6 投加量水平 × 3 重复 = 72 行 PFOA 单组分等温线，含 `loading_mg`、`ce_ug_L`、`qe_ug_g`）、`isotherm_model_params.csv`（源表线性/非线性 Freundlich/Langmuir 拟合 R²、KF/n、KL/qmax、Kd、logKd、K_molar）、`n2_uptake_summary.csv`（6 个 N2 77 K 文件各系列的原始 uptake 汇总，无单位）、`dvs_water_summary.csv`（12 条水蒸气等温线原始 uptake 汇总）、`pxrd_peaks.csv`（两个 PXRD 文件各谱在 6.5–8.0°、8.0–9.5°、11–13° 窗口的峰位/峰强与比值）、`regeneration_cycles.csv`（4 材料 × 5 循环 × 3 PFAS 的吸附/再生分数与 SD）、`regeneration_recovery.csv`（4 材料 × 3 溶剂洗脱回收率），以及 `data_contract.md`。前两阶段 CSV 仍在工作区。

任务：
1. 等温容量：按 `material` 与 `loading_level` 从 3 个重复计算组均值，并报告每个材料的组均值最大值与单个重复最大值 `qe_ug_g`（两者口径均需列出及对应 `ce_ug_L`；参考答案的“实测最大 qe”采用单个重复最大值）、Ce 范围与 Kd。比较 OS 对母体 UiO-66 与 (F)4 的 qe_max/Kd 方向，指出与阶段 1 批式和阶段 2 痕量方向是否一致（高浓度单组分 vs 混合/痕量）。明确 `qe` 是源表已算好的单次值，不得用 Ce 反推或改写。
2. 模型审查：报告 `isotherm_model_params.csv` 中线性化与非线性 Freundlich/Langmuir 的 R² 与 qmax；逐材料比较 qmax 与实测最大 qe 的偏离，判断哪些材料/涂层存在严重外推或拟合不稳，并比较线性化与非线性两套 R²；明确 qmax 不能当实测饱和容量，模型拟合不能单独证明单层化学吸附机理。
3. 孔隙与水竞争：基于 `n2_uptake_summary.csv` 与 `dvs_water_summary.csv`（列名带 `_raw`、源 CSV 无单位表头），只做相对比较：逐材料计算 OS/PDMS 相对未涂层的 N2 最大 uptake 与 DVS 最大水吸附变化方向与百分比，比较两种涂层的孔隙保留差异；报告不同 PFAS 负载后 N2 uptake 的变化。必须报告数据质量问题：核对各 `source_file` 中同一 pristine 系列数值是否一致、是否存在疑似复制列，说明配对规则与取舍（建议按同 `source_file` 配对，并报告跨文件配对的差异）；不得计算 BET 或把原始读数写成 m²/g / cm³/g。
4. PXRD：基于 `pxrd_peaks.csv` 报告涂层与 PFAS 负载后 6.5–8.0°、8.0–9.5°、11.0–13.0° 三个窗口特征峰是否保留；逐系列检查 6.5–8.0° 窗口最大峰强是否归一化到约 1，指出归一化基准差异并说明为何不能直接跨系列比较峰强比；不得由 PXRD 单独证明“PFAS 进入孔道”或“OS 堵塞孔口”。
5. 再生与洗脱：报告 4 材料 5 循环的 PFOA/PFOS/GenX 吸附与再生分数范围及异常（首循环偏低、再生分数 >1 等）；报告材料 × 溶剂（MeOH、MeOH-NaCl、Acetone）的总回收率表，逐材料判断最优溶剂并说明最优溶剂是否依赖材料；比较各 PFAS 的再生分数与循环趋势，说明能否把 5 循环外推为长期稳定性。
6. 综合决策：结合三阶段证据回答核心问题——OS 涂层主要提高平衡容量、改变链长选择性还是改变动力学？对照三阶段 OS 效应方向是否一致，讨论动力学终点与批式/痕量可能存在的跨实验矛盾及其 C0/条件/批次原因；给出有条件的材料选择建议：按污染物链长/混合体系与所需指标（qe、Kd、动力学）说明哪些材料或涂层更适用、哪些母体或涂层不建议采用，并说明短链/GenX 的适用范围与限制；真实水体仍需 pH、离子强度、DOM/竞争离子与长期循环数据。列出仍未被数据检验的机制（无原位谱/分子模拟、无 PFOS/GenX 等温线、条件未记录）。不得把相关性写成因果，不得宣称统计显著。

更新 `submission/report.md`（保留阶段 1–2 内容并补充本阶段结论）与 `evidence/` 汇总表和可复现代码。所有数值须可由公开 CSV 复算，未记录条件写“未记录”，不得编造。
