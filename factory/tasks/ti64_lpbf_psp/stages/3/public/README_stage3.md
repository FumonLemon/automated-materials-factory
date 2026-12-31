# 阶段 3 新增数据说明

新增三份文件，均来自 Zenodo 6587905 原始数据表的拆分：

- `grain_morphology.csv`：`grain_equiv_diam_um_mean/sd`（prior-beta 晶粒等效直径，µm）、`grain_aspect_ratio_mean/sd`（长宽比），来自 PSP 表的 Grain morphology 列。
- `tensile_replicates.csv`：来自 `mechanical property table.xlsx` 的 4 张子表（Round specimen - set 1/2、Flat specimen - set 1/2），每 set 一行，含 `uts_mpa`、`yield_strength_mpa`、`elongation_to_necking_pct`、`elongation_to_fracture_pct`、`elastic_modulus_gpa`。
- `vickers_replicates.csv`：来自 `vickers microhardness table.xlsx` Sheet1，每 set 7–10 个压痕（多数 8–10，set 11、21、33 为 7 个；`indentation` 1–10，缺失压痕不写行；总计 390 个）。

用法：`tensile_replicates.csv` 的 4 张子表（Round/Flat × set 1/2）看起来是同一 set 的 4 个重复试样，每 set 4 行；既不要把 4 张子表不加说明地当成 4 个独立条件，也不要当作 4 种不同试样。请先用这 4 行核对 PSP 摘要表的均值/标准差，说明你的合并逻辑，并自行列出摘要表与 4 行汇总不一致的 set 与数值（两者并不完全相等），再讨论可能的口径/汇总/舍入来源；同时核对摘要表 sd 与 4 个重复值离散度的对应关系。
