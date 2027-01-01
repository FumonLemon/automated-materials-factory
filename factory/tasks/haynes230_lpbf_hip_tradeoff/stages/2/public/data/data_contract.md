# 阶段 2 数据说明

新增文件：`curves/SA_RT.csv`、`curves/HIP1160+SA_RT.csv`、`curves/HIP1200+SA_RT.csv`，均为 Zenodo 16795794 `tensile tests data/` 中 `Fig 14_HT-*_RT.csv` 的字节级副本（由 `evidence/architect_datasets.py` 复制并做 SHA256 校验；仅去掉文件名前缀 `HT-`）。未改数值、未平滑、未截断。

## 格式

- 编码 latin-1；分号 `;` 分隔；小数点用逗号 `,`。
- 第 1 行列名，第 2 行单位；第 3 行起为数据。
- 列：`Test time` [s]、`Standard force` [N]、`Standard travel` [mm]、`Stress` [MPa]、最后一列 `Strain` 或 `Deflection shifted` [%]。
- 源文件 `Fig 14 notes.csv` 定义：`Stress` 由力按初始截面积重算；`Strain` 由引伸计位移按初始标距重算。最后一个列名在 HIP1160 文件为 `Strain`、在 SA 与 HIP1200 文件为 `Deflection shifted`，两者列内容都是应变 [%]（同一变量，仅表头拼写不同）。
- 行结构：加载—峰值—颈缩/卸载后的完整试验记录，最后一行为试验结束时读数；不同文件行数不同（约 2.2–2.5 万行/条）。

## 曲线特征（不要悄悄丢弃）

- 首行应力/应变不一定为 0（存在预载/零点偏移，约 24–48 MPa 或 0 起始），弹性段拟合须说明所用区间与偏置处理。
- 原始曲线拟合的表观弹性模量为 130–190 GPa（因预载/柔度/拟合区间而偏低），不应当作材料真实弹性模量；强度与延伸与 Table 5 一致。
- 应力在 UTS 后下降（颈缩）至试验终点，最大应变即引伸计测得的总塑性变形，与 Table 5 `Elongation` 对应。
- 数据集无应变速率、试样标距/截面积、引伸计标定与试验机柔度信息；不编造。
