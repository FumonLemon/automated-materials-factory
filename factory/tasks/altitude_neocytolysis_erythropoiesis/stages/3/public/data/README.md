# 阶段 3 数据说明

来源同阶段 1：Zenodo 5832507（CC-BY-4.0）的 `data` 表，仅保留 95 行 `AVG` 汇总行，未修改单元格值。

## 文件

`JFJ_stage3.csv` — 95 行 × 20 列：在阶段 2 的 12 列基础上追加：

| 列 | 含义 | 单位 |
| --- | --- | --- |
| `GSH` | 还原型谷胱甘肽 | µmol/g Hb |
| `GSSG` | 氧化型谷胱甘肽 | µmol/g Hb |
| `GSH_TOT` | 总谷胱甘肽（GSH + GSSG） | µmol/g Hb |
| `MBBR_f` | 膜流动性/脂质序相关荧光指标 | AU |
| `EMA_f` | 伊红马来酰亚胺膜蛋白荧光指标 | AU |
| `FS` | 前向散射 | AU |
| `Sphericity` | 球形度 | 无量纲（指数） |
| `water` | 红细胞内水含量（由湿重/干重计算） | % |

## 缺失与口径

- `GSH`/`GSSG`/`GSH_TOT` 与 `Hb` 一样只在 `pre12` 与 `pre15.5` 有基线值。
- `Sphericity` 在 `pre14`/`pre15.5` 与 `SL52` 缺失。
- `water` 在 `pre15.5` 缺失。
- `GSH/GSSG` 比值为派生量，需按受试者×采样日由 `GSH`、`GSSG` 计算后再汇总。
- 渗透/变形类衍生指标（`O_hyper`、`O_min`、`Area` 等）无 pre 基线，本阶段未纳入；`JFJ_osmoscan` 曲线表未随本阶段开放。
- `day2` 列在全部 `pre*` 行为固定因子 `d-60`，与 `studyday` 的 pre12–pre15.5 不一致，不能用于时间映射；时间一律以 `studyday` 为准。
- `MBBR_f`/`EMA_f`/`FS` 为仪器通道的归一化读数（AU），不能换算为绝对物理量；`FS` 未注明是否 normalized to control。

## 说明

- 数据为公开研究数据，仅用于方法学/统计练习，不构成个体临床建议。
