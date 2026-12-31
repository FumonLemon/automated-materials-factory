# RDE 析氧稳定性测试中的电位飙升：气泡堵塞还是 Ti 基底钝化？

RDE 基 OER 稳定性测试里，Ti 基底上的计时电位会从 ~2 V 升到 8–11 V，而 Au/GC 基底停在 2.1–2.4 V。数据分三阶段释放：阶段 1 给出四组计时电位（Fig.2A/D/G/J）的全分辨率统计与 1 s 包络；阶段 2 加入 4 个条件块 × 3 基底的溶解 Ir % 与 SICPMS/Sgal 汇总；阶段 3 加入 RDE vs iRDE 的循环初始电位、EDS 氧含量与 Raman G/D 时间序列、ECDIrOx 与 IrOxNP 在 Ti-iRDE 上的长时 E(t) 包络及 SICPMS/寿命对比。目标是把“气泡滞留屏蔽”与“Ti 基底氧化/钝化”两种解释用数据分开，给出可证伪判断、列出未决点与局限，并指出 `Fig.2D` Au 尖峰/负读数与 `Fig.7F` vs `Fig.7H` 等数据质量问题的处理方式。最终写入 `submission/report.md`，并保留 `evidence/` 汇总表与可复现代码。

数据来自 Zenodo 16792846（CC-BY-4.0，ACS Catalysis 2024 论文配套原始测量数据），公开 CSV 由 `source_data/` 派生（仅去空白、合并、1 s / 60 s 分箱、单位换算，未改数值），派生脚本见 `evidence/architect_datasets.py`。每个条件下的重复数、实验条件、`SICPMS/Sgal` 与寿命定义均未公开；禁止编造条件或宣称统计显著、因果。
