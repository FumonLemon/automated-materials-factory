阶段 1：探索与发现。

公开数据在 `data/`：
- `synth_breakthrough_curves.csv`：合成 HRAS 废水沸石柱突破曲线，列 `flow_bv_per_h`、`replicate`、`veff_bv`（床体积 BV，进水累计）、`nh4_n_effluent_mg_l`（出水 NH4+-N，mg/L）。
- `synth_breakthrough_conditions.csv`：各流速/平行的进水 C0（mg N/L，即 `veff_bv=0` 时的浓度）、沸石质量（g）、床体积（mL）、流量（mL/min）。

任务：
1. 对每根柱计算动态吸附容量 q（mg N/g 沸石）：用突破曲线与进水 C0 的差值对出水体积积分（1 BV = 床体积 mL，按梯形法，从 V=0 起算；若某柱缺 0 BV 行，用 conditions 的 C0 补 (0, C0) 起点，不外推），再除以沸石质量。
2. 逐柱计算 BT10 与 BT50（出水 C/C0 达到 0.1 / 0.5 时的 BV，线性插值；采样不足时可报告 null）。
3. 比较 5、10、25、40 BV/h 四组的 q（均值±标准差）与 BT10/BT50 组均值/范围（注意相邻组低端可能重叠），判断流速主要影响的是“容量”还是“突破形状/传质”。

产物：`submission/report.md`、`evidence/stage1_metrics.csv`（每柱一行：flow、replicate、q_mg_per_g、bt10_bv、bt50_bv）、可复现代码。
