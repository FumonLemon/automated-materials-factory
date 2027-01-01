# 数据说明（阶段 3）

## 文件
阶段 1/2 的两个文件在本阶段仍可继续使用（累计发布）：
- `coughsperday_stage2.csv`：809 行 × 18 列，日级咳嗽 + 痰检。
本阶段新增：

### `participants.csv`（64 行 × 10 列，每例 1 行）
- `cod_pac_st`：参与者研究编号（与日级表、24 小时表可连接）。
- `sexo`：1 = 男，2 = 女。
- `age`：入组年龄（岁）。
- `prior_TB`：既往是否被诊断过结核（`yes`/`no`，1 个 `NA`）。
- `ingresmes`：家庭月收入（秘鲁索尔，9 个 `NA`）——本任务不使用。
- `procedence`：来源医院（两家公立医院，57 / 7）——本任务不使用。
- `first_smear`：首次痰涂片结果：`0` 阴性、`666` 少菌、`1`=+、`2`=++、`3`=+++。
- `first_mods`：首次痰 MODS 培养（`POSITIVO`/`NEGATIVO`/`INDETERMINADO`）。
- `first_dias_mods`：首次培养报阳天数。
- `day0cough`：治疗前咳嗽率（**咳嗽发作/小时**，若多次记录取均值）；仅 26/64 有值。

### `24hour.csv`（6,408 行 × 10 列，55 例参与者的完整 24 小时记录）
只纳入记录时长 ≥ 23.5 小时的完整记录；每行 = 某次记录中的一个小时。
- `cod_pac_st`、`treatment_day`（给药日）、`target_day`（同阶段 1 的匹配窗）。
- `total_recording_length`：该次 24 小时记录的总长度（小时，23.51–24）。
- `validationdiscovery`：作者划分的记录子集（`discovery` / `validation`）。
- `hour_of_day`：时段文字标签；`hour_of_day_num`：数字编码，取值 **9–32**，
  从 9 AM 起算，**跨午夜**：25 = 1 AM、26 = 2 AM、…、32 = 8 AM；换算钟点小时用 `hour_of_day_num % 24`。
  **注意**：原始 `hour_of_day` 文字标签在 `hour_of_day_num` = 32 处写作 “7-8 AM”（与 31 重复），
  按数字编码 32 应为 8–9 AM；聚合钟点时以 `hour_of_day_num % 24` 为准，不要直接用文字标签。
- `coughs_per_hour`：该小时咳嗽事件数；`epochs_per_hour`：该小时咳嗽发作数。
- `epochs_per_day`：所属那次记录全天咳嗽发作数（同一记录内各行重复该值）。

## 已知数据特性
- `24hour.csv` 每例记录数不等（1–11 次，中位 5）；只有 55/64 例进入本表。
- `day0cough` 单位是 epochs/hour，而 `coughsperday` 的 `cough_rate` 是 coughs/hour——两者不同单位，不要直接相减。
- 6,408 行 = 267 次完整记录 × 24 行，每个 `(cod_pac_st, target_day)` 恰好 24 行（已验证）。
  `target_day` 范围 −2…60；`treatment_day` 范围 −2…60。
