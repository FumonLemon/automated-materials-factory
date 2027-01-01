# 阶段 1 数据说明

数据来源：Zenodo record 14772432，论文 "Elastic constants of single-crystalline NiTi studied by resonant ultrasound spectroscopy"（DOI 10.1007/s40830-025-00534-z）。许可 CC-BY-4.0。原文件未修改，直接复制。

格式：每个 `.txt` 为两列空白分隔的数值；按数据源 readme，第一列是 x 轴、第二列是 y 轴。数据源未写单位；按论文上下文，以下文件第一列为温度（K）、第二列为弹性常数（GPa）。

| 文件 | 内容 | 行数 | 温度范围 |
|---|---|---:|---|
| `data_Fig_3a_cooling.txt` | 冷却支 C11(T) | 38 | 162.02 – 295.58 K |
| `data_Fig_3b_c44_cooling.txt` | 冷却支 c44(T) | 38 | 162.02 – 295.58 K |
| `data_Fig_3b_cprime_cooling.txt` | 冷却支 c′ = (C11−C12)/2 (T) | 38 | 162.02 – 295.58 K |
| `data_Fig_4a_cooling.txt` | 冷却支各向异性比 c44/c′ (T) | 38 | 162.02 – 295.58 K |

注意：文件内没有不确定度列，也没有样品成分、取向、测量频率或温度扫描速率信息；数据源 readme 仅说明文件对应论文图号。阶段 1 不提供加热支、Table 1 与其余图的数据。
