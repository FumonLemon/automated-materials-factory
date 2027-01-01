# CuFeO2 光阴极失活：热力学表面不稳定，还是界面碳酸根累积驱动 Fe 浸出？

CuFeO2 delafossite 光阴极在 CO2 饱和碳酸盐电解液中阴极电流明显增大，但 CO2 还原产物很少，论文提出“界面碳酸根物种累积 → 局部碱化 → Fe(II) 碳酸根络合/浸出 → CO2R 活性受限”，与“热力学表面不稳定”竞争。数据分三阶段释放：

- 阶段 1：LSV（N2 vs CO2 吹扫）与退火/基底对照（FTO、N2-annealed、air-annealed CuFeO2），确定 CO2 增强电流的电位窗口，并通过对照数据反推 Fig.1 CO2 曲线的样品归属；
- 阶段 2：原位 SERS 界面 pH/体相 pH（两条件各 10 点）、碳酸根/碳酸氢根峰面积与比值（两条件各 10 点）、固定 pH 的 SERS 标定谱（6 个 pH），检验“阴极极化 → 界面碱化 + 碳酸根累积”是否成立，并处理 S11b ratio 列与面积不自洽；
- 阶段 3：XPS Fe 2p/Cu 2p 原始扫描（含重复件，需要去重）与在线 GC 的 H2 采样/电荷，检查表面 Fe/Cu 比与气态产物选择性，给出可证伪的机制判断与局限。

最终写入 `submission/report.md`，并保留 `evidence/` 下的汇总表与可复现代码（如 `analysis.py` 或 `scripts/`）。

数据来自 Zenodo 19487564（DOI 10.5281/zenodo.19487564，CC-BY-4.0）中 J. Phys. Chem. C 2026 论文（DOI 10.1021/acs.jpcc.5c08145）的原始测量数据；公开 CSV 由 `source_data/*.xlsx` 派生（仅换列名/合并/长表化，数值未改动，派生脚本 `architect_datasets.py`）。数据集没有 README/数据字典：电解液组成、光照、电极面积、采样时间等条件均未写入数据，**不得编造条件**，报告中写成“未公开”。
