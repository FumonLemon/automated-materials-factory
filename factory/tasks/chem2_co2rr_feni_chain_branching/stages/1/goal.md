# 阶段 1：探索与发现——F 掺杂是否提高链增长

公开数据（`stages/1/public/data/`）：

- `fe_summary.csv`：Fig. 2d/2e，F-Ni-1/2/3 与 Ni(OH)2 在 −0.75 V 与 −1.0 V 的 H2、CO、含氧化合物、烃的 FE（%，±s.d.）
- `hc_chain_fe.csv`：Fig. 2f，−1.0 V 下 C1–C6 烃的 FE（%，±s.d.）
- `chain_growth_alpha.csv`：Fig. 2g，−0.85/−1.0/−1.15 V 下链增长概率 α（±s.d.）

任务：

1. 计算 −1.0 V 下各样品的 C2+/C1 比值，并给出 F-Ni 相对 Ni(OH)2 的烃 FE、CO FE 倍数。
2. 比较 α 在三个电位下 F-Ni 与 Ni(OH)2 的差。
3. 回答：F 掺杂是仅仅提高总电流/烃总量，还是也提高了链增长程度？给出定量证据。
4. 写出 `submission/report.md` 与 `evidence/` 下的汇总 CSV（含 C2+/C1、α 差值），保留可复现代码。

注意：产率单位为 %FE；FE 求和个别样品约 94.8–98.4%，允许该误差。读数请注明数据来源文件与字段。
