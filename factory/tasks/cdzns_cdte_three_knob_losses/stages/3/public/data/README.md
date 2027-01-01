# 阶段 3 数据说明

- `xps_depth_profiles.csv`：由原 `XPS.xlsx` 的 4 个原始深度表（`209 raw`/`201 raw`/`370 raw`/`343 raw`）解析。列：`device`（Reference/PZN06/PZN07/PZN14，由器件编号 209/201/370/343 映射）、`sheet`（原表名）、`etch_time_s`、以及 XPS 原子百分比 `In3d5`、`O1s`、`Zn2p3`、`S2p`、`Cd3d5`、`Te3d5`、`Cl2p`、`C1s`。
  - 各器件点数：Reference/PZN06/PZN07 为 29 点，PZN14 为 31 点；PZN14 的刻蚀时间延至 16230 s。
  - Reference 的采样时刻为 0/10/20/620/1220/1820… s，其余器件为 0/10/20/30/630/1230/1830… s（存在 10 s 偏移）；原表内的汇总行（时间为空）已剔除。
  - 无溅射速率标定、无深度换算（nm）；刻蚀时间不能直接当作物理深度。
  - 部分时刻 Zn 为 0 或数据为空（原始空白）；空单元格保持为空。
- `xrd_patterns.csv`：由原 `XRD diffraction peaks.xlsx` 4 个器件表提取，每器件 3702 点，2θ 20–40°，列 `device`、`two_theta_deg`、`intensity`。原表首行为文件头（非数值）已跳过；各曲线已归一化到 CdTe(111) 峰高约 554，因此强度只能做曲线间相对比较。
- `w_per_gte_benchmark.csv`：由原 `W per g-Te.xlsx` `Sheet1` 提取 12 行有效数据（跳过了两段表头与空行）。列：`efficiency_pct`、`cell_area_cm2`、`cdte_thickness_nm`、`W_per_gTe`、`reference`。口径：入射功率按 **1 mW/cm²**（=10 W/m²）计：Po=η·1 mW/cm²·A，Te 质量 = 0.5·ρ·t·A（ρ=5.86 g/cm³）。**注意**：原表表头写 "W/m²=1"（若理解成 100 mW/cm² 会使数值 ×100，与表内 0.601/1.509 不符）；按 1 mW/cm² 才能复现表内值。"Hypothetical" 为作者构造的假想行，非实测器件。
- 已知限制：
  - XPS 深度仅 29–31 点且 0–30 s 表面区密集、体内每 600 s 一点；无法拟合定量扩散系数。
  - XRD 只有 20–40° 窗口，无晶粒尺寸/形貌（无 SEM/TEM），单峰不能唯一指认物相。
  - W/gTe 为文献/论文基准表，含作者自己器件的换算行与假想行，不是本数据集的独立实测。
