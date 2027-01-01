# 数据说明 — 阶段 3

来源：Zenodo 19105804 `numerical_data.xlsx`（10.5281/zenodo.19105804），许可 CC-BY-4.0。

| 文件 | 原始 sheet | 行数 | 列 | 说明 |
|---|---|---|---|---|
| `crater_geometry_600N.csv` | Fig.10 | 30 | position, load_N, impacts, depth_um, depth_dev_um, radius_um | 600 N 下 overlap/bead/steel 的坑深与坑半径，10 个次数（1–250000），µm |
| `eds_profile.csv` | Fig.3(b) | 188 | position, distance_um, depth_from_surface_mm, Si_wt, Mo_wt, Cr_wt, Mn_wt, Fe_wt, Co_wt, Ni_wt, W_wt | overlap（n=50）与 bead（n=138）沿熔覆层的 EDS 成分剖面，wt% |
| `steel_shape_ivr.csv` | Fig.12 steel 块 | 30 | load_N, material, impacts, avg_volume_mm3, h_over_R, IVR, IVR_err | steel 在三载荷下的 h/R 与 IVR（坑体积重复自阶段 2，供对齐） |

说明：
- 数值由原 xlsx 逐格复制，未取整、未插值。
- `radius_um` 为坑半径（原列名 diameter/radius 依 Fig.10 表头；按 (π/2)R²h 与体积自检可确认其为半径）。
- `depth_from_surface_mm` 是原表记录的自表面深度，与 `distance_um` 不是简单 1000× 关系（沿斜线测量）。
- `h_over_R` 与 `IVR` 仅 steel 块有表；bead/overlap 无 h/R 与 IVR 列，可由 depth/radius 与体积自行计算。
- IVR（impact volume ratio）的具体定义见原论文；本数据只给数值与误差，不给公式。
- 可见性：运行时阶段 3 同时可见 stages/1、2、3 的 public；本目录只列阶段 3 新增文件。
