# 阶段 2 — 烧结：致密化发生在哪一步？各向异性是打印态就有的吗？

## 新增公开数据（阶段 1 文件仍可用）

| 文件 | 行数 | 列 / 单位 | 来源 |
|---|---:|---|---|
| `data/filament_shrinkage.csv` | 3 | `feedstock`, `diameter_shrinkage_pct`（%）, `error_pct`（%）——d = 1.75 mm 丝材，1600 °C / 5 h / 空气 | 论文 Fig06 |
| `data/printed_bar_density.csv` | 114 | 长表：`group`（F1/FM1）, `orientation`（H/V）, `sample_no`, `state`（green/sintered）, `mass_g`（g）, `width_mm`, `height_mm`, `length_mm`（mm）, `volume_cm3`（cm³）, `density_g_cm3`（g/cm³） | 论文 Fig09_b |

注意：本阶段**没有** FM05（0.5 wt%）的密度/强度数据；`printed_bar_density.csv` 中
绿色（打印态）与烧结后行数可能不相等，编号也不一定齐全；同一组内还可能有逐字段完全相同的重复行，请自行核对。

## 本阶段要回答

1. 按 (group, orientation, state) 分组，报告密度均值 ± 样本标准差（n−1）与 n。明确标出
   绿色与烧结行数不匹配的组，并说明这对配对比较的影响。
2. 计算每个组/每对样品的：致密化比 ρ_sintered / ρ_green、质量损失 %、
   体积收缩 % = (V_g − V_s)/V_g、以及按样品编号配对后的 x/y/z 三向线收缩 %（长度、宽度、高度）。
   **MgO 改变了哪些量、哪些量几乎不变？** 用这个对比判断致密化与聚合物脱除（脱脂）的先后关系。
3. 方向效应：在同一 group 内比较 H 与 V 的绿色密度、烧结密度、高度方向收缩，给出 Welch t 统计量与
   自由度。**各向异性在打印态（绿色）是否已经存在？** 它对"MgO 消除了方向效应"的解释意味着什么？
4. 自洽性检查：逐行核对 `density_g_cm3` 是否等于 `mass_g / volume_cm3` 以及
   `volume_cm3` 与三向尺寸是否自洽（给出最大相对偏差），报告任何可疑行。
5. 与阶段 1 衔接：把打印条的长度方向收缩与 `filament_shrinkage.csv` 的丝径收缩并列比较；
   说明它们是不是同一种测量，以及 0.5 wt% 这一步的收缩数据说明了什么（以及不能说明什么）。
6. 综合：MgO 的主效应落在打印态还是烧结态？用阶段 1 的结论说明这两阶段合起来还剩下
   哪个未解释的问题。

## 交付

写 `report_stage2.md`：表格 + 可复算数值 + n + 定义（尤其是收缩与致密化比的计算式）+
一行"数据不能支撑"的内容（例如不得声称具体物相）。
