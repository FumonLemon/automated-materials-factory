# 阶段 3 数据说明

来源：Gómez et al. 2023（Br J Pharmacol，DOI 10.1111/bph.16251）公开数据集 Zenodo 8403032（CC-BY-4.0）。本阶段两个文件分别由原始 `source_data/..._28_2.csv`（原样复制）与 `source_data/..._28_1.csv`（仅删除行尾一个无名空列，值未改）派生。

## 1. `cohort_b_plasma.csv` — 56 行 × 20 列（队列 B）

| 列 | 含义 |
| --- | --- |
| `Treatment` | `Active`（AZD4017 400 mg bid）或 `Placebo`，行数 Active 32 / Placebo 24 |
| `Participant` | 受试者代码（`S01`…），每 1–2 行 |
| `Sample Type` | 基质：`Plasma`（55 行）或 `Serum`（1 行，异常样本，报告时需标注） |
| `Visit` | `Baseline` 或 `12 weeks` |
| `Name` | 样本级编号（`ASplasma01` 等） |
| `Time` | `Pre-Teatment`（原表拼写如此）或 `Post-Treatment` |
| `Group` | `Active.Pre` 17、`Active.Post` 15、`Placebo.Pre` 12、`Placebo.Post` 12 |
| `Urine.THE` / `Urine.THF` / `Urine.a.THF` | 尿类固醇代谢物 |
| `Urine.aTHF.THF.THE.ratio` | 尿 (5α-THF + THF)/THE 比值（经典读数的尿检版本） |
| `Urine.Cortisol.Cortisone.ratio` | 尿皮质醇/可的松比值 |
| `Urine.THF.THE.ratio` | 尿 THF/THE 比值 |
| `GCDCA` / `GUDCA` / `G7oxoLCA` | 血浆胆汁酸绝对浓度（LC-MS/MS，单位 nM；原 metadata：低于 LLOD 的样本设为 LLOD/2。`G7oxoLCA` 最小值 0.04 nM 即 LLOD/2，多次重复出现） |
| `GCDCA.G7oxoLCA.ratio` / `GUDCA.G7oxoLCA.ratio` | 对应比值 |
| `ID` | 样本级编号（如 `AS_01`） |
| `AZD4017 uM` | 血浆 AZD4017 浓度（µM）。`0.05` 是低于定量限时按“最低检测值一半 / LLOD/2”替换的值（含安慰剂组与全部基线样本），不是实测 0.05 µM |

**结构要点（供审计，不代替你自己核对）**：`S19`、`S102` 只有基线行（Active），无法配对；1 行 `Sample Type` 为 `Serum`；`Participant` × `Visit` 配对后 Active 15 / Placebo 12。队列 B 入组 29 人（原 metadata 亦写 n=29）。

## 2. `cohort_a_serum_abs.csv` — 58 行 × 18 列（队列 A）

| 列 | 含义 |
| --- | --- |
| `Treatment` | `Active` 30 行 / `Placebo` 28 行 |
| `Sample Type` | 全部为 `Serum` |
| `Visit` | `Visit.2`（29 行）/ `Visit.4`（29 行） |
| `Name` | 样本级编号（`JTserum01`…）：与阶段 2 `cohort_a_paired.csv` 的 `Name` 完全相同，是联接键 |
| `Time` | `Pre-Teatment`（原拼写）/ `Post-Treatment` |
| `Group` | `Active.Pre`、`Active.Post`、`Placebo.Pre`、`Placebo.Post`（各 15/15/14/14） |
| `Urine.*` | 与阶段 2 相同的尿类固醇读数 |
| `GCDCA` / `GUDCA` / `G7oxoLCA` | 血清胆汁酸绝对浓度（LC-MS/MS，单位 nM；低于 LLOD 的样本按 LLOD/2 计，`G7oxoLCA` 最小值 0.04） |
| `GCDCA.G7oxoLCA.ratio` / `GUDCA.G7oxoLCA.ratio` | 对应比值（与阶段 2 的比值列一致） |
| `ID` | 样本级编号（`JT_01`…），每行唯一，**不是**受试者键 |
| `AZD4017 uM` | 血清 AZD4017 浓度，`0.05` 为 LLOD/2 替换值 |

**结构要点**：58 行来自 29 名受试者（15 Active / 14 Placebo）；阶段 2 的 30 名受试者中，一名受试者的两个样本（`JTserum31`、`JTserum32`）不在本表，故配对 n=29。

## 说明

- 两列 `AZD4017 uM` 的替换值（0.05）与数值量级依原表，不做单位换换算；如需比较绝对浓度，仅在所给表内比较。
- 胆汁酸绝对浓度单位为 nM（原 metadata：Samples yielding a concentration below LLOD were set as LLOD/2 (nM)）；`G7oxoLCA` 的 0.04 即 LLOD/2，以 0.04 为基线的百分比变化对下限极敏感，报告时应同时给出绝对变化与 AUC。
- `S05` 的基线样本为 `Serum`、12 周样本为 `Plasma`（同一配对内基质不一致）；`S22`（Active）与 `S05`（Placebo）的基线/12 周尿值完全相同（363/60/67/0.35/1.67/0.17，可能为原表缺失填补/结转）。配对检验需说明如何处理这两例（零差值/排除敏感性）。
- 数据为公开去标识科研数据，仅用于方法学/统计练习，不构成个体临床建议。
