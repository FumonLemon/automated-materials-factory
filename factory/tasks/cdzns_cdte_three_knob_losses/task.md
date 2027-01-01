# 三个旋钮与三个损失项：MOCVD 超薄 CdTe / Cd1-xZnxS 电池的效率瓶颈三阶段研判

数据来自 Zenodo 265506（数据集 DOI 10.5281/zenodo.265506，CC-BY-4.0），对应论文 *Effects of Cd1-xZnxS alloy composition and post-deposition air anneal on ultra-thin CdTe solar cells produced by MOCVD*，Materials Chemistry and Physics (2017)，DOI 10.1016/j.matchemphys.2017.01.067。

研究对象：0.5 µm 超薄 CdTe 器件，三个工艺旋钮分别为 CdCl2 活化、30 s 空气退火、Zn 前驱体分压 PZn；对照为未处理 Reference 与 2.25 µm Baseline（Baseline 只出现在部分表中）。数据集含 Table 1（工艺）、Table 2（Zn 浸出）、Table 3（性能汇总）、原始 J-V 曲线、EQE 光谱、XPS 窗口成分与深度剖面、XRD 20–40° 衍射、Eg(x) 带隙模型和 Te 归一化功率基准。

任务目标：基于三阶段逐步释放的真实数据，检验“三段工艺分别作用于不同损失项（Jsc/Rs、Voc/FF、输运）”这一分项损失假设，量化每一步改善与最后过量 Zn 回落的机制，评估数据能与不能支持的结论，并给出超薄 CdTe 的受限工艺/表征判断。

阶段 1：仅工艺表、Table 3 汇总指标与原始 J-V 曲线。
阶段 2：新增 Zn 浸出（Table 2 与 Eg 工作簿）、Eg(x) 模型、EQE 光谱与 XPS 窗口成分。
阶段 3：新增 XPS 深度剖面、XRD 图谱与 W per g-Te 基准表。

交付：`submission/report.md`、`evidence/`（可复算汇总表与代码）、`analysis.py`（或 `scripts/`）。
