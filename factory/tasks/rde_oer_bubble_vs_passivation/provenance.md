# 来源记录

- 数据：Zenodo record 16792846，*Raw data for the paper "Disentangling the Pitfalls of Rotating Disk Electrode-Based OER Stability Assessment: Bubble Blockage or Substrate Passivation?"*
- DOI：https://doi.org/10.5281/zenodo.16792846；记录页：https://zenodo.org/records/16792846
- 许可：CC-BY-4.0（Zenodo `metadata.license.id = cc-by-4.0`，`source_data/zenodo_record.json` 复核）；SHA-256 已按 `source_data/SHA256SUMS.txt` 校验通过。
- 论文：Bornet, A., Moreno-García, P., Dutta, A., Kong, Y., Liechti, M., Vesztergom, S., Arenz, M., & Broekmann, P. (2024). *Disentangling the Pitfalls of Rotating Disk Electrode-Based OER Stability Assessment: Bubble Blockage or Substrate Passivation?*. ACS Catalysis, 14(23), 17331–17346. DOI: https://doi.org/10.1021/acscatal.4c05447
- 绑定说明：Zenodo `related_identifiers` 为 `isSupplementTo` → 10.1021/acscatal.4c05447；数据集描述写明是论文的 raw measurement data，目录按正文/SI 图号组织。
- 背景信息（不在数据文件内）：论文摘要说明其采用 inverted RDE（倒置旋转圆盘电极，利用浮力去除气泡滞留）配合在线气相色谱，结论是 RDE 与 MEA 的稳定性差异主要来自易腐蚀基底而非气泡累积；Zenodo 关键词含 "inverted rotating disk electrode"。公开 CSV 中的 `iRDE` 标签只说明是该几何，具体装置条件未记录。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py` 从 `source_data/` 的 xlsx 派生，**未改动数值**（仅去空白列、合并、四舍五入到 4–5 位小数显示、按秒/分钟分箱）：

| 公开文件 | 源文件 / sheet | 派生操作 |
| --- | --- | --- |
| `stages/1/public/data/chrono_summary.csv` | `Fig.2.xlsx` `Fig.2A/D/G/J` | 解析 3 个列块（Au/GC/Ti）的 `t / s`、`E(RHE) / V`，逐块计算统计量 |
| `stages/1/public/data/chrono_envelope_1s.csv` | 同上 | 按 `floor(t)` 分 1 s 箱，输出 n / 均值 / 最小 / 最大 |
| `stages/2/public/data/dissolution_metrics.csv` | `Fig.2.xlsx` `Fig.2B/C/E/F/H/Fig,2I/Fig,2K/Fig.2L` | 按图号顺序配对为 block 1–4，合并长表 |
| `stages/3/public/data/cycle_initial_potential.csv` | `Fig.3.xlsx` `Fig.3C`、`Fig.3D` | 展开 RDE/iRDE 两块 × 6 循环 |
| `stages/3/public/data/eds_oxygen.csv` | `Fig.5.xlsx` `Fig.5F` | 展开 catalyst-free / catalyst-coated 两组，长表 |
| `stages/3/public/data/raman_gd.csv` | `Fig.5.xlsx` `Fig.5G` | 同上；第三列单位误标保留为 `error_reported` |
| `stages/3/public/data/longterm_trace_envelope.csv` | `Fig.7.xlsx` `Fig.7F` | h→s，ECDIrOx 用 60 s 箱、IrOxNP 用 1 s 箱，输出 n / 均值 / 最小 / 最大 |
| `stages/3/public/data/catalyst_comparison.csv` | `Fig.7.xlsx` `Fig.7G`、`Fig.7H` | 合并 NP/ECD 的 SICPMS 与寿命 |

## 未纳入公开数据的部分及原因

- `Fig.4.xlsx`、`Fig.7.xlsx` 的 `Fig.7F` 原始 719,836 行（仅公开分箱包络）：以在线 GC 的 FE(O2)/CO/CO2 时间序列为主，与“气泡 vs 基底钝化”判别无直接关系，且体量过大。
- `Fig.3.xlsx` 的 `Fig.3A`、`Fig.3B`（j–t 与 E–t）：与 `Fig.3C/3D` 的循环初始电位证据重复，未纳入。
- `Fig.S3/S4/S7/S8/S11/S12/S13/S14.xlsx`：补充图原始数据，本任务未使用。
- 任何实验条件/元数据：源数据集中不存在（README 仅一行 DOI），故不公开、不编造。

## 引用要求

报告需注明数据来源（Zenodo 16792846）、论文 DOI 与 CC-BY-4.0 许可；不得把数据声称为本任务原创；不得把推断的配对/样品归属写成数据表事实。
