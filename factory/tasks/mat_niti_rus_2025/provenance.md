# 来源记录

- 数据源：Zenodo record 14772432，"Datasets for manuscript \"Elastic constants of single-crystalline NiTi studied by resonant ultrasound spectroscopy\""，DOI `10.5281/zenodo.14772432`（https://doi.org/10.5281/zenodo.14772432）。
- 配套论文："Elastic constants of single-crystalline NiTi studied by resonant ultrasound spectroscopy"，Shape Memory and Superelasticity (2025)，DOI `10.1007/s40830-025-00534-z`。Zenodo related_identifier 为 `isSupplementTo` 该论文。
- 许可：CC-BY-4.0（数据与论文均为开放获取；由题源卡 OpenAlex 记录核对）。
- 绑定说明：题源卡记录 Zenodo related identifier isSupplementTo 10.1007/s40830-025-00534-z，数据集标题/作者（Sedlak, Bodnárová 等）与论文一致；`source_data/SHA256SUMS.txt` 列出 24 个原始文件，本地校验 24/24 通过。

## 公开数据如何映射到源文件

所有公开文件均原样复制自 `source_data/`，未做任何数值修改（仅重命名目录为 `public/data/`）：

| 阶段 | 公开文件 | 源文件 | 说明 |
|---|---|---|---|
| 1 | `data_Fig_3a_cooling.txt` | 同名 | 冷却支 C11(T) |
| 1 | `data_Fig_3b_c44_cooling.txt` | 同名 | 冷却支 c44(T) |
| 1 | `data_Fig_3b_cprime_cooling.txt` | 同名 | 冷却支 c′(T) |
| 1 | `data_Fig_4a_cooling.txt` | 同名 | 冷却支 c44/c′(T) |
| 2 | `data_Fig_3a_heating.txt` | 同名 | 加热支 C11(T) |
| 2 | `data_Fig_3b_c44_heating.txt` | 同名 | 加热支 c44(T) |
| 2 | `data_Fig_3b_cprime_heating.txt` | 同名 | 加热支 c′(T) |
| 2 | `data_Fig_4a_heating.txt` | 同名 | 加热支 c44/c′(T) |
| 2 | `data_Tab1.txt` | 同名 | Table 1（两行，含 ± 误差） |
| 2 | `data_Fig_3c_cooling.txt`、`data_Fig_3c_heating.txt` | 同名 | 未标注的 Fig 3c 两支 |
| 3 | `data_Fig_3d_cooling.txt`、`data_Fig_3d_heating.txt` | 同名 | 未标注的 Fig 3d 致密扫描两支 |
| 3 | `data_Fig_4b.txt` | 同名 | 未标注的 Fig 4b |

新增的 `README.md` / `README_stage2.md` / `README_stage3.md` 为本任务编写的字段与来源说明，不含数值推断或答案。

## 未公开（保留在源数据集但未放入任何阶段）的文件

- `data_Fig_2a_FSW/SSW.txt`、`data_Fig_2b_{FSW,SSW}{180,245,295}.txt`：Fig 2 的闭合参数曲线，数据源未定义变量/单位/FSW/SSW 含义。
- `data_Tab2.txt`：5 行 14 列整数表，含 `-` 占位，数据源未给列标签。

## 派生说明

- 阶段 1–3 的所有参考数值均由 `stages/*/public/data/` 的原始两列文件直接计算得到（排序、线性插值、极值、相对 RMS），无外部数据、无人工改写；复算脚本保存在上级目录 `evidence/analyze.py`，输出见 `evidence/run_output.txt`。
- 数据本身不含样品成分、取向、测量频率、温度扫描速率、误差条（除 Table 1）与相变潜热，任务描述与验收条件据此明确限制了可下结论的范围。
- 引用要求：使用数据须标注 Zenodo DOI 10.5281/zenodo.14772432 与论文 DOI 10.1007/s40830-025-00534-z，CC-BY-4.0。
