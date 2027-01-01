# 阶段 2 数据说明

来源：Zenodo record 14439034（CC-BY-4.0）的 `data_dichalkogenidy/` 下四个目录：`DLS/`（77 个文件）、`XRD/`（7 个 CSV，5,983 点/样品）、`Raman/`（7 个 CSV，3,433 点/谱）、`Elektrochemie/*/EIS_*.csv`（21 个文件）。四个公开 CSV 由 `evidence/architect_datasets.py` 派生：DLS 与 EIS 为逐行取值（四舍五入到 3–6 位小数），XRD 与 Raman 只截取窗口（未改数值）。阶段 1 的 `lsv_metrics.csv` 及 `data_contract.md` 仍在工作区。

## `dls_replicates.csv`（70 行 = 7 样品 × 10 次重复）

| 列 | 含义 |
| --- | --- |
| `sample` | 样品目录名（`Bulk`、`2A`、`2B`、`3A`、`3B`、`4A`、`4B`） |
| `repetition` | 系列文件里的重复序号 1–10 |
| `polydispersity_pct` | `Polydispersity (%)` |
| `hydrodynamic_diameter_nm` | `Hydrodynamic diameter (nm)` |

取自各样品目录下的系列汇总文件（`DLS/<样品>/<前缀>_3500.csv` 或 `Bulk.csv` 等），只保留 `Status = Succeeded` 的行。DLS 是强度加权、背散射、25 °C、石英池、系列测量模式；测量名含 `MetOH`（甲醇）字样，但 A/B 两个系列的溶剂/配比标签**不在数据文件内**。没有 TEM/AFM 粒径统计，DLS 受团聚影响。

## `xrd_windows.csv`（5,446 行 = 7 样品 × 778 点）

| 列 | 含义 |
| --- | --- |
| `sample` | 由文件名 `MoS2_<样品>.csv` 归一化（`MoS2_bulk` → `Bulk`） |
| `two_theta_deg` | 2θ（°） |
| `intensity_counts` | 强度（源表头为 `[intensity]`，未给出单位/归一化方式） |

只含 10–20°（(002)）与 38–41°（(100)）两个窗口，步长约 0.0167°。**未做峰拟合、未扣背底、未归一化**；FWHM 需自己定义并写清算法（例如窗口内峰值一半以上的最宽/最窄 2θ 差）。完整 10–80° 数据在源 `XRD/` 目录，不随题包公开。每个样品只有一条初始态谱线，没有循环后 XRD。

## `raman_window.csv`（1,309 行 = 7 样品 × 187 点）

| 列 | 含义 |
| --- | --- |
| `sample` | 由文件名 `*.CSV` 归一化 |
| `shift_cm-1` | 拉曼位移（cm⁻¹） |
| `intensity_counts` | 强度（counts） |

只含 350–530 cm⁻¹（E2g ~382、A1g ~407、衬底峰 ~519–521）。源文件以**逗号作小数点**（如 `3,8205e+02`），派生时已替换为小数点、未改数值。采样步长约 1 cm⁻¹：峰位只能落在离散采样点上，可能多个样品报出完全相同的峰位数字——这是分辨率极限，不能说“完全一样”。A1g 窗口 395–420 cm⁻¹ 会包含 E2g 的高波数尾部，取最大值时须说明窗口定义。没有峰拟合、没有循环后 Raman。

## `eis_curves.csv`（802 行，21 个文件）

| 列 | 含义 |
| --- | --- |
| `ph` | `acid` / `neutral` / `basic` |
| `sample` | 归一化样品名 |
| `condition` | 源文件首行的施加电位标签（酸 `..._V=-0.75`、中 `..._V=-1.35_neutral`、碱 `..._V=-1.45_basic`，部分带 `_41freq` 或 `[1]` 后缀） |
| `freq_Hz` | `freq / Hz` |
| `neg_phase_deg` | `neg. Phase / °` |
| `Idc_uA` | `Idc / uA` |
| `Z_Ohm` | `Z / Ohm` |
| `Zprime_Ohm` | `Z' / Ohm` |
| `neg_Zpp_Ohm` | `-Z'' / Ohm`（表中给的即 −Z''） |
| `Cs_F` | `Cs / F` |

注意：三 pH 的施加电位不同，**不能跨 pH 直接比较绝对值**；中性与酸每个文件 41 点、最低频率 5 Hz；碱性文件只有 32–35 点，且最低频率不统一（Bulk 0.12 Hz，其他 0.29–0.44 Hz），尽管标签写 `41freq`——碱性低频读数不确定性更大。最高频点（酸/中性 50 kHz、碱 200 kHz）的 Z' ≈8–22 Ω 可作串联电阻 Ru 的粗略代理；5 Hz 的 Z' 是极化/电荷转移电阻，不能当 Ru。同一 pH 内各样品 Idc 相差明显，且 EIS 的 Idc 与同样品 LSV 电流不匹配（例：酸 2A 在 −0.75 V 的 EIS Idc=−2546 µA，而其 LSV |i_max| 仅 1476 µA），说明 EIS 与 LSV 不是同一电极状态；没有等效电路拟合、没有面积归一。

## 派生脚本中未做的事

无平滑、无插值、无峰拟合、无单位换算。DLS 的 PDI/直径原始精度保留（四舍五入到 3 位小数）；XRD/Raman 只按角度/波数截窗。
