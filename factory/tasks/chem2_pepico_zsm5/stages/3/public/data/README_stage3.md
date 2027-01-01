# 阶段 3 新增数据说明（stages/3/public/data/）

所有 CSV 均为 Zenodo record 15535335 的原始文件原样副本（未修改数值）。
来源：Babayan, Redekop, Kokkonen, Olsbye, Huttula, Urpelainen, *J. Synchrotron Rad.* 31 (2024),
DOI 10.1107/S1600577524004405；数据 DOI 10.5281/zenodo.15535335；许可 CC-BY-4.0。

## 其余 CIY-PES 通道（与 m/z XX 离子符合的光电子谱）

| 文件 | 列 | 有效行 | 能量范围（eV） | 备注 |
| --- | --- | ---: | --- | --- |
| `CIY_PES_mq106+105+91.csv` | `el_energy_mq106`, `el_mq105+106+91C7H8_91*0.5_C8H10*1_Big0` | 76 | 6.997–17.136 | 与 m/z 105+106+91 合并符合的谱；第二列名为原始导出标签，保留原样 |
| `CIY_PES_mq92.csv` | `el_energy_mq92`, `el_mq92` | 76 | 6.997–17.136 | a.u. |
| `CIY_PES_mq78.csv` | `el_energy_mq78`, `el_mq78` | 76 | 6.997–17.136 | a.u.，最大值为 1.00 |
| `CIY_PES_mq120.csv` | `el_energy_mq120`, `el_mq120` | 76 | 6.997–17.136 | a.u. |
| `CIY_PES_mq42.csv` | `el_energy_mq42`, `el_mq42` | 76 | 6.997–17.136 | a.u. |
| `CIY_PES_mq44.csv` | `el_energy`, `el_mq44` | 131 | 8.166–17.136 | **低能端 8.106–6.997 eV 为 20 行空值**；x 列名与其它文件不一致 |
| `CIY_PES_mq32.csv` | `el_energy_mq32`, `el_mq32` | 151 | 6.997–17.136 | a.u.，最大值为 1.00 |
| `CIY_PES_mq28.csv` | `el_energy_mq28`, `el_mq28` | 151 | 6.997–17.136 | a.u. |
| `CIY_PES_mq26+27+28.csv` | `el_energy_mq26+27+28`, `el_mq26+27+28` | 151 | 6.997–17.136 | a.u.，最大值为 1.00 |
| `CIY_PES_mq18.csv` | `el_energy_mq18`, `el_mq18` | 151 | 6.997–17.136 | a.u.，最大值为 1.00 |
| `CIY_PES_mq15+16.csv` | `el_energy_mq15+16`, `el_mq15+16` | 151 | 6.997–17.136 | a.u.，最大值为 1.00 |

注意：各通道文件分别归一，且采样点数不同（76 / 151 / 131），y 为任意单位（a.u.），不能跨文件直接比较绝对强度或计算“产率比”。

## TOF_ms.csv

三通道 TOF 谱（对应论文 Fig. S1）。

- 分号分隔；表头 `TOF (ns);True_coincidence,Random_triggers,Electron_triggers`（第二行起三通道以逗号分隔）。
- 4,688 个有效数据行，TOF 1514–24949 ns，步长 5 ns。
- 文件**没有** m/z 列；如需 m/z 归属，须说明借用了 `TOF_ArDME20.csv` 的 `mq` 列做标定这一假设。

## PEPICO_TOF.csv

离子 TOF 谱（对应论文 Fig. 2）。前两行表头（第一行为仪器导出标签），有效数据 586 点，TOF 1514–24914 ns，强度 max≈0.045。

## PEPICO_map.csv

2D PEPICO map（对应论文 Fig. 2）。首行为 500 个列标签 `matrix[][0..499]`，第二行为扫描轴（2000→21000，步长约 38.08），其后为 50 条 500 点谱。**扫描轴的物理含义（TOF 或电子能量）在原数据包中未标注**；使用前请核查实际行数/列数并只作定性引用。
