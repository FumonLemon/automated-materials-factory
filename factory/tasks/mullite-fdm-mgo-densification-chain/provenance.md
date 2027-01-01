# Provenance — mullite-fdm-mgo-densification-chain

## 论文 / 数据集

- 论文标题：Effect of MgO sintering additive on mullite structures manufactured by fused
  deposition modeling (FDM) technology
- 论文 DOI：10.1016/j.jeurceramsoc.2021.06.012（Journal of the European Ceramic Society 41(13), 2021）
- 数据集：Zenodo record 5903077，DOI `10.5281/zenodo.5903077`（concept DOI `10.5281/zenodo.5903076`）
- 作者（Zenodo creators）：Sarraf, Fateme; Abbatinali, Edoardo; Gorjan, Lovro; Sebastian, Tutu;
  Colombo, Paolo; Churakov, Sergey V.; Clemens, Frank
- 发布日期：2021-06-11（数据集创建 2022-02-03）
- 许可：CC-BY-4.0（`access_right: open`）；资助：SNSF 200021_184691（SuperShape）
- 绑定说明：Zenodo `related_identifiers` 为 `isSourceOf` 10.1016/j.jeurceramsoc.2021.06.012；
  数据集标题与作者与论文一致 → 绑定 PASS

## 原始文件（保存在 `../../source_data/`，未修改）

| 文件 | 用途 | 原始字节 |
|---|---|---:|
| `Table 1.csv` | 配方 | 178 |
| `Table 2.csv` | 粉末性质 | 309 |
| `Fig01.csv` | 激光衍射 PSD（两个独立块：MgO / UF5，各 117 通道，各合计 100.00 vol%） | 3841 |
| `Fig03.csv` | 毛细管挤出压力-时间（3 块） | 67363 |
| `Fig04.csv` | 90 °C 旋转黏度（3 块，含冗余 log10 列） | 3798 |
| `Fig06.csv` | 丝径收缩（1600 °C / 5 h / 空气） | 51 |
| `Fig09_b.csv` | 打印条坯/烧结 质量-尺寸-体积-密度 | 4990 |
| `Fig10.csv` | 四点弯曲强度（4 块） | 872 |
| `README.txt` | 各图/表定义与测量条件 | 1229 |
| `zenodo_record.json` | 元数据（许可、绑定、作者） | 8731 |

`SHA256SUMS.txt` 10/10 文件校验通过（`evidence/analyze.py` 第 0 节）。

## 派生（公开数据的构造方式）

派生脚本：`evidence/architect_datasets.py`（只读 `source_data/`，只写
`task_candidate/stages/*/public/data/`）。**没有改任何数值**，只做块拆分、定宽转长表、
列名英文化与 latin-1 → UTF-8 转码。逐文件对应：

| 公开文件 | 阶段 | 派生自 | 变换 |
|---|---|---|---|
| `feedstock_formulation.csv` | 1 | `Table 1.csv` | 列名改为 snake_case；3 行原样 |
| `powder_properties.csv` | 1 | `Table 2.csv` | 7 行转长表（`property, uf5_gamma_al2o3, mgo`）；数值原样 |
| `viscosity_curves.csv` | 1 | `Fig04.csv` | 3 块（起始列 0/9/17）拆为长表 70 行；仅保留 temperature、shear_rate、viscosity 三列，**丢弃**冗余 log10 列（与原始值差 ≤2e-3） |
| `extrusion_pressure.csv` | 1 | `Fig03.csv` | 3 块（起始列 0/4/8）拆为长表 2640 行 |
| `filament_shrinkage.csv` | 2 | `Fig06.csv` | 2 行转 3 行（feedstock × shrinkage/error） |
| `printed_bar_density.csv` | 2 | `Fig09_b.csv` | 每个样品的 green（列 3–9）与 sintered（列 12–18）分别成行，共 114 行；保留编号以支持配对与缺行检查。**原样保留源表的重复行**：F1_V 的烧结行 6–10 与 1–5 完全相同（源表即如此，未修改） |
| `flexural_strength.csv` | 3 | `Fig10.csv` | 4 块（列 0/3/6/9）拆为长表 55 行 |
| `psd_volume.csv` | 3 | `Fig01.csv` | 2 块（列 0/4）拆为长表 234 行；保留通道下边界与体积 % |

阶段递进（新增真实数据、且新增信息可改变下一步判断）：
- 阶段 1：配方 + 粉末性质 + 流变 + 挤出（判断打印过程是否被改造 → 留下黏度/压力张力）。
- 阶段 2：+ 丝径收缩 + 打印条密度/收缩（判断致密化与质量损失分离、发现打印态各向异性）。
- 阶段 3：+ 四点弯曲强度 + 原始 PSD（检验可靠性推论、密度残差、并与 Table 2 审计）。

## 未放入公开数据的内容与理由

- `zenodo_record.json`、`SHA256SUMS.txt`、`README.txt` 原文未复制进 `stages/*/public/`：
  元数据含论文标题/结论摘要（原描述直接给出了"H 与 V 无显著差异"和"闭孔"结论），
  放入会泄露答案。测量条件已逐条改写进各阶段 `goal.md` 的数据表（温度、挤出速度、
  烧结制度、四点弯曲等）。
- 未使用任何外部数据、外部文献数值。

## 复算与校验

- `evidence/analyze.py` → `evidence/run_output.txt`：全量分析（含 SHA256、Welch、Weibull、PSD）。
- `evidence/verify_public.py`：**仅读公开 CSV** 复算并断言阶段 1–3 关键数值（ALL OK）。
- `evidence/verify_extra.py`：绿色/烧结方向 Welch 检验、ρs/ρg、密度自洽（0.25 %）、PSD 偏差百分比（OK）。
- `evidence/ledger`：`evidence_ledger.md` 为分析阶段账本（含数值与限制）。
- 结构校验：`python3 ../../bin/factory validate-task task_candidate` → PASS。
