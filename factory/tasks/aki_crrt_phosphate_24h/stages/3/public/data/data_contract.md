# 阶段 3 数据说明

`covariates_followup.csv` 由同一源文件 `source_data/CRRTstudy_1144patients_revised.csv` 派生，取其余 32 列（合并症、实验室、生命体征、严重度与 CRRT 参数、随访时间）并保留 `row_id`。数值原样复制，未改写、未插值、未推导。派生脚本见 `evidence/architect_datasets.py`。

规模：1144 行 × 33 列；`row_id` 与阶段 1、2 一一对应。

## 列

| 分组 | 列 |
| --- | --- |
| 合并症（0/1） | `MI`, `CHF`, `Cerevascular_dis`, `PVD`, `dementia`, `DM`, `HTN`, `COPD`；`CCI`（Charlson 合并症指数，0–12） |
| 0 h 实验室 | `K_0h`（钾）、`tCO2_0h`（总 CO2）、`pre_Cr`（既往肌酐）、`WBC_0h`、`Hb_0h`、`BUN_0h`、`Cr_0h`、`alb_0h`（白蛋白）、`CRP_0h`、`GFR_0h` |
| 生命体征/人体测量 | `BMI_ICU`、`SBP_0h`、`DBP_0h`、`MAP_0h`、`UO_2hrs`（前 2 h 尿量） |
| 严重度/CRRT | `MV_CRRT`（机械通气 0/1）、`APA_II_CRRT_0h`（APACHE II）、`AKIN`（2 或 3 期）、`CRRTcause`（1–6 编码）、`CRRT_dose`、`AKIcause`（1–5 编码） |
| 随访时间 | `time_to_death_28D`、`time_to_death_90D`（天） |

## 使用注意

- 空白单元格表示缺失，不是 0；`pre_Cr`、`CRP_0h`、`tCO2_0h` 等缺失较多，`APA_II_CRRT_0h`、`SOFA_CRRT_0h` 有少量缺失，`CCI`、`AKIN`、`CRRTcause`、`CRRT_dose`、`AKIcause` 无缺失。
- `time_to_death_28D/90D` 对所有行都有值，并非只对死亡者有值：`Death_28D=0` 或 `Death_90D=0` 的行也有时间；分析时须把 `Death_28D/90D` 当结局（或删失指示），并自行检查时间与 28/90 天窗口的一致性（含是否存在 >28 的 `time_to_death_28D`）。不得直接把该时间列当作“死亡时间”跑 Cox 而不做核查。
- `AKIN` 只有 2/3 期；`CRRTcause`、`AKIcause` 只有数字编码，源数据未提供标签表，不得编造标签含义。
- `CRRT_dose` 无单位说明字段（源表原值），不得自造单位或治疗阈值。
- 阶段 1、2 的 `P_0h`、`P_24h`、`Delta_P`、`P0h_3groups`、`P24h_3groups`、`SOFA_CRRT_0h`、`Death_28D/90D` 仍可见，按 `row_id` 连接后可用于校正模型。
- 队列为单中心回顾性观察数据；无药物、尿量趋势、透析剂量依从性、机械通气时长等字段，不能做因果推断。
