# 阶段 1：浓度序列与选择性坍塌

## 目标

用公开的初始速率表与 H2O 条件下的 O2view 原始轨迹，回答一个可证伪的问题：**去掉羧基（COOMe 对照）后催化剂是否失活？COOH 相对 COOMe 的优势是否随浓度下降？**

## 数据

`stages/1/public/data/`：

- `table1_initial_rates.csv`：Table 1 的 `c(WOC) [µM]` 与两种催化剂的 `initial rate [nmol s⁻¹]`（0–25 µM；COOMe 的 25 µM 单元格为空，是原始数据缺失，不是 0）。
- `o2view_COOMe_H2O_S3.csv`：COOMe 在 H2O 中 5–45 nmol 的 O2view 时间序列（`nmol,time_s,oxygen_counts`）。
- `o2view_COOH_pH7_H2O_S4.csv`：COOH 在 pH 7 H2O 中 20–50 nmol 的轨迹。
- `o2view_blank_H2O.csv`：空白轨迹（对照漂移）。
- `o2view_metadata.csv`：每条轨迹的 sheet 名、采样间隔、`calibration_factor`、gain、日期、`qy_liquid_label`。
- `data/README.md`：字段与单位说明（见同目录）。

## 要交付的分析

1. **数据审计**：列出缺失（Table 1 COOMe 25 µM、S3 止于 45 nmol）、每条轨迹的 `calibration_factor`（不是全组统一）、采样间隔（各轨迹均为 0.2 s；blank sheet 的仪器头错位把 `sample_time_s` 记成 5，需用时间列实测步长核对）、以及 `oxygen_counts` 是仪器原始计数而非 µM。
2. **Table 1 量化**：逐行算 COOH/COOMe 比值、各自 rate/c，对 c>0 的点做 OLS 与过原点拟合，报告斜率/截距/R²，并指出 COOMe 的 rate/c 从 0.09 升到 0.31 而 COOH 基本恒定。
3. **O2view 指标定义（可复算）**：**统一采用标准定义**（与验收数值一致）：baseline = 0–40 s 均值/σ；onset = 首次 > baseline + 5σ；burst = 30–125 s 起点、20 s 窗内最大正 OLS 斜率（起点步长 5 s）；rise = 60–140 s OLS；tail = 200–340 s OLS；归一 burst = burst × `calibration_factor`。另选其他定义只能作敏感性分析，报告仍须以标准定义为主并写明参数。
4. **与 blank 对照**：明确哪些浓度（尤其 5–15 nmol）没有可靠 onset、其负斜率与 blank 漂移同量级，不能当产氧。
5. **两种证据的对照**：在 nmol = 2 × µM 的匹配点上比较 Table 1 比值与 O2view 归一 burst 比值（nmol = c[µM] × V[mL]，故该匹配相当于假定 2 mL 反应池体积；源数据未给体积，须在报告中注明为分析约定并讨论其敏感性），说明趋势一致但不能混算绝对值。
6. **指标依赖**：比较初始 burst 与峰值幅度（peak − baseline）、tail 斜率，指出排序是否一致；对 COOMe 的晚发/长尾给出描述。
7. **可证伪判据**：给出 2 条以上能推翻“羧酸中继是唯一/主要路径”或其竞争解释（非中继/聚集）的观测判据，供后续阶段检验。

阶段 1 结束时应明确写出：哪些结论已由数据确立，哪些还只是竞争假设。
