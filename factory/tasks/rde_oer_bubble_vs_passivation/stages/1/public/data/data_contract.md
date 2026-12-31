# 阶段 1 数据说明

来源：Zenodo record 16792846（DOI 10.5281/zenodo.16792846，CC-BY-4.0）中的 `Fig.2.xlsx`，sheet `Fig.2A`、`Fig.2D`、`Fig.2G`、`Fig.2J`。两个 CSV 由 `evidence/architect_datasets.py` 从原始 xlsx 派生，数值未改动（仅按 1 s 分箱汇总）。

## 原始结构

`Fig.2A/D/G/J` 每张表是计时电位（恒电流电解，`t / s` 与 `E(RHE) / V`）时间序列，横向并排三列块，块首标签为 `Au`、`GC`、`Ti`（基底/电极材料）。三列块长度不同；空白单元格已在该列解析时忽略。四张表对应四组测量条件（panel A/D/G/J），但**条件本身（电解液、电流密度、Ir 载量、时间上限、是否 iR 补偿等）未写入数据集**，README 只有一行 DOI；不得从文件名或数值推断条件，应在报告中标注“未公开”。

已知原始数据特征（保留，不要悄悄丢弃）：

- 采样间隔中位数 0.1 s；`Fig.2G` 的 Ti 段有若干约 10 s 的空档；`Fig.2J` 的 Au 段首个时间戳为 0.143 s。
- `Fig.2D` 的 Au 段含 189 个负电位读数（t ≈ 1592.8–1617.1 s，最小 −16.4226 V）与 1 个 9.3833 V 的瞬时高点（t = 1617.92 s，采样 0.1 s），其后电位回到约 2.1 V 并保持到结束（t = 8510 s）。这两处都在汇总表里以 `n_points_below_0V`、`E_min_V`、`E_max_V` 体现。
- `Fig.2G` 的 Ti 段起始电位即为 2.113 V，`Fig.2J` 的 Ti 段起始 2.094 V，而其它条件 Ti 起始约 1.26–1.39 V。

## `chrono_summary.csv`

每行一个 (panel, 基底)，共 12 行。由**全分辨率**原始序列计算：

| 列 | 含义 |
| --- | --- |
| `panel` | 源图 panel 名（Fig.2A/D/G/J） |
| `substrate` | Au / GC / Ti |
| `n_points` | 该块有效 (t, E) 点数 |
| `t_end_s` | 最后一个时间戳（s） |
| `E_start_V` / `E_min_V` / `E_end_V` / `E_max_V` | 起始、最小、终止、最大电位（V vs RHE） |
| `E_last100_mean_V` | 末 100 个采样点的电位均值（V） |
| `dt_median_s` | 时间戳差分中位数（s） |
| `frac_points_above_3V` | E > 3.0 V 的点数占比（保留 4 位小数；占比很小时会舍入为 0.0000，判断是否存在高点请用 `E_max_V`） |
| `t_first_above_2_6V_s` / `t_first_above_3V_s` | 首次超过 2.6 / 3.0 V 的时间（s）；从未超过则为空 |
| `t_last_below_2_6V_s` | 最后一次 E < 2.6 V 的时间（s）；用于判断是否回到低电位区 |
| `n_points_below_0V` | E < 0 的点数 |

## `chrono_envelope_1s.csv`

同一批数据按 1 s 分箱（`t_s = floor(t)`）的包络，便于在保留瞬时尖峰的前提下浏览/绘图：

| 列 | 含义 |
| --- | --- |
| `panel`, `substrate` | 同上 |
| `t_s` | 该 1 s 箱的起始整数秒 |
| `n` | 箱内原始采样点数（采样约 0.1 s 时通常为 10；有空档时更少） |
| `E_mean_V` | 箱内原始读数均值 |
| `E_min_V` / `E_max_V` | 箱内原始读数的最小/最大（**单点读数**，非拟合） |

注意：`E_max_V` 可能是单个 0.1 s 采样点；`t_s` 是箱起点而非峰值时刻。需要精确峰值时刻/持续时间时，用 `n` 与 `chrono_summary.csv`、必要时回看原始 `Fig.2.xlsx`（不随题包公开，但推导脚本保留）。
