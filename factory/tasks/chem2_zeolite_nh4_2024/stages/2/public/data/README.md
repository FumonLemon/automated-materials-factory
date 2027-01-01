# 阶段 2 数据说明（第二套突破曲线 + KCl 饱和容量对照）

1) `hras_series_breakthrough_curves.csv`
来源：`source_data/HRASWW_Breakthrough Model_Zeolites_R1-3.xlsx`，sheet `R1-3`（只取 `Veff`/`NH4+-N` 数据区，其后为 Thomas/Adams-Bohart/Yoon-Nelson 模型拟合区，不属于实验数据）。
字段：`replicate`（R1–R3）、`veff_bv`（BV）、`nh4_n_effluent_mg_l`（mg/L）。
条件：`hras_series_breakthrough_conditions.csv`，含各柱 C0、沸石质量 10.2 g、床体积 10 mL、流量 6.7 mL/min（≈40 BV/h）与工作簿 `Wastewater` 单元格原值。

2) `maxsat_kcl_extraction.csv`
来源：`source_data/SynthWW_Breakthrough Model_LFD Max Sat-Control_Zeolites_R1-3.xlsx`，sheet `BBF`（1 M KCl Extraction）。
字段：`sample`（Z1–Z3）、`zeolite_mass_g`、`kcl_volume_ml`、`dilution`、`nh4_n_raw_mg_l`（提取液原始浓度）、`mg_n_per_g_zeolite_fw`（湿重）、`mg_n_per_g_zeolite_dw`（干重）、`zeolite_humidity_fraction`（0.2236）。
备注：该饱和对照柱进液 NH4+-N 约 1320 mg/L，40 BV/h。提取的 `zeolite_mass_g` 为收到态（湿基，含 humidity 0.2236）；阶段 1 的装柱 `Mass (g)` 源表未注湿/干基，因此利用率比较须显式声明基假设并给两套值。
