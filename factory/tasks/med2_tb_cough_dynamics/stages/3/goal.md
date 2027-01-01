阶段 3：加入受试者基线与 24 小时逐小时记录，检验阶段 2 的“脱耦”结论是否稳健。

新增公开数据：`data/participants.csv`（64 行 × 10 列）与 `data/24hour.csv`（6,408 行 × 10 列，55 例、267 次完整 24 h 记录）。阶段 1/2 文件仍可使用。

要求：
1. 昼夜节律：把 `hour_of_day_num` 正确映射到钟点（9–32 跨午夜，用 `% 24`），按钟点汇总 `epochs_per_hour` 与 `coughs_per_hour` 的均值/中位；报告均值峰值与低谷的钟点、数值与峰谷差，并检查 1–2 AM 与 1–2 PM 的值。注意核对 `hour_of_day` 文字标签是否存在编码错误（至少检查 `hour_of_day_num` = 31/32）。
2. 治疗期分层：按 `treatment_day` 分箱（0–3、4–14、15+）比较 `epochs_per_hour` 均值与记录数，判断咳嗽强度随治疗的变化是否在小时级数据中重现。
3. 稳健性 A（记录时长）：把阶段 2 的培养阳性 vs 阴性比较限制在 `totalhours == 24` 的完整记录，同时报告 `cough_rate` 与 `epoch_rate` 的差异是否保持；报告 `target_day` 21/30/45/60 的样本量与完整记录比例。
4. 稳健性 B（24 小时独立样本）：按 `(cod_pac_st, target_day)` 计算 `24hour.csv` 每次记录的 `epochs_per_hour` 日均值，与阶段 2 同日 `epoch_rate` 核对（平均绝对差）；按同日 `mods2` 分层比较培养阳性与阴性记录的日均值及 >0.7 比例。
5. 基线描述：报告 `participants.csv` 的年龄中位、性别、既往结核、首次涂片分布、`day0cough` 非缺失例数与中位，以及 `day0cough`（单位 epochs/h）与 `age` 的 Spearman；明确 `day0cough` 与 `coughsperday.cough_rate` 单位不同。

产物：`submission/report.md` 完整报告（三阶段整合，含数据来源、口径、关键数值、稳健性、局限与年份/样本量说明）与 `evidence/` 汇总表和可复现代码。
