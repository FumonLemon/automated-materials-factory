# 来源记录

- 数据：Zenodo record 11143059，*Dataset for Direct comparison of different protocols to obtain Surface enhanced Raman spectra of human serum*
- 数据 DOI：https://doi.org/10.5281/zenodo.11143059 ；记录页：https://zenodo.org/records/11143059
- 数据许可：CC-BY-4.0（`source_data/zenodo_record.json` 中 `metadata.license.id = cc-by-4.0`，2027-01-01 核对）
- 数据发布：2024-05-08；3 个文件（`Instructions.docx`、`Dataset serum spectra.zip`、`Script for spectra analysis.R`），合计约 3.58 MB；zip 解压后 75 个 `.txt`（约 14 MB）
- 文件校验：`source_data/SHA256SUMS.txt`（`shasum -a 256` 核对通过）
  - `Dataset serum spectra.zip`：`8b3c57605645ce8147f289af7ec596a2477d24bd1ea4eaa96aec6e572020193b`
  - `Instructions.docx`：`f186e4392b1f3cc8540bd191650d47d1670eb65115ef71391beaeb796aa16fa5`
  - `Script for spectra analysis.R`：`398e0cb8305b45b4149b6b61103e86e5b2c008c5706a57e2c4af005182ea0fc3`
  - `zenodo_record.json`：`f5e690c680e2a2e1bd22a16a5287c70de7956463577087099ac870fcb43880c3`（本地产物哈希，不在官方 `SHA256SUMS.txt` 内，仅作题包自述校验）
- 论文：Gobbato, R., Fornasaro, S., Sergo, V., & Bonifacio, A. (2024). *Direct comparison of different protocols to obtain surface enhanced Raman spectra of human serum*. Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy. DOI: https://doi.org/10.1016/j.saa.2024.124390
- 绑定说明：Zenodo `related_identifiers` 为 `relation=isSupplementTo`、`identifier=10.1016/j.saa.2024.124390`；creators 与论文作者一致。
- 背景：每个 BWTek 导出 `.txt` 含 2,048 像素（文件头 `Pixel;Wavelength;Wavenumber;Raman Shift;Dark;Reference;Raw data #1;Dark Subtracted #1;...`），x 范围 -310.0 至 3270.7 cm⁻¹。文件名 `NN_MM_pP_YYYY-MM-DD_.txt`：NN=谱编号 01–15（按 01–05/06–10/11–15 对应 3 个制备样品），MM=重复 01–05，pP=方案 1–5，日期为测量日；5 方案 × 3 样品 × 5 重复 = 75 谱。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py`（source 根目录，标准库）从 `source_data/Dataset serum spectra.zip` 派生，**未改动数值分析口径**（仅解压读取、按方案分批、按 400≤Raman Shift≤1800 筛选公共 705 个仪器像素点并转长表；未平滑、未基线处理、未筛选；写出时 counts 取 6 位有效数字、波数取 1 位小数）：

| 公开文件 | 来源文件 | 派生操作 | 规模 |
| --- | --- | --- | --- |
| `stages/1/public/data/spectra_stage1.csv` | zip 中 p1/p2/p5 共 45 个 txt | 第 4 列 Raman Shift + 第 8 列 Dark Subtracted，取 400–1800 cm⁻¹ 的 705 点 | 45 谱 × 705 = 31,725 行 |
| `stages/1/public/data/metadata_stage1.csv` | 同上（完整 2,048 像素统计） | 全范围 max/min、负值点数、400–1800 max、≥64,000 像素数 | 45 行 |
| `stages/2/public/data/spectra_stage2.csv` | zip 中 p3 共 15 个 txt | 同上 | 15 × 705 = 10,575 行 |
| `stages/2/public/data/metadata_stage2.csv` | 同上 | 同上 | 15 行 |
| `stages/3/public/data/spectra_stage3.csv` | zip 中 p4 共 15 个 txt | 同上 | 15 × 705 = 10,575 行 |
| `stages/3/public/data/metadata_stage3.csv` | 同上 | 同上 | 15 行 |
| `stages/1/public/docs/Instructions.docx` | `source_data/Instructions.docx` | 原样复制 | 1 文件 |
| `stages/1/public/docs/spectra_analysis.R` | `source_data/Script for spectra analysis.R` | 原样复制（重命名去掉空格） | 1 文件 |

阶段间累计公开：阶段 1 45 谱（p1/p2/p5），阶段 2 共 60 谱（+p3），阶段 3 共 75 谱（+p4，全部覆盖）。`evidence/reference_stats.json` 保存全部参考统计（由同一脚本复算）。

## 未纳入公开数据的部分及原因

- 原始 txt 中的 `Dark`、`Reference`、`Raw data #1`、`%TR`、`Absorbance`、`Irradiance` 列未公开：任务聚焦 Raman Shift 与 Dark Subtracted；不补造仪器校准信息。
- 原始谱 300–400 与 1800–3270 cm⁻¹ 区域未放入公开 CSV（仅保留 400–1800 分析窗），以减少体积；全范围 max/min 与 ≥64,000 像素数已保留在 metadata 中以支持审计。
- 论文中的具体方案参数（激光功率、AgNP 浓度、孵育/去蛋白/基底条件等）不在 Zenodo 数据文件内，未写入公开数据，也不得编造。
- 无缺失文件、无 NaN；全数据负值点约 2.2%（基线噪声水平）；派生时保留负值，由解题方自行选择基线/裁剪处理。
- 数据不含临床元数据（年龄/性别/诊断等）、重复测量不确定度或仪器增益标定；不能推出诊断性能。
