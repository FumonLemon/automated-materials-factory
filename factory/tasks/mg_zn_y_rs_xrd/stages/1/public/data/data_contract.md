# 阶段 1 数据说明

所有 CSV 由 Zenodo 12720516 的 Table 1、Table 3、Table 5 派生；仅重命名列、把原文件中损坏的 `?`（上游对 `±` 的 ASCII 替换）恢复为独立 sd 列、把 Table 1 的 latin-1 度符号 `0xF8` 写为 `°`，数值本身未改动。派生脚本见 `evidence/architect_datasets.py`。

## `processing_map.csv`

| 列 | 含义 |
| --- | --- |
| `before_extrusion` | 挤压前状态标签（I、IT4、IT6、RS、RSHP、RSHPT4、RSHPT6） |
| `solidification_processing` | 凝固/加工路线（Casting 或 Rapid solidification / + hot press 350 °C） |
| `heat_treatment` | 热处理制度（`-` 表示无；540 °C/72h 与 350 °C/12h） |
| `after_extrusion` | 挤压后标签（IEx、IT4Ex、IT6Ex、`-`、RSEx、RST4Ex、RST6Ex）；RS 无挤压后样品 |

注意：`RSEx/RST4Ex/RST6Ex` 的快速凝固路线都先经过 350 °C 热压，再挤压。热压保温时间、挤压温度与挤压比、SBF 成分/浸泡时长/标准/试样几何、各条件的试样数 n 均未在源数据集中公开，报告中应按“未公开”处理，不得假设或编造。

## `mechanical_properties.csv`

每行一个挤压后条件（6 行）：
- `condition`：IEx、IT4Ex、IT6Ex、RSEx、RST4Ex、RST6Ex
- `route`：IM（Ingot metallurgy 铸造）或 RS（Rapid solidification）
- `CYS_MPa` / `CYS_sd`：压缩屈服强度（MPa）
- `UCS_MPa` / `UCS_sd`：压缩极限强度（MPa）
- `TYS_MPa` / `TYS_sd`：拉伸屈服强度（MPa）
- `UTS_MPa` / `UTS_sd`：拉伸极限强度（MPa）
- `A_pct` / `A_sd`：延伸率（%）

`sd` 来自原始表的 mean ± SD 记法；每个条件背后的试样数 n 未公开。

## `mechanical_ratios.csv`

每行一个条件，列为原 Table 5 的 UCS/CYS、UTS/TYS、CYS/TYS、HcT、Hcc、n（均无 SD）。前三个可由 `mechanical_properties.csv` 的均值复算；HcT、Hcc、n 在原数据集中没有任何定义，报告中应说明其含义不明、不得臆测。注意：这里的列名 `n` 是原表未定义符号（数值约 0.018–0.089，属硬化指数类量），**不是试样数**；试样数在报告中建议写作 N，以免混淆。

注意：阶段 1 尚未提供显微组织、腐蚀或 XRD 数据；不要假造这些列。
