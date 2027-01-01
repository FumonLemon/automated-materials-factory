# 来源记录

- 数据：Zenodo record 18682255，*Reactive sputtering of luminescent YAG:Ce thin films by dual hollow cathode plasma-jet*（数据集，v1，2026-02-18 发布）
- DOI：https://doi.org/10.5281/zenodo.18682255；记录页：https://zenodo.org/records/18682255；concept DOI 10.5281/zenodo.18682254
- 许可：CC-BY-4.0（`zenodo_record.json`：`metadata.license.id = cc-by-4.0`；`access_right = open`）
- 论文：P. Písařík, Y. Maruyama, Y. Akabe, K. Hibino, M. Kohout, Z. Hubicka, K. Kato, M. Nakajima, N. Sarukura, M. Cadatal-Raduban, S. Ono, K. Yamanoi, J. Olejníček（等）, *Optical Materials* 2026, Article 117970，DOI 10.1016/j.optmat.2026.117970
- 绑定说明：Zenodo `related_identifiers` 为 `isSupplementTo` → 10.1016/j.optmat.2026.117970；数据标题、Readme 与论文标题一致；`source_card.md` 记录 binding 校验为 PASS。
- 本地文件：`source_data/` 下 8 个文件（7 CSV + Readme.txt，约 726 KB），`shasum -a 256 -c source_data/SHA256SUMS.txt` 全部 OK；与 Zenodo 记录列出的 8 个文件逐一对应（文件大小一致）。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py` 从 `source_data/` 真实派生，未改数值（仅将分号分隔/逗号小数改写为标准 CSV、按阶段拆分文件、把 Fig09 的宽表转成长表、把 Fig03 的 data/fit 两块改为 `series` 列长表；未平滑、未扣背底、未归一化、未四舍五入，除 Fig07 按源精度保留 1 位小数/0 位小数）：

| 公开文件 | 源文件 | 派生操作 |
| --- | --- | --- |
| `stages/1/public/data/pl_summary.csv` | `Fig07_PL+Thickness+Ce_concentration.csv` | 取 8 个样品行，重命名为 `sample,pl_summary_au,thickness_nm,ce_pct`，数值按源精度输出 |
| `stages/1/public/data/pl_spectra.csv` | `Fig08_PL_data.csv` | 丢弃表头两行单位/样品说明行，8 个样品列以 A–H 命名，1,696 行 × 8 列 |
| `stages/2/public/data/xrd.csv` | `Fig06_XRD-samples_ACFH.csv` | A/C/F/H 四列，剔除 `*RAS_DATA_END` 终止行；4,001 行 |
| `stages/2/public/data/transmittance.csv` | `Fig05_transmittance_A-H+quartz.csv` | 8 膜 + quartz 共 9 列，701 行 |
| `stages/3/public/data/cl_spectra.csv` | `Fig09_CL_data.csv` | 按源文件列结构（A 独立波长列、B 独立波长列、C–H 共用列 4 波长列）展开为 `sample,wavelength_nm,cl_intensity` 长表，8,024 行；B 的网格独立保留（856 点，301.702–798.953 nm） |
| `stages/3/public/data/libs_profile.csv` | `Fig03_LIBS_data+fit.csv` | data 8 行与 fit 601 行并为一表，加 `series` 列区分；609 行 |

每个阶段的 `public/data/data_contract.md` 说明字段、单位、来源与已知限制。

## 未纳入公开数据的部分及原因

- `Fig02_OES_data.csv`（23,433 点，200–1000 nm 单条等离子体发射谱）：无时间轴、无沉积条件标注、谱线未归属、与 8 个样品无对应关系，无法用于本题的样品归因；留在 `source_data/` 可追溯，任务中明确说明不使用。
- `Fig02`/`Fig03` 的原始分号格式与 `*RAS_DATA_END` 终止行：保持可追溯，公开为清洗后的 CSV，未改数值。
- 沉积工艺（功率、气压、Ar/O₂ 流量、靶基距、退火温度）、样品位置与厚度的对应标定过程、LIBS 定标细节、CL/PL 激发与收集条件：源数据集未给出，不编造。
- 重复测量、XPS/EPR 价态、TEM/SAED、Rietveld 相定量、循环/退火后数据：源数据集没有，不编造。

## 引用要求

报告需注明数据来源（Zenodo 18682255，DOI 10.5281/zenodo.18682255）、论文 DOI（10.1016/j.optmat.2026.117970）与 CC-BY-4.0 许可；不得把数据声称为本任务原创；不得把推断的峰归属、价态、样品位置对应写成数据表事实。
