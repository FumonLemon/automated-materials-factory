# 阶段 2 数据说明

新增来源：同一 `Giles_PLOS_Data.xlsx` 的 `POMS` sheet，长表化为 `poms_long.csv`（阶段 1 的 `hr_long.csv`、`cort_long.csv` 仍在工作区，字段见阶段 1 的 `data/data_contract.md` 或本阶段复制的同名文件说明）。仅重排，未改数值。

## `poms_long.csv`（2688 行 = 24 人 × 7 维度 × 4 条件 × 4 时点）

| 列 | 含义 |
| --- | --- |
| `participant` | 受试者编号（1–24、26；24 人，完整） |
| `subscale` | `Tension` / `Depression` / `Anger` / `Vigor` / `Fatigue` / `Confusion` / `TotalMood` |
| `condition` | `Trier` / `CP` / `Math` / `Control`（源表列名中 Fatigue 的 CP 写作 `Coldpres`，已统一为 `CP`；其余为 `Trier`/`CP`/`Math`/`Control`） |
| `timepoint` | 1–4；1 为基线，2–4 为应激后/恢复（源数据未标注钟表时间） |
| `score` | 该维度分值（无量纲）；`TotalMood` 为综合分 |

源 sheet 表头末尾两列（`Anger.Control.4`、`TotalMood.Control.4`）顺序与其他列不同，本 CSV 按列名取值，不依赖位置。

无缺失格。注意：这是随机交叉设计但各实验日基线分数并不相等（例如对照日的 Tension/Depression/Fatigue/Confusion 基线高于 Trier 日，Trier 日的 Vigor 基线高于对照日）；比较应激后效果时必须考虑基线。时点 1 为基线，基线后时点包含恢复期；源数据无任务起止时间、性别、年龄、顺序/周期效应变量。

---

## 阶段 1 文件（仍在工作区，字段不变）

来源：`Giles_PLOS_Data.xlsx` 的 `HR` 与 `Cort` sheet，仅重排、未改数值。条件：`Trier`=TSST、`CP`=SECPT、`Math`=MAT、`Control`=对照；源数据无实验顺序/时点钟表时间/性别年龄/昼夜节律信息。

- `hr_long.csv`（480 行 = 24 人 × 4 条件 × 5 时点）：`participant`（1–24、26，缺 3、25）、`condition`、`timepoint`（1–5，1=基线，2=应激后，3–5 后续/恢复）、`hr_bpm`（该时段平均心率，非原始波形，无缺失）。不能算 HRV。
- `cort_long.csv`（304 行 = 19 人 × 4 条件 × 4 时点）：同上列名，值为 `cortisol_raw`（源表头未注明单位；缺 5 人：5、8、12、19、21；源 sheet 末尾 1 个全空行未纳入；源 log10 列未公开）。各条件基线不必相等。
