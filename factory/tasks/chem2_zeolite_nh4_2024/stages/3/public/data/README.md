# 阶段 3 数据说明（再生/回收质量平衡 + ICP 阳离子）

1) `recovery_mass_balance.csv`
来源：6 个 `*Recovery*.xlsx` 中明确标注的 `Average` 行（HRASWW A-R-A 的 `Mass Balance`、HRASWW 1A R1-3 的 `RE & BBF`、HRASWW 1A R4-6 的 `BBF`、SynthWW 3A(1A) 的 `BBF`、SynthWW 2A (LFD) 的 `BBF`、SynthWW A-R-A trial 2 的 `BBF`、SynthWW trial 1 的 `BBFs`）。
字段：`system`、`method`、`source_file`、`source_sheet`、`solid_bbf_g_per_kg_fw`（固相 BBF 湿重）、`solid_bbf_g_per_kg_dw`（干重）、`n_recovered_mg`、`theoretical_total_n_mg`、`recovery_pct_from_total`、`recovery_pct_from_removed`、`loss_pct`、`notes`。
备注：原表中两种回收率的分母定义不统一（from total = 回收/理论总 N；from removed = 回收/实际去除量），部分行出现 >100% 与负损失；空单元格 = 该 sheet 未给出对应量。跨方法不可直接排序。

2) `icp_cations_sms1_9.csv`
来源：`source_data/ICP analysis-Treated wastewater-Adsorption Outputs.xml`，sheet `Chosen` 的 ExtCal.Average 原始值 × 同工作簿 `Metadata` 的稀释倍数（Volumetric flask / Sample V × Dilution；SMS 1–9 的倍数见 `dilution_factor` 列）。`Chosen` 行有跳空单元格（SpreadsheetML `ss:Index`），必须按列位置解析，不能按顺序追加。换算结果与工作簿 `Averages` 表的换算值相差约 1%（重复测量/平均差）。
字段：`sample_id`（SMS 1–9）、`stream`（influent = HRAS 进水；effluent = HRAS 出水，即沸石柱进水；column_effluent_Z = 柱出水 Z1/Z2/Z4）、`replicate`、`dilution_factor`、`ca_mg_l`、`mg_mg_l`、`na_mg_l`、`k_mg_l`。
备注：`Chosen` 表中存在同名波长列的重复区块，本文件使用首个 Radial 列区块（与 `Averages` 表列头一致）；无 pH 或其他阳离子通道。
