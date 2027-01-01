# 阶段 1：探索与发现

公开 `lsv_metrics.csv`（26 行：3 个 pH × 7 个材料样品 + 必要对照，见下）与 `data_contract.md`。数据来自 Zenodo 14439034 的 `Elektrochemie/{Kyselé,Neutrální,Zásadité}/` 下的 LSV 汇总文件：酸 `Přehled_LSV_Bulk+A_acid.csv` / `Přehled_LSV_Bulk+B_acid.csv`，中性 `SérieA+bulk_přehled_LSV_neutral.csv` / `SérieB+bulk_přehled_LSV_neutral.csv`，碱 `SérieA+bulk_přehled_LSV_zásada.csv` / `SérieB+bulk_přehled_LSV_zásada.csv`。扫描速率、电极面积、催化剂负载量、电解液浓度、参比电极类型均不在数据集中；电位为仪器原始参比，未换算 RHE。

任务：

1. 逐个 (ph, sample) 复述并核对：有效点数 `n_points`、电位窗 `[E_min_V, E_max_V]`、参考电位处的电流 `i_at_ref_uA`（酸 −0.50 V、中性 −1.00 V、碱 −1.20 V，线性插值）、`i_max_uA` 及其电位、`E_at_i_le_-100uA_V` 与 `E_at_i_le_-500uA_V`（|i| 首次达到 100 / 500 µA 时最高的电位；未达到则为空）。指出哪些样品从未达到 −500 µA，哪些对照（Pt、GC）扫描窗被截短。
2. 检查 `i_max_uA` 的取值是否被扫描窗截断：报告每个 pH 中 `E_at_i_max_V` 落在窗口负端的样品数，并解释为什么这会让“最大电流”成为受窗口限制的指标（哪一个样品在窗口内部出现真正的电流峰？它的量级与 Pt 的平顶相比如何，能否排除仪器电流上限？）。
3. 在同一 pH 内分别按 `i_at_ref_uA`、`|i_max_uA|`、`E_at_i_le_-100uA_V` 排序，在三个 pH 之间检查排序是否稳定，并明确报告排序冲突出现在哪里（例如酸中在 −0.50 V 谁更强、而按 |i_max| 或 E@−100 µA 谁更强；中性和碱性中低过电位领先者与 |i_max| 领先者是否一致）。不要给出“单一最优样品”的结论而不标出判据。
4. 计算每个 pH 中每个剥离样品相对 Bulk 的 |i_max| 比值（范围；不把 Pt/GC 当作样品），并检查是否有剥离样品在任何 pH 下低于 Bulk。同时报告 Pt 与 GC 对照在 `i_at_ref_uA`、`E@−100 µA` 上的位置，并说明 Pt 的电流在 ~3.1 mA 量级平顶（可能是仪器限流）会怎样限制“Pt 达到最高电流”的解读。
5. 说明这三套 LSV 不能支持哪些结论：为什么不能跨 pH 比较绝对过电位、不能给 mA/cm² 或 TOF、不能声称“本征活性提高”。所有电位保留 3 位小数、电流保留到源数据精度即可；缺失条件写“未公开”，不得编造。
6. 提出至少两个相互竞争、可证伪的机制解释（例如：剥离减小粒径/增大比表面积与边缘位密度；本征活性/电子结构或电荷转移电阻改变；电极制备差异如膜厚/接触）。为每个假设写出“下一批数据（粒径分布、XRD 结晶度、Raman、EIS 阻抗）出现什么就支持/证伪它”的具体预测。阶段 1 不得声称已证实机制。

写出 `submission/report.md` 与 `evidence/` 下的汇总表和可复现代码（脚本必须只读公开 CSV 就能复算报告中每个数字）。
