# 来源与派生说明（provenance.md）

## 数据与论文

- source_id：`chem2_pepico_zsm5`
- 数据记录：Zenodo record 15535335，DOI https://doi.org/10.5281/zenodo.15535335
  标题：*Valence photoelectron and photoelectron-photoion coincidence data of DME conversion over ZSM-5 zeolite*
  发布：2025-05-28；许可：CC-BY-4.0（`metadata.license.id = cc-by-4.0`）；21 个 CSV + `README.txt`，约 1.52 MB。
- 论文：Babayan, M., Redekop, E. A., Kokkonen, E., Olsbye, U., Huttula, M., & Urpelainen, S. (2024).
  *PEPICO analysis of catalytic reactor effluents towards quantitative isomer discrimination: DME conversion over a ZSM-5 zeolite*.
  Journal of Synchrotron Radiation, 31. DOI https://doi.org/10.1107/S1600577524004405。
- 绑定：Zenodo `related_identifiers` 给出 `relation=isPublishedIn`, `identifier=arXiv:2310.10364`；
  arXiv 预印本与上述已发表论文为同一稿件（标题/作者一致）。已发表版 DOI 由题源卡核对记录。
- 校验：`source_data/SHA256SUMS.txt` 覆盖 22 个文件（21 CSV + README），核对 22/22 通过、0 不匹配。

## 公开文件如何进入三阶段

所有 `stages/*/public/data/*.csv` 均为 `source_data/` 同名文件的**逐字节原样副本**（`cmp` 核对一致），未做任何数值修改、重采样或合成：

| 阶段 | 文件 | 来源 |
| --- | --- | --- |
| 1 | `CIY_PES_mq106.csv`、`TOF_ArDME20.csv`、`TOF_ArDME350.csv`、`PEPICO_electrons.csv` | Zenodo 15535335 原文件 |
| 2 | `PES_ref_pXyl.csv`、`PES_ref_mXyl.csv`、`CIY_PES_mq106_8-10eV.csv` | 同上 |
| 3 | `CIY_PES_mq106+105+91.csv`、`CIY_PES_mq92/78/120/42/44/32/28.csv`、`CIY_PES_mq26+27+28.csv`、`CIY_PES_mq18.csv`、`CIY_PES_mq15+16.csv`、`TOF_ms.csv`、`PEPICO_TOF.csv`、`PEPICO_map.csv` | 同上 |

- 原始 README.txt 不在 public 中；各阶段 `README*.md` 是基于原始 README 与数据字段审计新写的字段说明（未修改数值）。
- `private/reference.md` 中的数值由公开 CSV 复算得到（见 `evidence/analyze.py` 及复算脚本），不含未公开的额外实验数据。
- `source_data/` 未修改；所有任务产物写在 `task_candidate/` 与设计文档中。

## 原数据包已知问题（在题面与验收中显式保留）

- `CIY_PES_mq44.csv`：低能端 21 行空值，x 最小 8.166 eV；x 列名为 `el_energy`。
- `PEPICO_map.csv`：实际 52 行 × 500 列（题源卡摘要写作 51×501）、扫描轴物理含义未标注。
- 原始 README 无催化条件（温度、空速、催化剂装量、Si/Al）及邻二甲苯/乙苯参考谱。
- `TOF_ms.csv` 无自带 m/z 列，需借用 `TOF_ArDME20.csv` 的 `mq` 列且该假设由使用者显式声明。
- `zenodo_record.json` 不在 SHA256SUMS.txt 清单内（属正常，其为元数据文件）。
