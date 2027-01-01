阶段 1：探索与发现（仅工艺表、Table 3 器件指标与原始 J-V 曲线）。

公开数据（`data/`）：
- `table1_process.csv`：5 个器件的工艺参数（CdTe 厚度 µm、PZn atm、CdCl2 时间 s 与对应厚度 µm、600 s 基底退火、空气退火 s）。Reference 无 CdCl2、无退火；PZN06 仅 CdCl2；PZN07 与 PZN14 为 CdCl2 + 30 s 空气退火，PZn 分别为 6.9e-5 与 1.4e-4 atm；Baseline 为 2.25 µm 对照。
- `table3_device_metrics.csv`：论文 Table 3 汇总（best/mean η、Jsc、Voc、FF、Rs、Rsh 及 ± 误差，单位见列名）。
- `jv_curves.csv`：4 个器件（Reference/PZN06/PZN07/PZN14）的原始 J-V 曲线，每器件 2–3 个电池（含部分暗态曲线），列：device, sheet, cell_id, illumination, voltage_V, current_density_mA_cm2。光照 J 为负值；PCE 请按 100 mW/cm² 入射功率计算。
- `data/README.md`：字段、单位与已知异常（含 PZN06 原始曲线与 Table 3 的差异、无掩膜面积元数据等）。

任务：
1. 用原始 J-V 曲线复算每个光照电池的 Jsc、Voc、PCE、FF（给出所用公式与插值规则），与 Table 3 的 best/mean 对照；指出哪些器件的 raw best 高于 Table 3 best（PZN06、PZN14）及排序是否稳健。
2. 分解三段处理（Reference→PZN06：CdCl2；PZN06→PZN07：30 s 空气退火；PZN07→PZN14：PZn 加倍）各自的指标变化：Jsc、Voc、FF、Rs、Rsh 各变化多少，分别对应哪类损失项（光生载流子收集/欧姆损失、结质量/复合、输运损失）。
3. 明确写出你的可证伪假设与现有数据不能回答的问题（例如 PZN06 与 PZN07 的 PZn 也不同，退火与 Zn 含量混杂；PZN14 无 Table 2/EQE 映射；原始曲线样本数少于 Table 3 均值样本数）。

提交 `submission/report.md`、`evidence/` 汇总表与可复现代码（`analysis.py` 或 `scripts/`），代码须能仅从 `data/` 复算报告中数值。
