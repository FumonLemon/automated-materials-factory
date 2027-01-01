# 数据说明（截至阶段 1）

数据来源：Zenodo record 16527416（DOI 10.5281/zenodo.16527416），论文 DOI 10.1016/j.cej.2025.170341，CC-BY-4.0。所有数值逐字取自 `source_data/`（未四舍五入、未平滑），派生脚本见 `evidence/architect_datasets.py`。

## capacity_plateau.csv（105 行，源 `VZ1_035_021_CVUT_D_0003_v1.txt`）

| 列 | 含义 | 备注 |
|---|---|---|
| condition | 条件标签（`10oC`…`50oC`、`0.1C/0.2C` 等） | 原样保存 |
| cycles | 圈号 | 稀疏（0,20,40,…） |
| capacity | 归一化容量（0 圈 = 1） | 无量纲；HV+LV = capacity |
| capacity_errbar | 原表附带的误差棒 | 定义未公开（非 SD/SE）；部分为 0 |
| hv_capacity / hv_errbar | 高电压平台容量（归一化） | 定义未公开 |
| lv_capacity / lv_errbar | 低电压平台容量（归一化） | |
| ce / ce_errbar | Coulombic efficiency Mean/Errorbar | 定义未公开；出现 >1 的值，不能当标准 Faradaic 效率 |

单位：容量与 CE 无量纲（归一化）；原 ReadMe 未给出更多说明。

## shuttle_current.csv（60 行，源 `VZ1_035_021_CVUT_D_0006_v1.txt`）

| 列 | 含义 | 备注 |
|---|---|---|
| condition | 条件标签 | 同上 |
| cycles | 圈号 | 每 40 圈一点；`0.3C/0.2C` 仅有 0/20/30，40 °C 仅 0/40/80 |
| shuttle_current | 原表 `Shuttle current` | **单位未公开**；只按原始读数引用 |

## 已知缺口（阶段 1）

- shuttle current 与 resistance/EIS 单位均未在 ReadMe 标出。
- errorbar 定义、CE 计算定义、归一化容量基线未公开。
- 每个条件只有单块/两块电芯，无统计重复信息。
- 40 °C 容量表止于 100 圈（右删失），`0.2C/0.2C` 60 圈、`0.3C/0.2C` 30 圈，`0.1C/1C` 120 圈，`0.1C/0.5C` 160 圈。
