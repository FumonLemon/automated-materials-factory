# 阶段 2 数据说明

`survival_dss.csv` 由同一数据集之 `angio-immune-clusters.xlsx` 的 `Survival` 工作表派生：保留簇标签非空的行，剔除了 `DSS.time.cr` 为非数值（`#N/A`）的 98 行，得到 9,691 行；仅重命名列并去掉序号列。数值未改写。派生脚本见 `build_public_data.py`（仓库根目录）。

规模：9,691 行 × 6 列；32 个癌种；`patient_barcode` 唯一；簇标签为 1/2/3。

## 列

| 列 | 含义 |
| --- | --- |
| `patient_barcode` | TCGA 参与者条形码（可与阶段 1 的 `thorsson_patient_table.csv` 按此列连接） |
| `aliquot_barcode` | TCGA aliquot 条形码（与阶段 3 `cluster_all_samples.csv` 同格式） |
| `cancer_type` | 癌种代码 |
| `dss_time_days` | 疾病特异生存时间（天），源列 `DSS.time.cr`；名称带 `.cr` 后缀，表示作者已做竞争风险处理（本任务不做竞争风险建模） |
| `dss_event` | 疾病特异死亡事件：`1`=事件，`0`=删失（源列 `DSS_cr`） |
| `angio_immune_cluster` | 泛癌 angio-immune 簇标签：`1`、`2`、`3` |

## 使用注意

- 源表有 98 行 `DSS.time.cr` 为 `#N/A`（时间不可解析），已剔除；因此 `Survival` 工作表原始 9,789 行中可用 9,691 行。不得把 `#N/A` 当作 0 或当作事件。
- 本表与阶段 1 的 10,167 行不是同一批患者：按 `patient_barcode` 连接后仍有生存表患者不在阶段 1 中（免疫亚型未知）；按免疫亚型分析只能使用匹配人群，并须显式说明排除人数。
- `dss_event` 是疾病特异死亡指示，不是总生存；表中**没有**总生存、复发时间、分期、治疗、ICB 治疗/响应数据。
- 5 年（1,825 天）KM 估计在随访尾部样本少时不稳定，须同时报告中位随访时间与在险人数；5 年死亡比例有两种口径（KM 估算 vs 粗比例），报告中须说明使用哪一种。
- 数据只有 TCGA 公开条形码、癌种代码、分类标签与时间/事件列，无个人身份信息。
