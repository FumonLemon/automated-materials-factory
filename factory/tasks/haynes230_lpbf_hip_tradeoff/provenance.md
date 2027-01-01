# 来源记录

- 数据：Zenodo record 16795794，*Data for "A comprehensive study of the influence of post-processing on the microstructure evolution and high-temperature performance of Haynes 230 superalloy manufactured by laser-powder bed fusion"*
- DOI：https://doi.org/10.5281/zenodo.16795794；记录页：https://zenodo.org/records/16795794
- 许可：CC-BY-4.0（`source_data/zenodo_record.json` 中 `metadata.license.id = cc-by-4.0`；`source_data/SHA256SUMS.txt` 列 11 个文件：6 条拉伸曲线、Table 5、3 个说明/notes 文件与数据集 README）。
- 论文：Bartošák, M., Mára, V., Šulák, I., Pelikán, L., Galčíková, E., Slaný, M., Chlup, Z., Gálíková, M., Beránek, L. 等 (2025). *A comprehensive study of the influence of post-processing on the microstructure evolution and high-temperature performance of Haynes 230 superalloy manufactured by laser-powder bed fusion*. Journal of Materials Research and Technology. DOI: https://doi.org/10.1016/j.jmrt.2025.10.094
- 绑定说明：Zenodo `related_identifiers` 为 `isSupplementTo` → 10.1016/j.jmrt.2025.10.094；数据集标题与论文一致，作者 Bartošák 等与论文作者一致；数据采集 2024–2025，发布日期 2025-10-14。原始文件解压在 `source_data/tensile tests data/` 与 `source_data/README - Data and Analysis.txt`。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py` 从 `source_data/` 真实派生/复制，未改数值：

| 公开文件 | 源文件 | 操作 |
| --- | --- | --- |
| `stages/1/public/data/table5_summary.csv` | `source_data/tensile tests data/Table_5.csv` | 解析 latin-1、分号分隔的 6 行汇总；条件名统一为 `HT-HIP…`；HV1/标准差仅保留在室温行（源表如此）；未做换算 |
| `stages/1/public/data/originals/Table_5.csv` | 同名 | 字节级复制（SHA256 校验） |
| `stages/1/public/data/originals/README - Data description.txt` | 同名 | 字节级复制 |
| `stages/1/public/data/originals/Fig 14 notes.csv` | 同名 | 字节级复制 |
| `stages/1/public/data/originals/README - Data and Analysis.txt` | `source_data/README - Data and Analysis.txt` | 字节级复制 |
| `stages/2/public/data/curves/SA_RT.csv` | `Fig 14_HT-SA_RT.csv` | 字节级复制，仅改文件名（去掉 `HT-` 前缀） |
| `stages/2/public/data/curves/HIP1160+SA_RT.csv` | `Fig 14_HT-HIP1160+SA_RT.csv` | 字节级复制，仅改文件名 |
| `stages/2/public/data/curves/HIP1200+SA_RT.csv` | `Fig 14_HT-HIP1200+SA_RT.csv` | 字节级复制，仅改文件名 |
| `stages/3/public/data/curves/SA_850C.csv` | `Fig 14_HT-SA_850C.csv` | 字节级复制，仅改文件名 |
| `stages/3/public/data/curves/HIP1160+SA_850C.csv` | `Fig 14_HT-HIP1160+SA_850C.csv` | 字节级复制，仅改文件名 |
| `stages/3/public/data/curves/HIP1200+SA_850C.csv` | `Fig 14_HT-HIP1200+SA_850C.csv` | 字节级复制，仅改文件名 |

每个阶段附 `data_contract.md` 说明字段、来源与已知限制。

## 未纳入公开数据的部分及原因

- 论文正文的显微组织结果（EBSD、SEM、XRD、TEM、孔隙/裂纹、再结晶、碳化物、纳米孪晶）不在 Zenodo 数据集中；未公开、不编造。
- 无 as-built（打印态）或 HIP-only（不含 SA）拉伸数据；无重复试样；无应变速率、试样标距/截面积、引伸计标定与试验机柔度记录；均未编造。
- 850 °C 以外的其他温度点、循环/蠕变数据：数据集没有；未编造。

## 引用要求

报告需注明数据来源（Zenodo 16795794）、论文 DOI（10.1016/j.jmrt.2025.10.094）与 CC-BY-4.0 许可；不得把数据声称为本任务原创；不得把推断的机制写成数据表事实。
