# 阶段 1 数据说明

来源：Zenodo record 16795794（DOI 10.5281/zenodo.16795794，CC-BY-4.0）中 `tensile tests data/` 与根目录 `README - Data and Analysis.txt`。全部为真实数据：`originals/` 是源文件的字节级副本（未改数值），`table5_summary.csv` 由 `evidence/architect_datasets.py` 从 `originals/Table_5.csv` 解析生成。

## `table5_summary.csv` 列

| 列 | 含义 |
| --- | --- |
| `condition` | 后处理：`HT-SA`（仅固溶退火）、`HT-HIP1160+SA`（HIP 1160 °C + 固溶）、`HT-HIP1200+SA`（HIP 1200 °C + 固溶） |
| `temperature` | 拉伸试验温度：`RT`（源表写 22 °C）或 `850C`（850 °C） |
| `HV1` / `HV1_sd` | 维氏硬度（HV1，最大载荷 9.81 N）平均值与标准差；源表只在 RT 行给出，室温测量，850 °C 行为空 |
| `YS_MPa` | 屈服强度，源表称“由加载曲线确定”，单位 MPa |
| `UTS_MPa` | 抗拉强度，单位 MPa |
| `elongation_pct` | 引伸计测得的总塑性应变（总延伸率），单位 % |
| `source_file` | 源文件名 `Table_5.csv` |

## 原始文件（`originals/`）

- `Table_5.csv`：源文件为 latin-1 编码、分号分隔，含 `±` 字符；条件名在源文件中写作 `HT-SA`、`HTHIP1160+SA`、`HTHIP1200+SA`（派生表统一为 `HT-HIP...`）。
- `README - Data description.txt`、`README - Data and Analysis.txt`、`Fig 14 notes.csv`：数据集说明与列定义。

## 已知限制（不要悄悄丢弃）

- 每个 (处理, 温度) 只有 **1 个拉伸试样**（n=1）；只有 HV1 给出标准差（±6 / ±9 / ±7 HV1），不能对拉伸数值做统计显著性/误差棒推断。
- 数据集不含显微组织（EBSD/SEM/XRD）、不含 as-built 或 HIP-only（无 SA）条件、不含孔隙率/裂纹密度测量；论文正文中的组织机制描述不在本数据内。
- 拉伸曲线源文件名为 `Fig 14_*.csv`，共 6 条；阶段 1 只公开汇总表，曲线在阶段 2（RT）与阶段 3（850 °C）释放。
- 数据不含应变速率、试样几何尺寸（标距/截面积）的独立说明；应力已由源数据作者按初始截面积重算。
