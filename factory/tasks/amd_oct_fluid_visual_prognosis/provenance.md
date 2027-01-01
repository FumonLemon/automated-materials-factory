# 来源与派生说明（Provenance）

## 论文与数据

- 论文：Fu, D. J., Faes, L., Wagner, S. K., Moraes, G., Chopra, R., Patel, P. J., Balaskas, K., Keenan, T. D. L., Bachmann, L. M., & Keane, P. A. (2021). *Predicting Incremental and Future Visual Change in Neovascular Age-Related Macular Degeneration Using Deep Learning*. Ophthalmology Retina, 5(11), 1074–1084. DOI: https://doi.org/10.1016/j.oret.2021.01.009
- 数据集：Dryad DOI https://doi.org/10.5061/dryad.573n5tb5d（v1，2021-02-04）；Zenodo 镜像 record 4509402，DOI https://doi.org/10.5281/zenodo.4509402。
- 许可：CC0-1.0（Dryad API `license` = `https://spdx.org/licenses/CC0-1.0.html`；Zenodo `metadata.license.id` = `cc-zero`）。
- 绑定关系：Zenodo `related_identifiers` 含 `isCitedBy` → `10.1016/j.oret.2021.01.009`；Dryad `relatedWorks.primary_article` 为同一 DOI；数据 README 写明论文标题、年份与 Moorfields Eye Clinic；926 只眼与论文 Participants 一致；变量（`va`、`vol_irf/rpe/srf/ped/shrm/intrarethyperreflect` 及其 `_change`）与论文 qOCT 参数一致。
- 去标识化：仅匿名 UUID（`anonid`）、眼别、年龄组、自报种族、性别、相对随访天数、ETDRS 视力与 6 个自动分割体积及其变化；无姓名、病历号、日历日期、地址、自由文本、OCT 影像；README 明确年龄分箱以助去标识。本任务未做任何再识别尝试。

## 本任务使用的原始文件（`source_data/`，未修改）

| 原始文件 | 用途 | 公开阶段 |
| --- | --- | --- |
| `dataframe.csv`（4,630 行 × 21 列，1,489,723 B） | 唯一数据来源（全部公开 CSV 由其派生） | 阶段 1/2/3 |
| `README.rtf`（2,873 B） | 原始数据说明 | 阶段 3 `docs/`（原样复制） |
| `R_code_for_analysis.R`（6,302 B） | 原始分析脚本（引用缺失的 `inj_num` 列，构成数据工程陷阱） | 阶段 3 `docs/`（原样复制） |
| `zenodo_record.json`、`SHA256SUMS` | 来源核对与哈希校验 | 不公开 |

## 派生操作

由 `task_candidate/scripts/build_public_data.py`（仅标准库 `csv`/`pathlib`）确定性生成；**未修改任何单元格值**，仅新增 `visit` 列（1–5），派生规则：对每个 `anonid` 按 `time` 升序（并列时按原始行序）排序后编号。原因：原始 README/R 脚本引用的 `inj_num` 列在 `dataframe.csv` 中不存在（21 列核对确认），R 脚本直接运行会报错。

1. 阶段 1 `stages/1/public/data/amd_oct_baseline.csv`：`visit == 1` 的 926 行，保留原始 21 列 + `visit`。
2. 阶段 2 `stages/2/public/data/amd_oct_baseline_12m.csv`：`visit ∈ {1, 5}` 的 1,852 行，保留原始 21 列 + `visit`。
3. 阶段 3 `stages/3/public/data/amd_oct_full.csv`：全部 4,630 行，保留原始 21 列 + `visit`。
4. 阶段 3 `stages/3/public/docs/README.rtf`、`R_code_for_analysis.R`：从 `source_data/` 原样复制。

## 已知数据缺口

- `inj_num` 列缺失（README 与 R 脚本引用但数据中无）；源 README 定义 `inj_num` 为**累计注射次数**（5 代表 12 个月时点，不是第 5 针）→ 访视序号由 `time` 排序派生，无法精确还原单次注射间隔；6 眼首访 `time > 0`；1 眼 visit 4/5 `time` 同为 350 天（按原始行序编号）。
- 仅 5 次不规则访视（中位 0/28/56/112/364 天），无注射次数/间隔记录、无日历日期。
- 源数据全部 `va_change` / `vol_*_change` 列经逐行核对等于**文件相邻两行的差（跨眼）**，不是眼内相邻访视差：`va_change` 首访 890/926 非 0，visit 5 仅 20/926 等于 `va5−va4`；`vol_*_change` 首访 923–925/926 非 0，与眼内 `vol(k)−vol(k−1)` 相符的行数仅 0–76/3704。因此任何眼内访视变化都必须按 `anonid` 用 `va`/`vol_*` 两行相减派生；源 `_change` 列不可用于访视间变化分析（也解释了与源 README.rtf 文字描述的不一致）。
- 无原始 OCT 影像，无法复现论文深度学习模型。
- 单中心（Moorfields）、回顾性、2007–2017、无未治疗对照臂。
