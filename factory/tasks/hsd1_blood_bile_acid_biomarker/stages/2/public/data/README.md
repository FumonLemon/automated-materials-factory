# 阶段 2 数据说明

来源：Gómez et al. 2023（Br J Pharmacol，DOI 10.1111/bph.16251）公开数据集 Zenodo 8403032（CC-BY-4.0）。由原始 `source_data/310030-214978_10.1111_bph.16251_CGC_Human_Biomarker_26_2.csv` 直接复制：全部 60 行 × 27 列，单元格值未修改。阶段 1 的 `cohort_a_baseline.csv` 就是本文件的 Visit.2 子集（30 行）。

## `cohort_a_paired.csv` — 60 行 × 27 列

列与阶段 1 相同（见 `stages/1/public/data/README.md`），新增可见的是 `Visit` 的第二水平：

| 列 | 含义 |
| --- | --- |
| `Visit` | `Visit.2`（基线，30 行）或 `Visit.4`（7 天治疗后，30 行） |
| `Treatment` | `Active`（400 mg AZD4017 bid + 20 mg prednisolone qd）或 `Placebo`（安慰剂 + prednisolone），各 15 人 |
| `Group` | `Active.V2` / `Active.V4` / `Placebo.V2` / `Placebo.V4` |
| `Participant` | 受试者代码（`T01`–`T32` 中 30 个唯一值，缺 `T24`、`T27`），每人 2 行 |
| `Name` | 样本级编号（`JTserum01`…），跨表联接键 |

## 干预与设计（原 metadata）

- 队列 A：健康男性志愿者，随机双盲安慰剂对照；所有受试者每日口服 20 mg prednisolone，并同时口服 400 mg AZD4017 或安慰剂、每日两次，共 7 天（NCT03111810）。
- 早晨采血，基线（Visit.2）与治疗 7 天后（Visit.4）。血比值栏为 GUDCA、GCDCA 与 G7oxoLCA 的比值；尿比值栏为类固醇代谢物比值。
- 缺失：`GUDCA.G7oxoLCA.ratio` 等比值列在 60 行中均无缺失；完整表无缺失单元格。

## 说明

- 原 metadata（`26_2_M.txt`）写队列 A n=29，而本表与人口学表为 30 人（随机 15/15）——报告时以表格实际人数为准并注明口径差异。
- 数据为公开去标识科研数据，仅用于方法学/统计练习，不构成个体临床建议。
