# 阶段 1 数据说明（合成 HRAS 沸石柱突破）

来源：`source_data/SynthWW_Breakthrough Model_Zeolites_R0-3_Mod.xlsx`，4 个 sheet（`5 BVh`、`10 BVh`、`25 BVh`、`40 BVh`）。

字段：
- `flow_bv_per_h`：空床接触流速（BV/h）。
- `replicate`：柱编号（每流速按列顺序编号 R1–R4；源表列头为 R0–R3，40 BV/h 第 4 根柱源表为 R3）。
- `veff_bv`：累计处理床体积（BV）；0 BV 行即进水 C0。
- `nh4_n_effluent_mg_l`：出水 NH4+-N 浓度（mg/L）。
- `c0_nh4_n_mg_l`、`zeolite_mass_g`、`bed_volume_ml`、`flow_ml_per_min`：sheet 顶部实验条件。

备注：各柱末采样点 BV 不完全一致（个别柱只到 120–260 BV）；积分只到各自最后采样点。5/10/25 BV/h 的 R4 柱源表没有 0 BV 行，已用 `synth_breakthrough_conditions.csv` 的对应 C0 补 `(0, C0)` 起点（不补会漏掉 0–40 BV 的吸附量）。源表 `Mass (g)` 未注明湿基/干基。40 BV/h sheet 顶部没有 `Q (mL/min)` 数值（该列留空），按 40 BV/h × 10 mL 床体积折算约 6.67 mL/min（stage 2 同一流速文件记为 6.7 mL/min）。
