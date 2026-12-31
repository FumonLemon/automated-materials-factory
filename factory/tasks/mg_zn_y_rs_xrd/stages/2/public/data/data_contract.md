# 阶段 2 数据说明

两个 CSV 由 Zenodo 12720516 的 Table 2 与 Table 4 派生：原文件以 ASCII `?` 代替 `±`，这里拆为均值与 sd 两列；Table 2 中 `?m` 是 `µm` 的损坏编码，还原为 `ED_nonDRX_um`；DRX 的 `*` 脚注标记从数值中剥离，记入 `notes` 列。数值未改动。派生脚本见 `evidence/architect_datasets.py`。

## `microstructure.csv`

每行一个挤压后条件（6 行）：
- `DRX_pct` / `DRX_sd`：再结晶（动态再结晶）面积分率（%）
- `ED_nonDRX_um` / `ED_nonDRX_sd`：非 DRX 晶粒的等效直径（µm）
- `notes`：RSEx 的 DRX 在原表中带未解释的 `*` 脚注，其余为空

注意铸态路线 `ED_nonDRX_sd` 约为均值的 60%，且 n 未公开。

## `corrosion_rates.csv`

- `condition`：挤压后条件
- `vcor_mm_per_a` / `vcor_sd`：SBF（模拟体液）中的腐蚀速率（mm/a）；原表列名 `vcor [mm?a-1]` 中的 `?` 为损坏的 `·`

注意：SBF 成分、浸泡时长、测量方法（失重/极化）与重复数均未公开。
