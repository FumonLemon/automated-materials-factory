# 阶段 1 数据说明

来源：Giles, Mahoney, Brunyé, Taylor & Kanarek (2014), *PLoS ONE* 9(12): e113618（DOI 10.1371/journal.pone.0113618）；Dryad 10.5061/dryad.64313（Zenodo 镜像 4973029，DOI 10.5281/zenodo.4973029，许可 CC0-1.0）。源文件 `Giles_PLOS_Data.xlsx`（SHA-256 `a24121d20bcd979380271837e21e8886662b43b0dde79a87fa374b715863d763`）的 `HR` 与 `Cort` sheet 由 `evidence/architect_datasets.py` 长表化，仅重排、未改数值。

## 条件与设计

- 4 个实验日（随机交叉，但每个受试者各条件基线并不相等）：
  - `Trier` = TSST（Trier Social Stress Test）
  - `CP` = SECPT（Socially Evaluated Cold Pressor Test）
  - `Math` = MAT（Mental Arithmetic Task）
  - `Control` = 对照
- 源文件没有实验顺序、清洗期长度、性别、年龄、体质、进食或昼夜节律信息；不要编造。

## `hr_long.csv`（480 行 = 24 人 × 4 条件 × 5 时点）

| 列 | 含义 |
| --- | --- |
| `participant` | 受试者编号（1–24、26；缺 3、25） |
| `condition` | `Trier` / `CP` / `Math` / `Control` |
| `timepoint` | 1–5；源表列为 `T1–T5`、`CP1–CP5`、`M1–M5`、`C1–C5`。源数据未标注每个时点的钟表时间；1 为基线，2 为应激后时点，3–5 为后续/恢复时点 |
| `hr_bpm` | 该时段的平均心率（bpm）；不是原始心电/PPG 波形 |

HR 无缺失格。HR 是时段平均心率，无法计算 HRV 或分离交感/副交感。

## `cort_long.csv`（304 行 = 19 人 × 4 条件 × 4 时点）

| 列 | 含义 |
| --- | --- |
| `participant` | 受试者编号（1、2、4、6、7、9、10、11、13、14、15、16、17、18、20、22、23、24、26） |
| `condition` | 同上；源表列名前缀为 `Trier` / `Coldpres` / `Math` / `Control` |
| `timepoint` | 1–4；1 为基线，2–4 为应激后/恢复（无钟表时间） |
| `cortisol_raw` | 唾液皮质醇原始值（源表头未注明单位；正值） |

Cort 缺 5 名受试者（5、8、12、19、21）；源 sheet 末尾另有 1 个全空行，未纳入 CSV。源文件同时含对应的 log10 列（`LgTSST`、`LgSECPT`、`LgMAT`、`LgControl`），本任务只公开 raw 列以避免重复计列；不要据此假设单位或换算方式。

## 注意

- 各条件基线不必相等（交叉设计也在不同实验日测量）；直接比较应激后原始值可能与基线校正后的结论不同。
- 只有受试者编号，无任何可识别个人信息。
