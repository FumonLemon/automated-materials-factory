# 验收条件

- `submission/report.md` 存在，引用阶段 1 的 `uvvis_5mg_meth.csv` / `uvvis_5mg_tert.csv`、阶段 2 的 `bet_summary.csv` / `gpc_summary.csv` / `ftir_5ppm.csv`、阶段 3 的 `uvvis_dose_10ppm.csv`，并给出具体数值。
- `evidence/` 至少含：阶段 1 按浓度/时间的表观去除率汇总表（CSV）；阶段 2 表征对比表；阶段 3 剂量—时间去除率汇总表；以及可复现代码（`analysis.py` 或 `scripts/`），代码可从公开 CSV 复算这些数值。
- 报告明确写出表观去除率定义 `100 × (1 − (A664−A800)_sample / (A664−A800)_control)`，并说明 A664、A800 取值与对照来自同浓度表第 1 条 series。
- 报告给出：25 ppm 15 min Meth ≈68% vs Tert ≈45%（或 30 min ≈96% vs ≈79%），以及 15 min 差异在 45 ppm 反转为 Tert 更高（≈43% vs ≈36%）。
- 报告给出 BET 数值（Me 752.75、tBu 882.05 m²/g；孔容 0.5858 vs 0.7288 mL/g）与 GPC Mw（75,077 vs 110,553 Da），并据此判定“比表面单独决定早期去除率”的假设被否定；FTIR 给出 2920 cm⁻¹ 附近 %T 比较（SDS 17.00 < Tert 61.18 < Meth 67.35）。
- 报告给出阶段 3 数值：1 mg 15 min Meth ≈66.7% vs Tert ≈38.6%；Tert 1 mg 105 min ≈77.9%；10 mg 15 min 两者 ≈94–96%（差异约 2 个百分点），并指出 10 mg 的 A800 升至 0.75–1.62 造成散射混杂。
- 报告量化数据局限：对照 A664 最高 ≈5.22（饱和）、样品浊度/基线、无独立重复、10 ppm 标签缺失、无法换算 qe、仅有 SDS 单一条件。
- 报告包含最终受限建议（材料/剂量/接触时间选择）与数据来源（Dryad 10.5061/dryad.n2z34tmtq，CC0；论文 DOI 10.1098/rsos.200741）。
