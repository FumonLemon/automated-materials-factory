# 阶段 2 数据说明

来源：同阶段 1（Zenodo 4621031，CC-BY-4.0），从原始 `Data` 表派生，218 行。阶段 1 文件仍在工作区。

## 文件

`EXTRACTNOAC_FAS_stage2.csv` — 218 行 × 8 列：

| 列 | 含义 |
| --- | --- |
| `Study Arm` | 随机分组：`TXA`（106）或 `Placebo`（112） |
| `Gender` | 性别（`F` / `M`） |
| `Age` | 年龄（岁） |
| `Number of extracted teeth` | 拔牙数量（1–19，均值 2.84） |
| `Procedural Bleedingscore (VAS scale 0-10)` | 术中出血评分（0–9） |
| `Early Oral Bleeding (yes/no)` | 早期口腔出血：拔牙当日或次日（day 0–1）发生的任何口腔出血，1/0 |
| `Delayed Oral Bleeding (yes/no)` | 延迟口腔出血：拔牙后第 2–7 天（day 2–7）发生的任何口腔出血，1/0 |
| `Oral bleeding (yes/no)` | 7 天内任何口腔出血（主要终点），1/0 |

## 说明

- 时点定义来自试验方案与论文：early = on the day of extraction or the day after（day 0–1）；delayed = on day 2 or later（day 2–7，随访至第 7 天）。
- `Early` 与 `Delayed` 可以同时为 1（同一患者可在两个时点均出血）；二者的并集等于 `Oral bleeding`，但直接相加会重复计数。
- `Length of follow-up (days)` 与 `No. Oral Bleedings` 不在本阶段文件中，可在阶段 1 文件中读取。
- 仅用于方法学/统计练习，不构成个体临床建议。
