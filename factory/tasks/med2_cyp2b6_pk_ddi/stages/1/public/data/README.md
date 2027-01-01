# 阶段 1 数据说明

来源：Abdullahi 等（2020）公开数据（Dryad 10.5061/dryad.z612jm683 / Zenodo 4950452，CC0-1.0）中 ARM/DHA LC-MS/MS 分析报告工作簿，由 `source_data/Copy_of_AR_ARM_LF20141015P_(for_ARM).xlsx` 的 Sheet `Sample summary no links (HK)` 派生，共 484 条有效样本行，浓度与溶血文本原样保留。

## 文件

`arm_dha_samples.csv` — 484 行 × 8 列：

| 列 | 含义 |
| --- | --- |
| `subject_id` | 受试者研究编号（62 人：`BC65xxx` / `GS65xxx`） |
| `group` | `patient`（HIV 阳性、服用奈韦拉平 ARV 治疗，31 人）或 `volunteer`（HIV 阴性健康志愿者，31 人） |
| `day` | 相对采样日（本阶段全部为 0，即末次给药日） |
| `hour` | 相对采样小时（0、0.5、1、2、3、4、6、8） |
| `timepoint` | 原表时间点标签（`D0 H0`、`D0 H1/2`、`D0 H1`…`D0 H8`） |
| `DHA_ng_mL` | 双氢青蒿素（dihydroartemisinin）血浆浓度 ng/mL；`<LLOQ` 为字符串 |
| `ARM_ng_mL` | 蒿甲醚（artemether）血浆浓度 ng/mL；`<LLOQ` 为字符串 |
| `hemolysis` | 溶血评分：`No`（无）、`H1`、`H2` |

## 说明

- 原工作簿报告范围（LLOQ–ULOQ）：DHA 与 ARM 均为 1.14–575 ng/mL；`<LLOQ` 表示低于定量下限，未给出具体数值。
- 原工作簿表头前有多行 QC/方法性能与授权信息，表尾有溶血图例行；本 CSV 只保留样本行。
- 部分受试者缺少个别时间点（每人 6–8 点不等）；时间点以 `timepoint`/`hour` 为准。
- 本阶段不包含 CYP2B6 基因型，也不包含本芴醇（LF）/去丁基本芴醇（DLF）数据。
- 数据为公开研究数据，仅用于方法学/统计练习，不构成个体临床建议。
