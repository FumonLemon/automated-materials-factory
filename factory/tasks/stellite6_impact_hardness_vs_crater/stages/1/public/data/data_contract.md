# 数据说明 — 阶段 1

来源：Zenodo 19105804 `numerical_data.xlsx`（10.5281/zenodo.19105804），许可 CC-BY-4.0。

| 文件 | 原始 sheet | 行数 | 列 | 说明 |
|---|---|---|---|---|
| `hardness_layer_profile.csv` | Fig.5 | 35 | distance_mm, hardness_hv1 | 沿 y 轴的维氏硬度剖面（readme：沿 y 轴、对应 Fig.3(a) 残余压痕位置；表面/截面横向，**非层深**），HV1，距离 0.5–17.5 mm |
| `hardness_bead_overlap.csv` | Fig.8 | 26 | location, position, bead_hv1, overlap_hv1 | x-y 平面两个位置（A、B），每个位置 13 个 point 的 bead 与 overlap 配对 HV1 |

说明：
- 数值由原 xlsx 逐格复制（双精度），未取整、未插值。
- Fig.8 的 A/B 是同一样品上的两个位置；bead 与 overlap 在每个 position 上成对测量。
- 本阶段没有坑体积、载荷、次数、基体硬度或成分数据；也没有冲击试验条件（冲头、速度/落高、表面制备、温度）。
- 可见性：运行时本阶段可见 stages/1 的 public；后续阶段按 stages/1..n 累积挂载（各阶段目录只列本阶段新增文件）。
