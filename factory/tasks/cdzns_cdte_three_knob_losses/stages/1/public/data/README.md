# 阶段 1 数据说明

- `table1_process.csv`：由原 `Table 1.xlsx` 逐行提取。列：`device`、`cdte_um`、`PZn_atm`（数值化）、`PZn_reported`（原表文本，如 "6.0 × 10-5"）、`cdcl2_s`、`cdcl2_um`（原表列名 CdCl2 (~µm)，但数值 214.8/430.8 与 179 s/359 s 成比例，按浸涂厚度常识应是 **nm**，列名沿用原表、单位按 nm 理解）、`anneal_s`（600 s）、`air_anneal_s`（0 或 30）。
- `table3_device_metrics.csv`：由原 `Table 3_J-V table.xlsx` 提取，保留原表的 "均值 ± SD" 字符串。注意原表表头把 Rs/Rsh 单位写作 "W cm2"，应为 Ω·cm²（数据说明按 Ω·cm² 理解）。Treatment 列：Reference=as-grown，PZN06=CdCl2 anneal only，PZN07/PZN14=CdCl2 + air anneal。
- `jv_curves.csv`：由原 `J-V curves.xlsx` 4 个器件 sheet 逐列提取。列：
  - `device`：Reference / PZN06 / PZN07 / PZN14（按 sheet 名映射：209 b3_a4→Reference，201 b4_a3_d4→PZN06，370 c4_d4→PZN07，343 b4_a4→PZN14）。
  - `cell_id`：原表电池标签（如 209 b3、201 a3）；暗态块标记为 `<标签>-dark`（原表暗态块无独立标签）。
  - `illumination`：light 或 dark。
  - `voltage_V`、`current_density_mA_cm2`：原值。光照曲线 J 为负值。
  - 每块光照曲线 100 个点（-1.0 V 至 +1.0 V；正偏压端电流会反号，算 PCE 时必须在 V≥0 且 J≤0 的功率象限内取最大，否则 |V·J| 会被抬到 6–18%）。
- 已知异常/限制：
  - 原始 J-V 每器件仅 2–3 个电池，而 Table 3 的 mean±SD 显然基于更多电池；无样本数与选片规则说明。
  - 无电池面积、掩膜、光源强度/光谱校准记录；按 100 mW/cm² 复算时 PCE 只能与 Table 3 做相对比较。
  - PZN06 与 PZN14 的原始最佳 PCE（按 100 mW/cm²）高于 Table 3 best（分别 +4.1%、+10.5%），Reference 与 PZN07 精确一致；四器件排序稳健。
  - PZN07 与 PZN14 的 PZn 不同（6.9e-5 vs 1.4e-4 atm），PZN06 与 PZN07 的 PZn 也不同（6.0e-5 vs 6.9e-5）：工艺变量在器件间并非完全单因子。
