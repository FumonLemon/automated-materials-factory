阶段 1：探索与发现（仅 UV-Vis 浓度效应，5 mg PIM，5–45 ppm MB，SDS=CMC）。

公开数据（`data/`）：
- `uvvis_5mg_meth.csv`、`uvvis_5mg_tert.csv`：PIM-SBF-Me / PIM-SBF-tBu 在 5–45 ppm 下的 UV-Vis 全谱（列：polymer, mb_ppm, series_type, time_min, series_index, series_label, wavelength_nm, absorbance）。每个浓度表（sheet）第 1 条 series 是对照（MB+SDS，无 PIM，Meth 与 Tert 共用同一对照），其余为加 PIM 样品。10 ppm 表的时间标签缺失（time_min 为空），按原表列顺序推测为 15/30/45(60) min；5 ppm 仅有 15/30 min，部分浓度时间点到 45/60/75 min 不等。
- `derived_removal_5mg.csv`：已按 `1 - (A664-A800)_sample / (A664-A800)_control` 计算的表观去除率（对照为同浓度同表第 1 条 series；10 ppm 的 time_min 为空）。可用它核对，但报告须自行说明公式与限制。
- `data/README.md`：字段与已知异常说明。

任务：计算并比较两种聚合物随浓度与时间的表观去除率；指出 15 min 时 Meth 与 Tert 的差异及其在 45 ppm 的反转；识别对照饱和（A664 最高 >5）与样品浊度（A800 最高约 1.24）对数值可靠性的影响；提出关于“孔结构 vs 表面化学/分散”的竞争假设并说明下一步需要什么数据。提交 `submission/report.md`、`evidence/` 汇总表与可复现代码（`analysis.py` 或 `scripts/`）。
