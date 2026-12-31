# 阶段 2 数据说明

来源：Zenodo record 12634526（DOI 10.5281/zenodo.12634526，CC-BY-4.0）主工作簿 `UiO-66 - PFAS [Batch, Trace, Kinetics, Isotherms].xlsx` 的 `Trace pristine vs OS` 与 `Kinetics UiO 48h` 表，以及 `pfas_identity.csv`（化学常识表，不是数据集原始字段）。阶段 1 的 `batch_removal.csv` 仍在工作区。

## `trace_removal.csv`

4 个母体 × pristine/OS × 11 种 PFAS = 88 行。来源为源表 `Trace pristine vs OS` 汇总值。

| 列 | 含义 |
| --- | --- |
| `material`, `parent`, `coating` | 同阶段 1 约定 |
| `pfas` | PFNA、PFOA、PFHpA、PFHxA、PFPeA、PFBA、PFPA、PFOS、PFHxS、ADONA、GenX |
| `removal_fraction` | 痕量混合批式去除率，0–1 小数 |
| `sd_fraction` | 源表对应 SD 行，0–1 小数 |

实验规模（据源表与工作簿标注）：10 mg 吸附剂 / 10 mL，每材料每 PFAS 3 个重复（Sample ID `T3-1a…`）+ 3 个空白对照。源汇总表有一个文本单元格 `19. 8%`（UiO-66-NO2-OS 的 PFHxS），按 0.198 解析；这是源表格式笔误，不是数值修改。原始 `Trace UiO-66-X` / `Trace UiO-66-X-OS` 表含 qe/Kd 及 PFPA 负值/空白对照 >1 的异常，本阶段未公开原始表，只用汇总表；不得把汇总值当成热力学常数。pH、离子强度、接触时间未记录。

## `pfas_identity.csv`

11 种 PFAS 的头基类别与全氟碳链长（碳数）。这是化学命名常识，**不是**数据集里记录的字段；链长指全氟碳链上的碳数，GenX/ADONA 为醚羧酸，链长近似用于排序参考。链长相关性检验只对羧酸 **PFBA(C4)、PFPeA(C5)、PFHxA(C6)、PFHpA(C7)、PFOA(C8)、PFNA(C9)** 这 6 个点进行；PFPA 为全氟丙酸（C3），不纳入该回归。

## `kinetics_timeseries.csv`

4 材料（UiO-66-H、UiO-66-(F)4、UiO-66-H-OS、UiO-66-(F)4-OS）× 11 个时间点（0 为过滤母液 stock，3/6/9/12/15/20/30/60/1440/2880 min）× 3 PFAS = 132 行。

| 列 | 含义 |
| --- | --- |
| `material` | 源表 sample info 文本归纳的材料名（派生列，源表没有材料字段） |
| `parent`, `coating` | 派生列 |
| `pfas` | PFOA / PFOS / GenX |
| `time_min` | 时间（min）；0 行是 filtered stock（t=0） |
| `initial_conc_ug_L` | 该材料该 PFAS 的过滤母液实际浓度（µg/L） |
| `actual_conc_ug_L` | 该时间点实测实际浓度（µg/L） |
| `removal_fraction` | 源表 `Percentage removal (%)` 列，源值为 0–1 小数；t=0 行写 0 |

重要：每个材料/PFAS 的初始浓度不同（如 PFOA：H 与 H-OS 为 123.7，F4 为 273.1，F4-OS 为 172.2 µg/L；GenX：89.31 / 70.89 / 444.9 µg/L）。无重复行、无独立重复实验；跨材料比较速率时必须先说明 C0 混杂。pH/离子强度/搅拌未记录。

## `kinetics_psor2.csv`

源表末尾直接给出的 pseudo-second-order 线性化 R²（仅 PFOA、PFOS；源表注明 GenX 未拟合出合理结果，故无 GenX 行）。本表是源表数值的转写，不是本任务重算；R² 高不等于机理成立，也不能当速率常数比较。
