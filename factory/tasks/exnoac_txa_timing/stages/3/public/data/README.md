# 阶段 3 数据说明

来源：同阶段 1（Zenodo 4621031，CC-BY-4.0），从原始 `Data` 表派生，218 行。阶段 1/2 文件仍在工作区。

## 文件

`EXTRACTNOAC_FAS_stage3.csv` — 218 行 × 31 列：

| 列组 | 列 |
| --- | --- |
| 分组/人口学 | `Study Arm`、`Gender`、`Age` |
| 血栓风险/合并症 | `CHADS-VASc score`、`Hypertension`、`Diabetes`、`Smoking` |
| 手术变量 | `Number of extracted teeth`、`Procedural Bleedingscore (VAS scale 0-10)` |
| NOAC 种类/剂量 | `Dabigatran`、`Rivaroxaban`、`Apixaban`、`Edoxaban`（0 或剂量字符串，如 `150mg 2x/day`；每例仅一种非 0） |
| 术中措施 | `Stitches`、`Hemostatics`、`L-PRF`、`Burring`、`Antiobiotics` |
| 口腔出血结局 | `Oral bleeding (yes/no)`、`Minor Oral Bleeding (yes/no)`、`Clinically Relevant Oral Bleeding (yes/no)`、`Major Oral Bleeding (yes/no)`、`Early Oral Bleeding (yes/no)`、`Delayed Oral Bleeding (yes/no)` |
| 其他安全/负担终点 | `Non-oral Bleeding (yes/no)`、`Any (oral or non-oral) bleeding (yes/no)`、`Unplanned medical contact (yes/no)`、`Re-interventions for oral bleeding (yes/no)`、`Thrombotic event (yes/no)`、`Allergic reaction (yes/no)`、`Unplanned NOAC interuption (yes/no)` |

## 说明

- 1 名 TXA 受试者的 `Re-interventions for oral bleeding (yes/no)` 为空（原始数据缺失），故该终点 TXA 分母为 105，其余终点分母 106/112。
- NOAC 剂量列是字符串，做剂量分析前需映射为类别或数值；列名拼写（`Antiobiotics`、`Unplanned NOAC interuption`）沿用原始数据。
- `CHADS-VASc score` 列名沿用原始数据，对应临床常用的 CHA2DS2-VASc 评分。
- 非口腔出血只有复合列 `Non-oral Bleeding (yes/no)`，公开数据没有面部血肿、鼻衄、眼部出血、淤斑等成分列，不能拆分成分。
- 所有 yes/no 列均为 1/0。仅用于方法学/统计练习，不构成个体临床建议。
