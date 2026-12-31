# 来源与派生说明（Provenance）

## 论文与数据

- 论文：Gómez, C., Alimajstorovic, Z., Othonos, N., Winter, D. V., White, S. J., Lavery, G. G., Tomlinson, J., Sinclair, A. J., et al. (2023). *Identification of a human blood biomarker of pharmacological 11β-hydroxysteroid dehydrogenase 1 inhibition*. British Journal of Pharmacology. DOI: https://doi.org/10.1111/bph.16251
- 数据集：Zenodo record 8403032，DOI https://doi.org/10.5281/zenodo.8403032（发布 2023-09-23）。
- 许可：CC-BY-4.0（Zenodo API `metadata.license.id` 核对）。
- 绑定关系：Zenodo `related_identifiers` 含 `isDerivedFrom` → `10.1111/bph.16251`；数据描述与文件名同样指向该论文/DOI。来源卡 `source_card.md` 判定绑定明确。
- 原始文件完整性：`source_data/SHA256SUMS` 记录了下载文件校验和；本任务未修改 `source_data/` 中任何文件。

## 本任务使用的原始文件

原始文件名前缀：`310030-214978_10.1111_bph.16251_CGC_Human_Biomarker_`

| 原始文件（`source_data/` 下） | 用途 | 公开阶段 |
| --- | --- | --- |
| `..._26_2.csv` | 队列 A 主表（60 行 × 27 列，30 人 × Visit.2/Visit.4） | 阶段 1（Visit.2 子集 30 行）、阶段 2（全表 60 行） |
| `..._28_2.csv` | 队列 B 血浆 LC-MS/MS + 尿比值 + `AZD4017 uM`（56 行 × 20 列） | 阶段 3 |
| `..._28_1.csv` | 队列 A 血清胆汁酸绝对定量（58 行 × 18 列，原表含行尾空列） | 阶段 3 |

其他 `source_data/` 文件（`28_3` 人口学、`28_4` 临床/类固醇、`4_1`–`4_5` LC-MS/MS 原始/汇总表、作者 R 脚本、metadata `.txt`、`zenodo_record.json`）未被复制进公开阶段，仅用于来源核对与可选的背景验证。

## 派生操作

由 `build_public_data.py` 从 `source_data/` 生成，均为确定性转换，未改变任何单元格值：

1. 阶段 1 `stages/1/public/data/cohort_a_baseline.csv`：读取 `..._26_2.csv`，筛选 `Visit == "Visit.2"` 的 30 行，保留原表头与原值。
2. 阶段 2 `stages/2/public/data/cohort_a_paired.csv`：原样复制 `..._26_2.csv` 全部 60 行 × 27 列（`Visit.2` 30 行、`Visit.4` 30 行）。
3. 阶段 3 `stages/3/public/data/cohort_b_plasma.csv`：原样复制 `..._28_2.csv` 全部 56 行 × 20 列。
4. 阶段 3 `stages/3/public/data/cohort_a_serum_abs.csv`：读取 `..._28_1.csv`，仅删除行尾一个无名空列（原始表头末尾为空单元格），得 58 行 × 18 列，值未修改。

公开数据说明文件 `stages/*/public/data/README.md` 由题目架构师撰写，解释列含义、审计提示、拼写/单位/替换值（如 `AZD4017 uM` 的 `0.05` = LLOD/2）与局限性。

## 使用约束与已知不一致

- 仅用于方法学/统计练习；数据为公开去标识科研数据（受试者/样本代码，无姓名等直接标识），不提供个体临床建议。
- 已知口径差异：原始 `26_2_M.txt` 写队列 A n=29，而 `26_2.csv`/`28_3.csv` 为 30 人（`28_1.csv` 为 29 人，缺 T16）；`28_2.csv` 的 `Time` 拼写为 `Pre-Teatment`；`28_2.csv` 有 1 个 Serum 样本与 2 名单次访视受试者；`28_2.csv` 与 `4_5.csv` 的 AZD4017 浓度列单位/量级不同（约 2.38 倍），本任务只用 `28_2.csv` 内给出的 `AZD4017 uM`，不做跨表换算。
- 未复算作者完整 LC-MS/MS 峰面积/定量流程；本任务数值全部来自作者公开的汇总表。
