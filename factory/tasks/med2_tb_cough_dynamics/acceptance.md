# 验收条件

## 通用

- `submission/report.md` 存在，内容基于 `stages/*/public/data/` 中的真实 CSV；引用具体数值与数据来源（Dryad 10.5061/dryad.gv234 / Zenodo 4935361，CC0-1.0）。
- `evidence/` 至少包含可复现代码（如 `analysis.py`）与按分析主题汇总的 CSV/表格；代码仅读公开数据、无硬编码答案数值。
- 报告区分 `NA` 与 0，不把缺失当零；明确 `coughs`（事件）与 `epochs`（发作）两套计数、`cough_rate`（coughs/h）与 `epoch_rate` 或 `day0cough`（epochs/h）单位不同。

## 阶段 1

- 报告 809 行 / 64 例，`cough_rate` 有效 661 行、`NA` 148 行；`totalhours` 并非恒为 24（min 1、max 24、median 21，仅 175 行恰为 24 h）。
- 给出按 `target_day` 的 `cough_rate` 均值/中位表（至少 0/3/7/14/21/30/45/60 天），day 0 均值约 7.65 → day 14 约 1.92；指出 day 45/60 样本量骤降（n=9/23）及记录时长变化。
- `target_day` 与 `cough_rate` Spearman ≈ −0.37（接受 ±0.02）。
- 核对 `low_cough == 1` 与 `cough_rate <= 0.7` 一致性为 661/661。
- 比较 `coughconversion` 标志口径与逐行 `low_cough` 口径：标志 n=27 中位 30 天 vs first-low n=50 中位 4 天，42 例不一致（允许±2 的复算差异），并说明原因/影响。

## 阶段 2

- 按 `mods2` 分层给出咳嗽率：POSITIVO n=173 均值 ≈3.71 中位 ≈1.71；NEGATIVO n=77 均值 ≈1.52 中位 ≈0.125；无痰检 383 行；`Indeterminado` 也需列出。
- 早期 `target_day <= 7`：POSITIVO n=117 均值 ≈4.49；NEGATIVO n=7 均值 ≈4.13（中位 ≈2.25）；明确指出早期转阴者咳嗽不低且 n 极小。
- `dias_mods` vs `cough_rate` Spearman：全阳性 ≈ −0.18（n=173），≤7 天 ≈ −0.06（n=117）；结论为无实质单调关联（接受 ±0.03）。
- 给出三种转阴天的例数与中位：培养 n=53 中位 30 天、涂片 n=51 中位 21 天、咳嗽（`coughconversion`）n=27 中位 30 天；指出 >60 天匹配窗右删失/77 天行。
- 同时有两种转阴 n=20：咳嗽更早 5、同日 6、更晚 9，中位差 0，Spearman ≈0.125（接受 ±0.02）；结论为不同步/脱耦。
- 说明阶段 2 统一用 `*conversion` 标志并保留阶段 1 口径差异的敏感性说明。

## 阶段 3

- 正确按 `hour_of_day_num % 24` 映射钟点，报告峰值 14 点均值 ≈2.30 epochs/h、低谷 22 点 ≈0.55 epochs/h、峰谷差 ≈1.74；1–2 AM 约 1.06/0.91；指出所有小时中位数均为 0（统计量选择影响结论）。
- 发现并指出 `hour_of_day_num` = 32 的文字标签误写为 7-8 AM（应为 8-9 AM）。
- 治疗期分层给出 0–3 / 4–14 / 15+ 的均值（≈2.61 / 1.30 / 0.19）与记录数（64/171/29）。
- 完整 24 h 限制：175 行；POSITIVO n=44 `cough_rate` 均值 ≈3.82 vs NEGATIVO n=8 ≈1.28，方向不变；报告 day21/30/45/60 的完整 24 h 比例（0.06/0.03/0.00/0.09）与平均记录时长。
- 24 小时数据核对：267 次记录全部可匹配，日均值与 `epoch_rate` 平均绝对差 ≈0.0225；同日痰检分层 POSITIVO n=69 均值 ≈1.75 epochs/h vs NEGATIVO n=11 ≈0.60，阳性仍更高。
- 基线：age 中位 32；男 44/女 20；prior_TB 19 yes/44 no/1 NA；`day0cough` 仅 26/64，中位 ≈2.36；与 age Spearman ≈ −0.22（或明确报告样本量不足）；指出 `day0cough` 单位是 epochs/h。

## 结论与局限

- 明确回答研究问题：咳嗽率随治疗下降且与培养阳性相关，但咳嗽转阴与培养转阴不同步、早期转阴者咳嗽仍高、菌量与咳嗽无单调关联 → 部分脱耦，咳嗽不能作为个体痰菌转阴替代指标。
- 局限至少覆盖：n=64 单队列/两家医院、晚期小样本与短记录、`coughconversion` 口径差异、右删失、无传播者数据不能估计传播率、无因果推断、`day0cough` 缺失。
- 未把 `private/reference.md` 标记或私有文件内容写进公开提交。
