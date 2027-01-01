# 阶段 3 数据说明

新增来源：同一 `Giles_PLOS_Data.xlsx` 的 `AA`、`NB Hit`、`NB RT`、`NB Sens` sheet，分别长表化（阶段 1–2 的 HR、Cort、POMS 文件仍在工作区）。仅重排，未改数值。

## `aa_long.csv`（368 行 = 23 人 × 4 条件 × 4 时点）

| 列 | 含义 |
| --- | --- |
| `participant` | 受试者编号（23 人；缺 21） |
| `condition` | `Trier` / `CP` / `Math` / `Control`（源表 CP 前缀为 `Coldpres`） |
| `timepoint` | 1–4；1 为基线，2–4 为应激后/恢复（无钟表时间） |
| `aa_raw` | 唾液 α-淀粉酶原始值（源表头未注明单位；全为正） |

源 sheet 另含对应 log10 列（`LgTSST`、`LgSECPT`、`LgMAT`、`LgControl`），未纳入公开 CSV；不要假设单位或换算。无缺失格。注意各条件基线不同（Control 基线明显低于应激条件）。未记录进食、昼夜节律或采集时间。

## NB 长表（各 864 行 = 24 人 × 4 条件 × 3 时点 × 3 blocks）

- `nb_hit_long.csv` → `hit_rate`（命中率，0–1）；无缺失。
- `nb_rt_long.csv` → `rt_ms`（反应时，ms）；缺 1 格（受试者 18、`Control`、timepoint 3、block 1 在源表为空）。
- `nb_sens_long.csv` → `dprime`（灵敏度 d′，约 −2.1…2.1）；无缺失。

| 列 | 含义 |
| --- | --- |
| `participant` | 受试者编号（24 人；行序与其他 sheet 不同，按 id 对齐） |
| `condition` | `Trier` / `CP` / `Math` / `Control`（源列前缀 `trier`/`cp`/`math`/`con`） |
| `timepoint` | 1–3（源列 `t1`–`t3`），条件内任务 block 组顺序；**不是**基线/应激时点标签，源数据未标注其与应激任务的时间关系 |
| `block` | 1–3（源列 `b1`–`b3`） |
| `hit_rate` / `rt_ms` / `dprime` | 工作记忆任务指标 |

源 `NB Sens` sheet 表头有 55 列，但 38–55 列（18 个 `t2_t1`/`t3_t1` 差值列）在所有行均为空，长表只包含前 36 个原始 d′ 值列（4 条件 × 3 时点 × 3 blocks）；需要前后差值时必须从原始列自行计算。不要编造缺失的源数据差值列。

---

## 阶段 1–2 文件（仍在工作区，字段不变）

来源同上（仅重排，未改数值）；条件 `Trier`=TSST、`CP`=SECPT、`Math`=MAT、`Control`=对照。源数据无实验顺序、时点钟表时间、性别/年龄/昼夜节律/进食信息。

- `hr_long.csv`（480 行 = 24 人 × 4 条件 × 5 时点）：`participant`（1–24、26，缺 3、25）、`condition`、`timepoint`（1–5，1=基线，2=应激后，3–5 后续/恢复）、`hr_bpm`（时段平均心率，非原始波形，无缺失）。不能算 HRV。
- `cort_long.csv`（304 行 = 19 人 × 4 条件 × 4 时点）：`participant`（缺 5、8、12、19、21）、`condition`、`timepoint`（1–4，1=基线）、`cortisol_raw`（源表头未注明单位；源 log10 列未公开）。源 sheet 末尾 1 个全空行未纳入。
- `poms_long.csv`（2688 行 = 24 人 × 7 维度 × 4 条件 × 4 时点）：`participant`、`subscale`（Tension/Depression/Anger/Vigor/Fatigue/Confusion/TotalMood）、`condition`、`timepoint`（1–4，1=基线）、`score`（无量纲；TotalMood 为综合分）；无缺失。各实验日基线不相等。
