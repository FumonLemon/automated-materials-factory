# 数据说明 — 阶段 2

来源：Zenodo 19105804 `numerical_data.xlsx`（10.5281/zenodo.19105804），许可 CC-BY-4.0。

| 文件 | 原始 sheet | 行数 | 列 | 说明 |
|---|---|---|---|---|
| `crater_volume_vs_impacts.csv` | Fig.12(a), Fig.12(b), Fig.12 (c) | 90 | load_N, material, impacts, avg_volume_mm3, volume_dev_mm3, RC, RC_err | 600/400/200 N，bead/overlap/steel，10 个次数（1,10,100,500,1000,5000,10000,50000,100000,250000），avg_volume_mm3 单位 mm³；steel 只给 volume_dev_mm3，bead/overlap 只给 RC/RC_err |
| `crater_volume_fig9.csv` | Fig.9 | 60 | load_N, material, impacts, avg_volume_mm3, deviation_mm3 | overlap 与 bead 在 200/400/600 N 的同一组体积表（与 Fig.12 部分重复） |
| `crater_volume_replicates.csv` | Fig.6(a) | 8 | load_N, impacts, volume_mm3, deviation_mm3 | 600 N、10000 次，8 个重复坑体积 |

说明：
- 数值由原 xlsx 逐格复制，未取整、未插值。
- 每条件 1 个样品；每个平均坑体积由多少次压痕/测量得到，原数据未记录。
- 基体在 readme 中写 X12Cr13，在 Fig.10 sheet 中写 S355 steel，两者不一致；本表只以 `steel` 标注。
- Fig.9 与 Fig.12 有重叠块，二者不完全一致——请把它当作数据审计的一部分。
- 可见性：运行时阶段 2 同时可见 stages/1 与 stages/2 的 public；本目录只列阶段 2 新增文件。
