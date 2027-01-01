# 阶段 3 数据说明

新增文件：`curves/SA_850C.csv`、`curves/HIP1160+SA_850C.csv`、`curves/HIP1200+SA_850C.csv`，均为 Zenodo 16795794 `tensile tests data/` 中 `Fig 14_HT-*_850C.csv` 的字节级副本（由 `evidence/architect_datasets.py` 复制并做 SHA256 校验；仅去掉文件名前缀 `HT-`）。未改数值、未平滑、未截断。

## 格式

- 与阶段 2 曲线相同：latin-1、分号 `;` 分隔、小数逗号 `,`、首两行为列名与单位；列同上（`Test time` [s]、`Standard force` [N]、`Standard travel` [mm]、`Stress` [MPa]、末列 `Strain` 或 `Deflection shifted` [%]）。
- 850 °C 三个文件的末列名：`SA_850C.csv` 与 `HIP1200+SA_850C.csv` 为 `Deflection shifted`，`HIP1160+SA_850C.csv` 为 `Strain`；列内容均为应变 [%]。
- 行数约 3.9–4.4 万行/条（比室温曲线更长，因为总延伸更大且数据采集时间更长）。

## 曲线特征（不要悄悄丢弃）

- 850 °C 曲线在很小应变处即达到峰值应力（<2.2 %），随后应力随应变持续下降直至试验终点（最大应变 61.8–66.4 %），无室温式颈缩软化特征（终点应力仍约 60–64 MPa）。
- 起始行应力/应变为 0 或极小值；850 °C 下表观弹性模量拟合更低且离散（约 130–190 GPa），不应当作真实模量。
- 数据集无高温试验的应变速率、炉温均匀性、氧化/夹持柔度、引伸计标定信息；每个条件仍只有 1 个试样（n=1）。
- 850 °C `Elongation` 为引伸计测得的总塑性应变，与曲线最大应变一致（差 ≤0.1 %）。
