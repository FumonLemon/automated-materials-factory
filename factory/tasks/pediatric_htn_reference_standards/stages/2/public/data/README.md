# 阶段 2 数据说明

来源同阶段 1：Zenodo 6875087 `Dataset` 表按列子集派生，897 行，单元格值原样保留。

## 文件

`hypertension_children_stage2.csv` — 897 行 × 30 列 = 阶段 1 的 12 列 + 以下 18 列：

| 列 | 含义 |
| --- | --- |
| `sysbp` / `diabp` | 源数据提供的派生血压：第 2、3 次读数的均值（mmHg） |
| `SysPerc_US` / `DiaPerc_US` | 美国参考标准的收缩压 / 舒张压百分位（源表值；含字符串 `#NULL!` 表示缺失） |
| `BP_US` | 美国参考标准的血压分类（1–4 有序类别） |
| `SysPerc_GE` / `DiaPerc_GE` | 德国（GE）参考标准的收缩压 / 舒张压百分位 |
| `BP_GE` | 德国（GE）参考标准的血压分类（1–4） |
| `SysPerc90_Global` / `SysPerc95_Global` / `SysPerc99_Global` | Global 参考标准的收缩压 90/95/99 百分位 |
| `DiaPerc90_Global` / `DiaPerc95_Global` / `DiaPerc99_Global` | Global 参考标准的舒张压 90/95/99 百分位 |
| `BP_Global` | Global 参考标准的血压分类（1–4） |
| `BP_KB` | KaziBantu 本地参考标准的血压分类（1–4） |
| `Hypertension_US` | 美国参考标准高血压二分类（1 = 是，0 = 否） |
| `Hypertension_KB` | KaziBantu 参考标准高血压二分类（1 = 是，0 = 否） |

## 说明

- `BP_*` 的 1–4 编码在源 Codebook 中未逐级给出文字定义；可结合二分类标志与分类取值自行核对「高血压」对应哪一级。
- `#NULL!` 是源表中真实存在的缺失字符串（不是 0），计算百分位统计时须按缺失处理；分类列本身无缺失。
- 源表的 Global 百分位列在部分个体上取接近 99/100 的值，按源数据原样使用。
- 本地参考 KaziBantu（`BP_KB`）不是「金标准」，只是研究中的本地参考。
- 仅用于方法学/统计练习，不构成个体临床建议。
