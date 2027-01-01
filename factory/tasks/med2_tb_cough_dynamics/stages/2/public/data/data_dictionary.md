# 数据说明（阶段 2）

## 文件
- `coughsperday_stage2.csv`：809 行 × 18 列 —— 原始 `coughsperday.csv` 的完整拷贝（逐格未改动）。
  在阶段 1 的 12 列（`cod_pac_st, cough_day, target_day, target_day2, target_day2_squared,
  coughs_per_day, epochs_per_day, totalhours, cough_rate, epoch_rate, low_cough, coughconversion`）
  之外，新增 6 列（按原始文件列序，含 `sputum_day`）：

## 新增列
- `sputum_day`：该日痰标本相对治疗开始的天数（`NA` = 当日无痰检）。
- `mods2`：该 `target_day` 的 MODS 培养结果，取值 `POSITIVO` / `NEGATIVO` / `Indeterminado`，
  空字符串 = 当日无痰检（383 行为空）。
- `aur2`：该日涂片结果，取值 `Neg` / `Pauc.` / `+` / `++` / `+++`，空字符串 = 无痰检。
- `dias_mods`：培养报阳天数（仅阳性标本有取值；越大 = 标本菌量越低）。
- `modsconversion`：培养转阴指示，单调 0/1；每例的培养转阴天 = 第一个 `modsconversion == 1` 的 `target_day`。
- `aurconversion`：涂片转阴指示，单调 0/1；同上取第一个 `== 1` 的 `target_day`。
- `coughconversion`：咳嗽转阴指示（阶段 1 已见），同样取第一个 `== 1` 的 `target_day`。

## 匹配规则（务必注意，不要按「精确同一天」重算）
`target_day` 是作者构造的匹配窗（见阶段 1 词典）：0 对应 −3～0 天，3/7 对应 ±2 天，
4/21/30/45/60 对应 ±5 天，其余为精确日。同一行内咳嗽与痰检只在 `target_day` 层面匹配，
`cough_day` 与 `sputum_day` 常常不相等（可达 5 天之差）。所有跨表比较一律按 `target_day` 匹配。

## 已知数据特性
- 三列 `*conversion` 在每例内单调（0 → 1，不回头）；数据中没有「转阴天」的数值列，只能按
  「第一个 flag == 1 的 `target_day`」导出。
- `coughconversion` 与 `low_cough` 逐行复算不一致（阶段 1 已要求量化）；本阶段如需比较转阴天，
  统一使用 `*conversion` 标志列（与论文口径一致），并在报告中保留该不一致的说明。
- 转阴天可能落在 `target_day == 60`（随访窗上限），属于右删失（真实转阴可能更晚）。
