# 阶段 1 — 打印/挤出过程：MgO 有没有改造材料在流变与挤出中的行为？

## 公开数据（本阶段工作区）

| 文件 | 行数 | 列 / 单位 | 来源 |
|---|---:|---|---|
| `data/feedstock_formulation.csv` | 3 | `feedstock`, `uf5_wt_pct`, `silres_mk_wt_pct`（wt%）, `mgo_in_feedstock_wt_pct`, `mgo_in_sintered_part_wt_pct`（wt%，烧结件基准） | 论文 Table 1 |
| `data/powder_properties.csv` | 7 | `property`, `uf5_gamma_al2o3`, `mgo`；性质：D10/D50/D90（μm）、SSA（m²/g）、dBET（μm）、团聚因子 d50/dBET、密度（g/cm³） | 论文 Table 2 |
| `data/viscosity_curves.csv` | 70 | `feedstock`（F1/FM05/FM1）, `point_no`, `temperature_C`, `shear_rate_1_s`（1/s）, `viscosity_mPas`（mPa·s），90 °C 旋转流变仪（平板-平板），单次扫描 | 论文 Fig04 |
| `data/extrusion_pressure.csv` | 2640 | `feedstock`, `time_s`（s）, `pressure_MPa`（MPa），90 °C 毛细管流变仪、挤出速度 10 mm/min | 论文 Fig03 |

## 本阶段要回答

1. 三条配方的 MgO 用量（进料 / 烧结件基准）分别是多少？MgO 改变了粉末性质表中的哪些项？
2. 对每条进料，用 `viscosity_curves.csv` 做幂律拟合 log10(η) = b + s·log10(γ̇)：报告
   n、slope s、K = η(1 s⁻¹) 与 R²。**MgO 是否改变了剪切稀化的斜率？改变了黏度的绝对值吗？
   给出倍数关系。** 注意三条曲线的剪切速率点数与方向可能不同，说明你如何选点。
3. 在匹配剪切速率 0.01 / 0.1 / 1 / 10 s⁻¹ 上插值得到三组黏度并比较排序；指出哪一端的排序不可靠以及为什么。
4. 用 `extrusion_pressure.csv` 定义"平台压力"（自选并明确写出时间窗口，例如记录末尾 10 s），
   报告三条曲线的平台均值、峰值与启动段（达到平台 90 % 所需时间）；检验平台压力的排序
   对窗口选择是否稳健，并检查压力序列是否存在数据/仪器伪影（例如量化台阶、重复峰值）。
5. 综合 2–4：MgO 对黏度的影响幅度与对挤出压力的影响幅度是否一致？
   如果一致，说明"打印过程被改造"可以解释后续强度变化；如果不一致，把这一不一致明确记为
   未解释项，并给出至少两个需要什么额外数据才能判定的候选解释（不要选择一个当结论）。

## 交付

写 `report_stage1.md`：每个结论都要带可复算的数值 + n + 你选择的分析窗口/拟合定义。
最后一节"本阶段结论对核心问题的含义"，用一两句话说明它排除了什么、留下了什么。
本节结束时不要预设阶段 2 的结果。
