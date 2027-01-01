# 阶段 1：探索与发现（intact 基线）

公开数据：`data/intact_5.xlsx` 与派生的 `data/intact_s1.csv` … `intact_s5.csv`（未处理 AM CFRP，5 个试样单轴拉伸曲线）；列说明见 `data/README.md`。

任务需求：

1. 逐试样计算拉伸性能基线：
   - 极限拉伸强度 UTS [MPa]（曲线上的最大应力）；
   - 初始模量 E [MPa]（`strain1_pct` 在 0.05%–0.40% 区间对应力做最小二乘线性回归，应变用小数形式）；
   - 峰值应力对应的 `strain1_pct`（记为 strain@UTS）。
   报告每个试样的值、组均值与样本标准差（n−1），并给出试样下限/上限。
   行处理约定：每张表均含 1000 个数据行，最后一行为单点骤降（`force_N` 多为负值或近零，属卸载/记录异常）——**保留全部行**，但不得把末行当作峰后/断裂段；写明你的行处理约定。
2. 核对工作簿内部一致性：比较每张表的最大 `force_N` 与最大 `stress_MPa` 之比，判断两列是否满足同一换算关系（等价截面面积，单位 mm²）。把得到的换算系数记录下来——后续阶段会用它修复量纲异常的表。若该系数与 `data/README.md` 中给出的名义尺寸 13 mm × 2 mm = 26 mm² 不一致，明确指出这一差异，不要用名义面积直接替换原始 `stress_MPa` 列。
3. 记录曲线终止形态：峰值出现在第几行（占全表百分比）、峰后（末行之前）载荷下降幅度，以及末行的异常；据此说明能否定义断裂应变。

预期产物（写入工作区）：

- `submission/stage1_report.md`：基线数值表、换算关系及与名义面积的差异、曲线终止观察。
- `evidence/stage1_metrics.csv`：列至少含 `specimen, n_rows, UTS_MPa, E_MPa, strain_at_UTS_pct, max_force_N, max_stress_MPa, force_stress_ratio`。
- `evidence/stage1_analysis.py`（或等价可运行脚本）：只读 `data/` 下公开数据即可重生成上述 CSV。

限制：n = 5，无重复批次；只有 above-zero 条件数据。
