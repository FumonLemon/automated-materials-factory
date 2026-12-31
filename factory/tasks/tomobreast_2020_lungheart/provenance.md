# 来源与派生说明（provenance）

## 论文与数据

- 论文：Vinh-Hung V, Gorobets O, Adriaenssens N, Van Parijs H, Storme G, Verellen D, Nguyen NP, Magne N, De Ridder M. *Lung-Heart Outcomes and Mortality through the 2020 COVID-19 Pandemic in a Prospective Cohort of Breast Cancer Radiotherapy Patients*. Cancers. 2022;14(24):6241. DOI: 10.3390/cancers14246241
- 数据：Zenodo record 5919956，DOI 10.5281/zenodo.5919956，发布 2022-01-30；许可 CC-BY-4.0（Zenodo API `metadata.license.id` 核实）。
- 绑定：`aelq_2_3_readme.txt` 直接命名该论文；Zenodo `related_identifiers` 含 `isPartOf` → `10.3390/cancers14246241`；变量与分组（RTdose 42/50/51/66 Gy、LVEF、肺功能、fAE、Died）与论文 Methods 一致。
- 去标识化：`aelq6_public.R` 注明 "deidentified data"；仅病例号 `Nr`、年龄、基线特征与纵向测量，无姓名/联系方式/地址/病历号。未做再识别。

## 源文件（未修改）

| 文件 | 字节 | SHA-256 |
| --- | ---: | --- |
| `aelq2_base2.txt` | 10,228 | `0755c1800cd9b2ceb91289859c959a7fed6ea1702cfe73e960e97a965f65dd17` |
| `aelq3.txt` | 480,637 | `efcc593d4aaddbe40261f08b7ba85953a3f4b680dc176a8bf3e86240d1383a85` |
| `aelq6_public.R` | 21,023 | `d2b289c6aafb89ff3770b818827207e244634bbbdaad53e81de33701045cf456` |
| `aelq_2_3_readme.txt` | 2,701 | `2f082380d39930f2dcf54694a565dae4b103b2e370f4c23983b8b7621a201fb0` |
| `zenodo_record.json` | 13,051 | `7c10e4f2f8af1f51a1f91e925196369b0e51a81168cbaf92b70bad13ef38492f` |

哈希与 `source_data/SHA256SUMS` 一致。

## 派生

- 仅做格式与阶段切分，不改数值、不补缺失值、不做清洗：
  - `aelq2_base2.txt` → `stages/1/public/data/baseline.csv`（去掉 `Died`/`LengthFU`/`YearLFU` 3 列，123 行）
  - `aelq2_base2.txt` → `stages/3/public/data/baseline_full.csv`（全 26 列，123 行）
  - `aelq3.txt` 按 `Year` 切三段 → `longitudinal_to_2017.csv`（Year ≤ 2017，3,835 行）、`longitudinal_2018_2019.csv`（2018–2019，537 行）、`longitudinal_2020_2021.csv`（2020–2021，302 行）；合计 4,674 行，与源文件行数一致。
  - 制表符 → CSV：列名与单元格值原样保留，源文件的 `NA` 写成空单元格（缺失）。
  - `aelq_2_3_readme.txt` → `stages/1/public/data/source_readme.txt`（原样复制，作者变量说明）。
- `aelq6_public.R` 仅作覆盖核对，未执行、未放入 public。
- 参考数值由 `private/verify_reference.py` 从 public CSV 复算，见 `private/reference.md`。
- 第三方库：无（仅 Python 标准库）。
- 未修改 `source_data/`。
