# 阶段 1 数据说明

来源：Gómez et al. 2023（Br J Pharmacol，DOI 10.1111/bph.16251）公开数据集 Zenodo 8403032（CC-BY-4.0）。由原始 `source_data/310030-214978_10.1111_bph.16251_CGC_Human_Biomarker_26_2.csv` 派生：仅保留 `Visit == "Visit.2"` 的 30 行（每名受试者 1 行），列与单元格值未修改（下文列名为原表列名）。

## `cohort_a_baseline.csv` — 30 行 × 27 列

| 列 | 含义 |
| --- | --- |
| `Participant` | 受试者代码（`T01`–`T32` 中 30 个唯一值，缺 `T24`、`T27`） |
| `Serum.TC` / `Serum.HDL` / `Serum.TG` | 血清总胆固醇 / HDL-胆固醇 / 甘油三酯（mmol/L） |
| `Serum.Bil` / `Serum.ALT` / `Serum.ALP` / `Serum.Alb` / `Serum.GGT` / `Serum.AST` | 血清胆红素、肝酶、白蛋白等 |
| `Serum.Androstenedione` / `Serum.DHEAS` / `Serum.SHBG` / `Serum.Testosterone` / `Serum.ACTH` / `Serum.Cortisol` | 血清类固醇与 ACTH |
| `Urine.a.THF.THF.THE.ratio` | 尿 (5α-THF + THF)/THE 比值（原列名，即论文中的 (aTHF+THF)/THE） |
| `Urine.THF.THE.ratio` | 尿 THF/THE 比值 |
| `Urine.THF.a.THF.ratio` | 尿 THF/5α-THF 比值 |
| `Urine.Cortisol.Cortisone.ratio` | 尿皮质醇/可的松比值 |
| `GCDCA.G7oxoLCA.ratio` | 血 GCDCA/G7oxoLCA 比值 |
| `GUDCA.G7oxoLCA.ratio` | 血 GUDCA/G7oxoLCA 比值（本任务目标标志物） |
| `Code` / `Name` | 样本编码（`Name` 为样本级编号，跨表联接用） |
| `Visit` | 全部为 `Visit.2`（基线） |
| `Group` / `Treatment` | 分组标签（`Active.V2` / `Active` 与 `Placebo`；每组 15 人） |

## 关键结构

- 队列 A：健康男性志愿者 n=30（原 metadata 写 n=29，实际表为 30 人、随机 15/15），每人基线 1 行。
- 数值列无缺失；比值列均为正。
- 本阶段只有基线数据，没有用药后访视；不要据此估计治疗效应。

## 说明

- 数据为公开去标识科研数据，仅用于方法学/统计练习，不构成个体临床建议。
- 血比值列为 GUDCA（产物）与 G7oxoLCA（11β-HSD1 的底物）的比值；11β-HSD1 把 7-氧代石胆酸（G7oxoLCA）还原为 CDCA/UDCA，抑制剂使底物 G7oxoLCA 蓄积，故产物/底物比值预期下降。基线阶段不检验该机制。
