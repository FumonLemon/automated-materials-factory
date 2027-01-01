# 阶段 3 数据说明

来源：同上研究数据的 LF/DLF LC-MS/MS 分析报告工作簿 `source_data/Copy_of_AR_ARMLF20141015P_(for_LF).xlsx`（Sheet `Sample summary no links`），由原表有效样本行派生，浓度与溶血文本原样保留。

## 文件

`lf_dlf_samples.csv` — 598 行 × 8 列：

| 列 | 含义 |
| --- | --- |
| `subject_id` | 受试者研究编号（与阶段 1/2 一致） |
| `group` | `patient`（31 人）或 `volunteer`（31 人） |
| `day` | 相对采样日（0、1、3、7、14） |
| `hour` | 相对采样小时（0、1、2、4、6、8、24、72、168、336） |
| `timepoint` | 原表时间点标签（`D0 H0`…`D14 H336`） |
| `LF_ng_mL` | 本芴醇（lumefantrine）血浆浓度 ng/mL |
| `DLF_ng_mL` | 去丁基本芴醇（desbutyl-lumefantrine）血浆浓度 ng/mL；`<LLOQ` 为字符串 |
| `hemolysis` | 溶血评分：`No`、`H1`、`H2` |

## 说明

- 原工作簿报告范围（LLOQ–ULOQ）：LF 7.77–23000 ng/mL；DLF 0.808–884 ng/mL。
- D0 密集采样为 H0、H1、H2、H4、H6、H8（无 H3，与 ARM/DHA 表的 D0 时间点集合不同，连接时以 `timepoint`/`hour` 为准）；之后为 D1 H24、D3 H72、D7 H168、D14 H336。
- 原表时间点列位于 `Time point`（不同于 ARM 表的 `Time point` 与 `Study-ID`/`Patient-ID` 列名差异）；已有 CSV 已统一列名。
- 部分受试者缺少个别时间点（每人 6–10 点不等）。
- 有一名受试者的 DLF 全部时间点均为 `<LLOQ`；按 `<LLOQ`=0 计算时其 DLF AUC 为 0，几何均值应只对 >0 值取对数平均并把该受试者单列说明（会影响 DLF 指标的分母）。
- 数据为公开研究数据，仅用于方法学/统计练习，不构成个体临床建议。
