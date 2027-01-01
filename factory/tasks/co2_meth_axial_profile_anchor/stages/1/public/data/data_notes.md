# 数据说明（阶段 1）

## 来源

- Zenodo record 17358086（DOI 10.5281/zenodo.17358086），CC-BY-4.0。
- 配套论文：Küchen, G. & Turek, T. (2026), *Measuring Spatiotemporal Concentration and
  Temperature Profiles in a Tubular Fixed-Bed Reactor for CO2 Methanation*, ChemCatChem,
  DOI 10.1002/cctc.202501636。
- 本目录的 CSV 是原始 `Exp1_Steady_State.txt` 的逐值转写（制表符→逗号，无取整、无插值、无平滑）。

## 文件

`Exp1_Steady_State.csv` — 23 行 × 7 列，单次稳态轴向剖面。

| 列 | 含义 | 单位 |
| --- | --- | --- |
| `z` | 轴向位置，无量纲，0 = 入口侧测点，1 = 出口侧测点 | — |
| `y_H2`, `y_CO2`, `y_CH4`, `y_CO`, `y_N2` | 气相摩尔分数（质谱分析） | — |
| `T` | 同一测点的床层温度 | K |

测点沿 z 非等距（0–0.29 段步长约 0.03，其后约 0.06）。每一行是一次单独测点的读数，
不是连续记录；行内未给出误差棒。

注意：文件只给出 H2/CO2/CH4/CO/N2 五个气相摩尔分数，**没有 y_H2O 列**；数据集也没有说明
水是否冷凝/脱除（干基或湿基口径未记录）。五个测得分数之和 ∑y 由做题者自行从 CSV 计算。

## 该次实验的标称条件

`Exp1`：入口温度设定值 593 K，流量 5.1 L/h，催化剂 Ni–Al2O3，气相分析质谱
（来源：Zenodo record 17358086 的 `metadata.description` 中实验列表表；原始 txt 内不含这些列）。

## 数据包未包含的量

进料配比（只能从剖面 z = 0 的读数反推）、催化剂装量、粒径、床层长度、床层直径、孔隙率、
床层空隙率、单点/单次扫描耗时、压力与压降、热损失标定、**催化剂预处理/还原历史与
time-on-stream**、四次实验是否为同一装填/活化状态。这些量只在论文正文中给出。
归档内没有独立的 README。
