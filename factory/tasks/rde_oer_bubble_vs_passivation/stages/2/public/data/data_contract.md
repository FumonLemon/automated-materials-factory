# 阶段 2 数据说明

来源：`Fig.2.xlsx` 的汇总 sheet `Fig.2B`、`Fig.2C`、`Fig.2E`、`Fig.2F`、`Fig.2H`、`Fig,2I`、`Fig,2K`、`Fig.2L`（注意源文件中后两张的 sheet 名用逗号 `Fig,2K`/`Fig,2I`）。由 `evidence/architect_datasets.py` 合并为一个长表，数值未改动（仅保留 4 位小数）。

## `dissolution_metrics.csv`

12 行 = 4 个条件块 × 3 个基底：

| 列 | 含义 |
| --- | --- |
| `block` | 条件块编号 1–4 |
| `chrono_panel` | 与第 1 阶段计时电位 panel 的配对（块 1→Fig.2A，2→Fig.2D，3→Fig.2G，4→Fig.2J） |
| `dissolved_ir_panel` / `sicpms_panel` | 源 sheet 名（`Dissolved Ir / %` 与 `SICPMS/Sgal`） |
| `substrate` | GC / Au / Ti |
| `dissolved_ir_pct` | 源列 `Dissolved Ir / %` 的数值（%） |
| `sicpms_over_sgal` | 源列 `SICPMS/Sgal` 的数值（比值） |

**配对是推断**：数据文件没有写明 B/C 与 A 同属一个条件，只能按论文图号顺序分组（A/B/C、D/E/F、G/H/I、J/K/L）推测；四组之间的实际测量条件（电解液、电流密度、载量、时长等）仍**未公开**。第 2 阶段的任务只应依赖 `block` 内的配对关系，并在报告中说明该配对为图号顺序推断。

**指标定义**：数据集未给出 `Dissolved Ir / %` 的测量方式或分母，也未给出 `SICPMS/Sgal` 的含义（SICPMS 应为扫描 ICP-MS 信号，Sgal 的分母/单位未知）。两者只能作为**组内跨基底的相对比较量**，不得自行补定义、不得把 `SICPMS/Sgal` 直接当作溶解量或腐蚀速率。

**样本量**：每个 (block, 基底) 只有 1 个数值，无误差条、无重复实验记录；跨 12 行做相关只能作描述性统计，不得声称统计显著或因果。
