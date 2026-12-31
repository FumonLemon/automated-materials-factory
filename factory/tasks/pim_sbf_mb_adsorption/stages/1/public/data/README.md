# 阶段 1 数据说明

- `uvvis_5mg_meth.csv` / `uvvis_5mg_tert.csv`：从 Dryad 原始 xlsx（`5_mg_Meth_...ppm.xlsx`、`5_mg_Tert_...ppm.xlsx`）逐单元格解析为长表，未修改数值。
  - `polymer`：METH（PIM-SBF-Me）或 TERT（PIM-SBF-tBu）。
  - `mb_ppm`：初始 MB 浓度（5/10/15/20/25/30/35/40/45 ppm）。
  - `series_type`：`control`（同表第 1 条 series，MB+SDS 无 PIM）或 `sample`（含 5 mg PIM）。
  - `time_min`：从原始 series 标签解析（15/30/45/60/75）；10 ppm 表标签无时间，留空。
  - `series_index`：该表内 series 序号（0 = 对照）。
  - `wavelength_nm`、`absorbance`：原始波长/吸光度。
- `derived_removal_5mg.csv`：表观去除率 % = 100 × (1 − (A664−A800)_sample / (A664−A800)_control)，A664/A800 取 664 nm 与 800 nm 处吸收（缺失时取最近点）。
- 已知异常（来自原始数据，不是任务包引入）：
  - 同一浓度的 Meth 与 Tert 对照数值完全相同（共用对照，无独立重复）。
  - 对照 A664 从 5 ppm 的 1.09 升至 45 ppm 的 5.22（超出常规线性范围）；40/45 ppm 对照峰位移至 653/663 nm；部分浓度对照 A800 为 0.15–0.22。
  - 含 PIM 样品 A800 普遍达 0.44–1.24，残余峰位跨 660–696 nm（早期 660–666 nm，后期/高去除率样品多在 684–696 nm；散射/斜率混杂）。
  - 5 ppm Meth 15 min 的 A664=A800=0.822（校正值 0），100% 只是基线残差上限。
  - 时间点不齐：5 ppm 仅 15/30 min；Meth 30/35 ppm 止于 45 min；Tert 40/45 ppm 止于 60 min 等。
- 未提供溶液体积、稀释倍数、校准曲线与摩尔吸光系数，因此只能算相对表观去除率，不能算平衡吸附量 qe。
