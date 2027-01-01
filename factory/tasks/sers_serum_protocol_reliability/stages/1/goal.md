阶段 1：p1、p2、p5 三方案的原始强度、重复性与批内/批间误差分解。

公开数据（`stages/1/public/`，45 条谱 = 3 方案 × 3 个制备样品 × 5 次重复测量，均测于 2022-06-13）：
- `data/spectra_stage1.csv`：长表，列 `spectrum_file,sample_id,replicate,protocol,date,wavenumber_cm1,dark_subtracted_counts`；每条谱 705 个波数点（402.2–1799.2 cm⁻¹，约 2 cm⁻¹ 步长），来自原始 BWTek txt 第 4 列 Raman Shift 与第 8 列 Dark Subtracted counts，数值未改动。
- `data/metadata_stage1.csv`：每条谱的文件元数据：`spectrum_file,sample_id,replicate,protocol,date,n_pixels,raw_max_counts,raw_min_counts,negative_points,raw_max_counts_400_1800,pixels_ge_64000`。`raw_max_counts` 为全 2048 像素范围最大值，注意与 400–1800 窗口 max 的区别。
- `data/data_contract_stage1.md`：字段、命名、分组与已知数据特征。
- `docs/Instructions.docx` 与 `docs/spectra_analysis.R`：作者原始命名说明与 R 预处理脚本（crop 300–1900、减 min、ALS 基线 λ=4/p=0.005、crop 400–1800、L2 归一化）。

任务：
1. 核对数据结构与分组：确认 3 方案 × 15 谱；`sample_id` 01–15 按 01–05 / 06–10 / 11–15 分成 3 个制备样品，每块 5 条为同制备的重复测量（`replicate` 01–05 循环）；确认所有谱共享同一波数网格、无缺失，并报告负值点数占比与日期分布。
2. 量度原始强度并检查其来源：逐方案给出 `raw_max_counts` 与 `raw_max_counts_400_1800` 的中位数和范围，定位全范围最大值出现的波数区间；说明为什么两者不能混用（低波数端贡献）。
3. 归一化与重复性：采用可复现的预处理（建议按 400–1800 裁剪→逐谱减 min→端点线性基线并截负→L2 归一；如改用 R 脚本的 ALS 必须说明并保持方案间一致），计算每方案 15 条谱两两 Pearson r 的均值与最小值；按 `sample_id` 分块把 pairwise r 拆成“同制备（within-sample）”与“跨制备（between-sample）”，判断重复性损失主要来自单次测量噪声还是制备批次差异。
4. 跨方案谱形比较：计算 3 个方案的平均归一谱两两 Pearson r，并给出 `p5/p1` 匹配谱（同一 `sample_id`）的 raw max 比值分布（中位数与范围），判断 p1 与 p5 是否仅差一个恒定增益/功率因子。
5. 提出至少两个相互竞争、可证伪的机制假设，解释你在强度、重复性、跨方案谱形上看到的模式（例如：方案间只是强度缩放；p2 制备/AgNP 聚集导致批次不均；p1 与 p5 化学相同仅采集参数不同；不同制样改变蛋白冠/相对波段强度）。写出阶段 2 新方案（p3，不同测量日）能判别这些假设的预测。

写入 `submission/report.md`，并在 `evidence/` 保留逐谱/逐方案汇总表（至少含方案、强度、pairwise r 均值/最小、within/between、跨方案 r）和可复现代码。不得把全范围 raw max 直接当作 SERS 峰强；不得编造方案参数、激光功率或 AgNP 浓度。
