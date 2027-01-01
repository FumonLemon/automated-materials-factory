# 阶段 1 数据说明：`amd_oct_baseline.csv`

来源：Fu 等（2021）Ophthalmology Retina 论文公开数据集（Dryad 10.5061/dryad.573n5tb5d / Zenodo 4509402，CC0-1.0）的 `dataframe.csv`（4,630 行 × 21 列）。

## 本文件如何得到

- 仅取每只眼的**首次访视**（按每眼 `time` 升序排序后的第 1 行），共 926 行。
- 原始 `dataframe.csv` 无访视序号列（原始 README/R 脚本引用的 `inj_num` 列在发布数据中缺失），因此本文件新增最后一列 `visit`（= 1）。
- 所有原始单元格值未作任何修改；原始文件第一列无名行号保留。

## 列说明

| 列 | 说明 |
| --- | --- |
| （首列，无名） | 原始行号 |
| `anonid` | 匿名 UUID（每眼一个） |
| `agegroup` | 年龄组：50-59 / 60-69 / 70-79 / 80 years and above |
| `ethnicity` | 自报种族：caucasian / asian / afrocaribbean / Other / unknown |
| `eye` | 右眼 Right / 左眼 Left |
| `gender` | Male / Female |
| `time` | 相对基线（首次访视）的天数（非日历日期）；基线访视不保证全为 0 |
| `va` | ETDRS 视力字母数（0–95，越高越好） |
| `va_change` | 源数据自带列；经核对等于**文件相邻两行的差**（含跨眼行），不是眼内相邻访视差；首访非 0。仅作原列保留，不可当作访视变化 |
| `vol_irf` | 视网膜内液体积（mm³） |
| `vol_rpe` | 视网膜色素上皮（RPE）结构体积（mm³，不是液体） |
| `vol_srf` | 视网膜下液体积（mm³） |
| `vol_ped` | 色素上皮脱离体积（mm³） |
| `vol_shrm` | 视网膜下高反射物质体积（mm³） |
| `vol_intrarethyperreflect` | 视网膜内高反射病灶体积（mm³；源 README 未定义，按变量名描述） |
| `vol_*_change` | 源数据自带列；同样等于文件相邻两行的差（跨眼），首访非 0；不可当作眼内访视变化，需用 `vol_*` 按 `anonid` 自行相减 |

## 注意

- 数据为去标识公开科研数据：只有匿名 UUID、年龄组、性别、眼别、自报种族、相对天数与量化指标；无姓名、病历号、日期、影像。
- 体积高度右偏、跨多个数量级；比较/建模时考虑 Spearman 或对数变换。
- 仅用于方法学/统计分析，不构成个体诊疗建议。
