# 溯源说明

## 来源
- 数据集：Zenodo 记录 17476934（"Characterization of the thermal and mechanical properties of additively manufactured carbon fiber reinforced polymer exposed to above-zero and sub-zero temperatures"）。
- 记录页 DOI 字段与论文同号：`10.1016/j.jmrt.2024.12.028`（Journal of Materials Research and Technology, 2024）。
- 作者：Muna, Mieloszyk, Rimasauskiene（与论文作者一致，绑定已核验）。
- 许可：CC-BY-4.0。

## 原始文件与校验和（source_data/SHA256SUMS.txt）
- `intact_5.xlsx` — `04c973330f842f442fc19200cc1279dcdd0fe231b99752461cad828e20e41cec`
- `HSA_5.xlsx` — `dbc22041e8a3861443e07230e6609ec575cc026b6c2c1658c1c49ed1aa6a3b48`
- `HCA_5.xlsx` — `a69730cc3ed976ea8ae23301b6ff98e4bb9b36f88d3f19356610aa81c47de22a`
- `description.txt` — `b0db5ac209cf8f080cb3fe794c068461de97b78624d24866d157bc0f21e19790`
- `zenodo_record.json` — `5d9525cb3de8e47669c822729c2958309256173b2073c37b0fd7679fddf36d9e`

## 阶段释放与派生
- 阶段 1 public：`intact_5.xlsx` 原样复制 + `intact_s1..s5.csv`（逐行导出，列为 time_sec, force_N, position_mm, stress_MPa, strain1_pct, strain2_pct）。
- 阶段 2 public：`HSA_5.xlsx` 原样复制 + `HSA_s1..s5.csv`；阶段 1 文件仍可用。
- 阶段 3 public：`HCA_5.xlsx` 原样复制 + `HCA_s1..s5.csv`；阶段 1/2 文件仍可用。
- 派生脚本：`evidence/build_task_data.py`（值逐字符复制，不做单位换算/清洗）。`description.txt` 的条件映射保留在 `task.md`/各阶段 README 中。

## 数据质量提示（不改变原始值）
- 部分工作表（HCA s1–s4、HSA s1–s3/s5）的 `Stress (MPa)` 列实际存储载荷 [N] 数值（max force / max stress ≈ 1.00）；intact 全部为 ratio ≈ 38.40（推断截面积 38.40 mm²），与名义几何 13×2 = 26 mm² 不同。
- HCA s5、HSA s2 末行缺 `strain2_pct`。
- 数据包只含 above-zero 三个条件；sub-zero 条件不在包内。
