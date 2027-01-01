# AKI 行 CRRT 患者的血磷时点（0 h / 24 h）与 28/90 天死亡：24 h 变化是否只是“未下降”的严重度标志

- 领域：临床医学 / 肾脏病与危重症 / 预后生物标志物（观察性队列）
- 来源：Jung et al., *PLoS ONE* 2018, 13(2), e0191290；DOI 10.1371/journal.pone.0191290；数据 Dryad 10.5061/dryad.6v0j9（v1，2019-01-09）／Zenodo record 4939338（DOI 10.5281/zenodo.4939338）；许可 CC0-1.0
- 是否可上传：否（草稿；`not_for_upload: true`）

## 研究背景

单中心（韩国）队列纳入 2009-01 至 2016-09 共 1144 例接受连续性肾脏替代治疗（CRRT）的 AKI 成人。源数据含 CRRT 起始（0 h）与 24 h 血磷（mg/dL）、基线人口学/合并症/生命体征/实验室/严重度评分（SOFA、APACHE II、AKIN、CCI）、CRRT 相关参数，以及 28 天和 90 天死亡与随访时间。已发表论文把血磷描述为“疾病严重度标志”并报告其预测不良结局；本任务不重述论文结论，而是用公开个体数据依次检验：

1. 基线（0 h）血磷与严重度、28/90 天死亡的关系有多强？
2. 加入 24 h 血磷后：24 h 时点是否比基线更有判别力？“24 h 未下降”（`Delta_P ≥ 0`）是否在基线之上提供额外信息？
3. 加入随访时间与更多基线协变量后：“未下降”的信号是否只是 24 h 血磷水平本身（及其与基线的共线性）的代理？校正后结论是否仍成立？

## 三阶段

1. 阶段 1 探索与发现（基线 0 h 快照）：`cohort_baseline.csv`（row_id、Age、Sex、SOFA_CRRT_0h、P_0h、P0h_3groups、Death_28D、Death_90D）。复算血磷分布与缺失、与 SOFA 的相关、按 P0h_3groups 的死亡率与风险比、单指标 AUC、未校正与校正（SOFA+年龄+性别）logistic OR。
2. 阶段 2 假设与研究（24 h 血磷）：加入 `phosphate_24h.csv`（row_id、P_24h、P24h_3groups、Delta_P）。比较基线 vs 24 h 的判别力与分层死亡；检验 `Delta_P` 与 `P_0h` 的相关与异常记录；检验“未下降”（`Delta_P ≥ 0`）的死亡率与基线水平——并写出阶段 3 可证伪的预测（若“未下降”独立于严重度与磷水平，则加入 24 h 磷水平后仍应保留；若只是 24 h 磷水平的代理，则校正后会消失）。
3. 阶段 3 验证与决策（协变量与随访）：加入 `covariates_followup.csv`（合并症、CCI、APACHE II、AKIN、MAP、UO_2hrs、alb_0h、Cr_0h、BUN_0h、WBC_0h、Hb_0h、tCO2_0h、CRP_0h、GFR_0h、pre_Cr、BMI_ICU、SBP/DBP、MV_CRRT、CRRT_dose、CRRTcause、AKIcause、time_to_death_28D/90D）。检验校正更多混杂后 P_24h 与 `Delta_P ≥ 0` 的关联；比较“基线+变化量”与“基线+24 h 水平”与“同时纳入 P_0h 与 P_24h”的模型；对 90 天死亡做敏感性；处理异常 Delta_P 记录与时间列陷阱；给出可证伪的最终判断与局限。

## 数据释放方式

每个阶段的 `stages/<stage>/public/data/` 只含该阶段可用的派生 CSV（全部来自 `source_data/CRRTstudy_1144patients_revised.csv` 的真实数据，数值逐单元格原样复制，未改写、未插值；派生脚本见 `evidence/architect_datasets.py`），并附 `data_contract.md`。早期阶段的 CSV 在后续阶段保持可见，三表按 `row_id`（1–1144，对应源数据行序）连接。禁止编造分组切点以外的临床阈值、药物、透析剂量依从性、个体临床建议或任何未给出的字段。
