# 阶段 3 数据说明

- `uvvis_dose_10ppm.csv`：从 `METH_TERT_MB_1_AND_10_DOSE.csv` 的 16 对 Wavelength/Abs 列解析（去掉文件头仪器元数据块）。原始标签形如 `MB 10PPM SDS EQUALS CMC PIMS 1 MG TERT 15`，已拆为 polymer（meth/tert）、dose_mg（1/10）、time_min（15/30/45/60/75/90/105）。
  - 覆盖不均：10 mg 组 Meth 只有 15/30 min，Tert 有 15/30/45 min；1 mg Meth 只有 15/30/45/60 min，1 mg Tert 有 15–105 min（7 点）。
  - 该 CSV 内部**没有对照**；10 ppm 对照取自阶段 1 的 10 ppm 表（A664−A800 = 1.7994）。
  - 含 PIM 样品 A800：1 mg 为 0.26–0.37，10 mg 为 0.75–1.62（散射显著）。
- `derived_metrics_dose_10ppm.csv`：每条 series 在 664 nm 与 800 nm 的吸收及差值（无去除率列）。
- 同阶段 1 限制：无重复、无溶液体积/稀释倍数/校准曲线，不能换算 qe。
