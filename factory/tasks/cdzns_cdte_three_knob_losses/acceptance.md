# 验收条件

- `submission/report.md` 存在，引用阶段 1 的 `table1_process.csv` / `table3_device_metrics.csv` / `jv_curves.csv`、阶段 2 的 `table2_zn_leaching.csv` / `eg_model_x_grid.csv` / `eg_workbook_summary.csv` / `eqe_spectra.csv` / `xps_window_composition.csv`、阶段 3 的 `xps_depth_profiles.csv` / `xrd_patterns.csv` / `w_per_gte_benchmark.csv`，并给出具体数值。
- `evidence/` 至少含：阶段 1 原始 J-V 复算汇总表（每电池 Jsc/Voc/PCE/FF，CSV）；阶段 2 Zn 浸出与 Eg(x)/EQE 汇总表（CSV）；阶段 3 XPS 深度 S 汇总表与 XRD 峰位表（CSV）；以及可复现代码（`analysis.py` 或 `scripts/`），代码能仅从公开 CSV 复算上述数值。
- 报告明确写出 PCE 复算公式（PCE = |V·J|max / 100 mW/cm² × 100）与 Voc/Jsc/FF 的取值/插值方法。
- 阶段 1 数值：写出 Table 3 四器件 best η（2.74 / 7.08 / 8.83 / 6.09%）、Rs（10.5 / 3.0 / 3.0 / 8.1）、Voc（483 / 584 / 644 / 591 mV）、FF（47.9 / 60.1 / 69.8 / 56.1%）；并给出至少 3 个原始 J-V 复算结果（如 Reference 209 b3 2.74%、PZN07 370 c4 8.83%、PZN14 343 a4 6.09% 或 343 d5 6.73%、PZN06 201 b4 7.37%），指出 PZN06 raw best 7.37% 高于 Table 3 7.08%（PZN14 raw best 6.73% 亦高于 6.09%），四器件排序稳健。
- 阶段 1 给出三段分解结论：CdCl2 主提升 Jsc（11.0→19.4）并降 Rs（10.5→3.0）；空气退火主提升 Voc（584→644 mV）与 FF（60.1→69.8%）且 Rs 不变；过量 Zn（PZn 6.9e-5→1.4e-4）使 Rs 3.0→8.1、FF 降至 56.1%。
- 阶段 2 数值：Table 2 浸出（PZN06 0.60→0.24、PZN07 0.70→0.33、Baseline 0.70→0.63）；用 Eg(x) 算出 x=0.24→约 2.52 eV、x=0.33→约 2.59 eV、x=0.63→约 2.91 eV；指出 PZN14 不在 Table 2 但 `eg_workbook_summary.csv` 给出 x≈0.76（XPS Zn/(Zn+Cd)=0.762）对应 Eg 约 3.05–3.11 eV。
- 阶段 2 EQE：给出 PZN06/201 组峰值约 79–80%、50% onset 845 nm，Reference/209 组峰值约 47–52%、onset 825 nm，PZN07 370 c4 76.7%/835 nm，以及 343 组蓝移（810–815 nm）；指出 29 条光谱中存在不能映射到 Table 1/3 器件的块与标签混杂。
- 阶段 2 明确检验并否定“窗口 Eg 越宽 → Jsc 越高”：PZN14 窗口 Eg 最高（~3.1 eV）但 Jsc 17.4 最低，损失主要在 Rs/FF。
- 阶段 3 数值：XPS 深度 600–5000 s 体内 S 平均——Reference 0.00、PZN06 ≈2.05、PZN07 ≈1.96、PZN14 ≈0.84 at%（并给出 630/1230/1830 s 或 620/1220/1820 s 点的 S：如 PZN06 1.90/1.39/1.78，PZN07 2.20/1.57/1.31，PZN14 1.30/0.00/0.65，Reference 全 0）；Zn 在所有器件 CdTe 体内为 0。
- 阶段 3 XRD：给出 CdTe(111) 峰位（23.77–23.82°）与 36–40° 最强峰（Reference 38.17°/I≈3.6，PZN06 39.57°/I≈18.4，PZN07 38.21°/I≈81.2，PZN14 39.52°/I≈12.0），并指出 38.2° 强峰仅 PZN07 显著，单峰不能指认物相。
- 阶段 3 结论：PZN14 体内 S 最低（约为 PZN07 的 0.43）却 Rs 8.1、FF 56.1%、PCE 6.09%，据此否定“高 Zn 抑制 S 扩散因此有利”，并将 PZN14 损失归因到输运/串联电阻（同时说明无法唯一区分窗口电阻/界面带阶/晶界）。
- 阶段 3 W/gTe：给出 0.601（本合金 8.8%/500 nm）、0.244（本合金 16.1%/2250 nm）、1.509（First Solar 22.1%/500 nm），
  至少计算 2.46 倍与 0.40 两个比值并说明基准表性质；同时说明该表口径按 1 mW/cm² 入射才与数值一致
  （按 100 mW/cm² 会大 100 倍；原表 "W/m²=1" 标签自相矛盾，须指出）。
- 报告量化数据局限：PZN14 无 Table 2；EQE 映射不全与标签混杂；PZN06 raw/Table 3 差 4%；工艺变量非单因子（PZN 同时变化）；原始曲线样本数少；XPS 无溅射率标定/时间偏移；XRD 窗口窄且归一化；W/gTe 含换算/假想行。
- 报告注明数据来源与许可（Zenodo 265506，DOI 10.5281/zenodo.265506，CC-BY-4.0；论文 DOI 10.1016/j.matchemphys.2017.01.067），并给出受限工艺判断。
