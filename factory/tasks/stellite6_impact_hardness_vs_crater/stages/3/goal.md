# 阶段 3 目标：坑形状、熔覆层厚度与坑体积指数的来源

新增数据（`data/`）：
- `crater_geometry_600N.csv`：Fig.10，600 N 下 overlap/bead/steel 的坑深 depth_um（含 depth_dev_um）与坑半径 radius_um，10 个次数（1–250000）。
- `eds_profile.csv`：Fig.3(b)，overlap（n=50）与 bead（n=138）沿熔覆层的 EDS 成分（Si/Mo/Cr/Mn/Fe/Co/Ni/W，wt%），含 distance_um 与 depth_from_surface_mm。
- `steel_shape_ivr.csv`：Fig.12 steel 块的 h_over_R 与 IVR（含 IVR_err），三载荷 × 10 次。

请完成：

1. 几何自检：用 600 N 的 depth 与 radius 计算 V_geom=(π/2)·R²·h，报告 V_table/V_geom 的比值（与阶段 2 同次数同材料），给出各材料均值与范围。坑形是否符合旋转抛物面？
2. 指数分解：对 600 N 各材料的 depth(N) 与 radius(N) 分别拟合幂律，得 b_h 与 b_R；计算 2·b_R + b_h，与阶段 2 拟合的坑体积指数 b_V 比较（差多少）。分别对 “bead vs overlap” 与 “硬面层 vs steel” 两组差异，算深度项与半径项各占 Δb_V 的百分比。
3. 形状演化：计算 h/R 随冲击次数的变化（首末值与单调性），比较 overlap/bead/steel。在 250000 次给出 overlap/bead 的深度比、半径比与 R²·h 比，说明 overlap 在 250000 次体积反超（阶段 2 的 ratio > 1）是来自深度还是半径。
4. 熔覆层厚度：从 EDS 的 Co 与 Fe 剖面以固定口径“首个 Co<10 wt%”定义“熔覆层→基体”过渡位置（写出所用阈值；distance 用 µm 引用，不用行号），给出 overlap 与 bead 的过渡深度、比值，以及 250000 次最深坑（28.35 µm）占 overlap 熔覆层厚度的百分比。坑是否只停留在熔覆层内？
5. 钢的 IVR：对 steel 的 IVR 与 V 及 h/R 做 log-log 关系，报告斜率与 R²（三载荷分别），说明 200 N 是否可靠。IVR、V、h/R 都随 N 变，只能作随 N 的描述性共变，不称为材料本构幂律；并指出 IVR 定义未在数据中给出。
6. 综合结论：评估 3% 硬度差能否在当前重复性/批间精度下被分辨（报告实测比值 mean/CI 与 CV 对比），结论必须为“可分辨 / 不可分辨 / 被否证”之一，不得把低于噪声的差异当作否证；并指出阶段 3 新增证据（形状指数分解、h/R 演化、层厚）如何改变对阶段 2 中 600 N / 250000 次 overlap 反超的解释。

交付：以上数值与机制判断，全部可由公开 CSV 复算。
