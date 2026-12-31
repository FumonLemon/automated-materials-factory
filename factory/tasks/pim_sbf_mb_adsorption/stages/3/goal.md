阶段 3：验证与决策（新增 10 ppm MB、1 mg vs 10 mg PIM 的剂量—时间 UV-Vis）。

新增公开数据（`data/`，与阶段 1/2 累积可用）：
- `uvvis_dose_10ppm.csv`：10 ppm MB、1 mg 或 10 mg PIM-SBF-Me/tBu、15–105 min 的 UV-Vis 全谱（列：polymer, dose_mg, time_min, wavelength_nm, absorbance；共 16 条 series）。
- `derived_metrics_dose_10ppm.csv`：每条 series 的 A800、A664 与校正值 A664−A800（去除率需用阶段 1 的 10 ppm 对照校正值 1.7994 计算）。
- `data/README.md`：字段与限制说明。

任务：用 10 ppm 对照（阶段 1 中 10 ppm 表的 control，A664−A800=1.7994）计算 1 mg 与 10 mg 的表观去除率；检验提高剂量是否补偿 Tert 的早期速率劣势，并比较 1 mg 下 Tert 的长时间行为（至 105 min）。必须指出 10 mg 条件下 A800 升至 0.75–1.62、残余峰位在 684–687 nm 的散射/基线混杂，并评估 10 mg 结果“接近完全去除”的可信度。最后给出材料—剂量—接触时间的受限建议与完整局限，完成最终 `submission/report.md` 与 `evidence/`。
