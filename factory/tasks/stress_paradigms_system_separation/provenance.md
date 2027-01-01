# 来源记录

- 论文：Giles, G. E., Mahoney, C. R., Brunyé, T. T., Taylor, H. A., & Kanarek, R. B. (2014). *Stress Effects on Mood, HPA Axis, and Autonomic Response: Comparison of Three Psychosocial Stress Paradigms*. PLoS ONE, 9(12), e113618. DOI: https://doi.org/10.1371/journal.pone.0113618
- 数据：Dryad DOI https://doi.org/10.5061/dryad.64313（v1，2015-11-13）；Zenodo 镜像 record 4973029，DOI https://doi.org/10.5281/zenodo.4973029。
- 许可：CC0-1.0（Dryad API `CC0-1.0`；Zenodo `metadata.license.id = cc-zero`）。
- 文件：`source_data/source_data/Giles_PLOS_Data.xlsx`（53,419 B，SHA-256 `a24121d20bcd979380271837e21e8886662b43b0dde79a87fa374b715863d763`，与 `SHA256SUMS` 一致）；`zenodo_record.json`（SHA-256 `bdcc9923db8be1dd03bcd1467913ccefed13bf50c4b9c72bac727e92692b065f`）。
- 绑定说明：Dryad/Zenodo 记录标题 `Data from: Stress effects on mood, HPA axis, and autonomic response: comparison of three psychosocial stress paradigms` 与论文标题一致；Zenodo `related_identifiers` 含 `isCitedBy` → `10.1371/journal.pone.0113618`；同一作者团队；7 个 sheet（POMS/HR/Cort/AA/NB Hit/NB RT/NB Sens）与论文 Methods 变量一致；复算 Trier 的皮质醇/HR 反应方向与论文一致。
- 去标识化：仅受试者编号（1–26，含缺号 3、25，以及 Cort/AA 的子集），无姓名、年龄、性别、联系方式、地址、日期或机构；未做再识别。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py` 从 `source_data/source_data/Giles_PLOS_Data.xlsx` 真实派生（仅重排为长表，未改数值、未做分析派生列）：

| 公开文件 | 源 sheet | 派生操作 |
| --- | --- | --- |
| `stages/1/public/data/hr_long.csv` | `HR` | 24 人 × 4 条件 × 5 时点长表化（480 行）；列 `T1–T5`、`CP1–CP5`、`M1–M5`、`C1–C5` 映射为 condition + timepoint 1–5 |
| `stages/1/public/data/cort_long.csv` | `Cort` | 19 人 × 4 条件 × 4 时点 raw 皮质醇长表化（304 行）；仅 raw 列，未纳入 log10 列；尾部空行未纳入 |
| `stages/2/public/data/poms_long.csv` | `POMS` | 24 人 × 7 维度 × 4 条件 × 4 时点长表化（2688 行）；按列名取值（源末尾两列顺序错位）；Fatigue 的 `Coldpres` 统一为 `CP` |
| `stages/3/public/data/aa_long.csv` | `AA` | 23 人 × 4 条件 × 4 时点 raw AA 长表化（368 行）；仅 raw 列，未纳入 log10 列 |
| `stages/3/public/data/nb_hit_long.csv` | `NB Hit` | 24 人 × 4 条件 × 3 时点 × 3 blocks 长表化（864 行）；按 participant 编号对齐，不依赖行序 |
| `stages/3/public/data/nb_rt_long.csv` | `NB RT` | 同上（864 行；保留源缺失格 1 个：participant 18 / Control / t3 / b1） |
| `stages/3/public/data/nb_sens_long.csv` | `NB Sens` | 同上（864 行）；仅前 36 个原始 d′ 列，源 18 个全空差值列（38–55 列）未公开 |

每个阶段附带 `data_contract.md`（后续阶段包含前阶段文件说明，因为在工作区中按同名文件累积复制）。

## 未纳入公开数据的部分及原因

- `Cort`/`AA` 的 log10 列（`LgTSST`/`LgSECPT`/`LgMAT`/`LgControl`）：源文件同时给出的变换列，与 raw 重复；本任务仅公开 raw 以避免重复计列，不改变原值。
- `Cort` sheet 末尾 1 个全空行：空行，未纳入。
- `NB Sens` sheet 第 38–55 列（18 个 `t2_t1`/`t3_t1` 差值列）：所有行为空（432 格缺失）；不编造，不公开。
- 实验条件（实验顺序、清洗期、时点钟表时间、任务起止、性别/年龄/体质、进食/昼夜节律、皮质醇/AA 单位）：源数据未提供，不编造。
- 原始 HR 波形 / HRV、ACTH、儿茶酚胺、炎症指标：源数据没有，不编造。

## 引用要求

报告需注明数据来源（Dryad 10.5061/dryad.64313 / Zenodo 4973029）与论文 DOI（10.1371/journal.pone.0113618），说明 CC0-1.0 许可；不得把数据声称为本任务原创；不得把推断的机制/结论写成数据表事实；不得给出个体临床/心理建议。
