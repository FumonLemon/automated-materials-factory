# 来源与派生说明（provenance.md）

## 数据与论文

- source_id：`med2_aki_crrt_phosphate`
- 论文：Jung, S.-Y., Kwon, J., Park, S., Jhee, J. H., Yun, H.-R., Kim, H., Kee, Y. K., Yoon, C.-Y., Chang, T. I., Kang, E. W., Park, J. T., Yoo, T.-H., Kang, S.-W., & Han, S. H. (2018). *Phosphate is a potential biomarker of disease severity and predicts adverse outcomes in acute kidney injury patients undergoing continuous renal replacement therapy*. PLoS ONE, 13(2), e0191290. DOI https://doi.org/10.1371/journal.pone.0191290。
- 数据：Dryad DOI https://doi.org/10.5061/dryad.6v0j9（v1，2019-01-09）；Zenodo 镜像 record 4939338，DOI https://doi.org/10.5281/zenodo.4939338。
- 许可：CC0-1.0（Dryad API `license` = CC0-1.0；Zenodo `metadata.license.id` = `cc-zero`）。
- 绑定：Zenodo `related_identifiers` 含 `isCitedBy` → 论文 DOI；Dryad `relatedWorks` 的 `primary_article` 为同一 DOI；文件 `CRRTstudy_1144patients` 与论文 1144 例接受 CRRT 的 AKI 患者一致；14 位创建者与论文作者一致；变量（`P_0h`、`P_24h`、`Delta_P`、`SOFA_CRRT_0h`、`APA_II_CRRT_0h`、`Death_28D/90D`）与论文 Methods 一致。
- 源文件校验（`source_data/SHA256SUMS`）：
  - `CRRTstudy_1144patients_revised.xls` = `d56e6f862eed88ede3a177e5314552fe460bd0d0616ba0d93c3d36c746c54f8b`
  - `CRRTstudy_1144patients_revised.csv` = `634bcbab813464902d61449c007b752bcdad8a376f4a61a63a3c52fab161f46c`
  - `README_for_CRRTstudy_1144patients_revised.xlsx` = `ddd7166c1d28f093dc371589e73dc8674f0e6cdbca6df7056124caeaf3da507d`
  - `zenodo_record.json` = `7d248dec536fc201f14d4d65968263066acc667edc149323c3afac14438cf29e`
- 派生说明：`CRRTstudy_1144patients_revised.csv` 是原始 `.xls`（Sheet `SPSS_CRRTstudy_1144`，1179 行 × 42 列）用 xlrd 2.0.2 逐单元格导出的 UTF-8 CSV（前 34 行为原文件脚注/说明，第 35 行为列名，其后 1144 行数据）。本任务包只读该 CSV，保留 `.xls` 不动。

## 公开文件如何进入三阶段

所有 `stages/*/public/data/*.csv` 均由 `source_data/CRRTstudy_1144patients_revised.csv` 逐单元格复制（字符串原样保留，空白保持空白），加 `row_id`（源数据行序 1–1144）用于连接；`source_data/` 未修改。派生脚本：`evidence/architect_datasets.py`。

| 阶段 | 文件 | 行 × 列 | 来源列 |
| --- | --- | --- | --- |
| 1 | `cohort_baseline.csv` | 1144 × 8 | `row_id` + Age、Sex、SOFA_CRRT_0h、P_0h、P0h_3groups、Death_28D、Death_90D |
| 2 | `phosphate_24h.csv` | 1144 × 4 | `row_id` + P_24h、P24h_3groups、Delta_P |
| 3 | `covariates_followup.csv` | 1144 × 33 | `row_id` + 32 列：MI、CHF、Cerevascular_dis、PVD、dementia、DM、HTN、COPD、CCI、K_0h、tCO2_0h、pre_Cr、BMI_ICU、SBP_0h、DBP_0h、MAP_0h、MV_CRRT、WBC_0h、Hb_0h、BUN_0h、Cr_0h、alb_0h、CRP_0h、GFR_0h、UO_2hrs、APA_II_CRRT_0h、AKIN、CRRTcause、CRRT_dose、AKIcause、time_to_death_28D、time_to_death_90D |

- 三阶段源表列合计 7+3+32=42 列 = 源表 42 列全部覆盖（另各附一份 `row_id`），无遗漏、无改写。
- 各阶段 `data_contract.md` 为依据字段审计新写的说明（不含源表未提供的信息）。
- `private/reference.md` 数值由公开 CSV 复算（`evidence/architect_datasets.py` → `evidence/derived_stats.json`）；不含未公开数据。
- 三阶段递进释放：0 h 基线快照 → 24 h 血磷与变化量 → 协变量与随访时间；早期阶段文件在后续阶段保持可见。

## 原数据已知问题（题面与验收中显式保留）

- 缺失以空白表示：`P_0h` 76、`P_24h` 161、`Delta_P` 180、`pre_Cr` 488、`CRP_0h` 275、`tCO2_0h` 128 等；缺失机制未知（未测 vs 漏记）。
- `row_id=955`：`P_0h=2.6`、`P_24h=20.5`、`Delta_P=11.5`，与 `P_24h − P_0h = 17.9` 不一致（疑为录入/派生错误）；符号仍为正。
- `Delta_P=0` 17 例；`Delta_P ≥ 0` 共 239 例。
- `time_to_death_28D/90D` 对非死亡者也有值（末次随访/出院时间），且 1 例 `Death_28D=0` 的 `time_to_death_28D=47>28`（该例 `Death_90D=1`，90D 时间 47）→ 不可直接当死亡时间做 Cox。
- `P0h_3groups`/`P24h_3groups` 观测切点同为 ≤2.4 / 2.5–4.4 / ≥4.5 mg/dL，`P0h_3groups` 低组仅 35 例、极不均衡；切点来源未在数据中声明。
- `AKIN` 仅 2/3 期（298/846）；`CRRTcause`（1–6）与 `AKIcause`（1–5）的标签只在源 CSV 脚注块（第 31–33 行）出现，阶段公开 CSV 不含脚注；`CRRT_dose` 的单位说明（total effluent volume/kg）同样只在源脚注中，公开 CSV 不含。
- 单中心（韩国）回顾性队列 2009-01 至 2016-09；无外部验证；不能做因果推断。
