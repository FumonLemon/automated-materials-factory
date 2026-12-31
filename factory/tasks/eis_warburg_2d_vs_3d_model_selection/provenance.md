# 来源记录

- 数据：Zenodo record 10497522（*Data for "Study of Solid-State Diffusion Impedance in Li-Ion Batteries Using Parallel-Diffusion Warburg Model"*）
- DOI：https://doi.org/10.5281/zenodo.10497522；记录页：https://zenodo.org/records/10497522
- 许可：CC-BY-4.0（`source_data/zenodo_record.json` `metadata.license.id = cc-by-4.0`）；`source_data/SHA256SUMS.txt` 全部 21 个文件经 `shasum -a 256 -c` 校验通过（2026-12-31）。
- 论文：Zhu, X., Cazorla Soult, M., Wouters, B., & Mamme, M. H. (2024). *Study of Solid-State Diffusion Impedance in Li-Ion Batteries Using Parallel-Diffusion Warburg Model*. Journal of The Electrochemical Society, 171, 060539. DOI: https://doi.org/10.1149/1945-7111/ad5707
- 绑定说明：Zenodo `related_identifiers` 为 `isPublishedIn` → 10.1149/1945-7111/ad5707；数据集描述直接给出论文标题与 DOI。
- 背景信息（不在数据文件内）：数据集包含 LNMO 薄膜电极 9 个电压的 EIS 谱与 NCA 多孔电极 8 个 SOC 的 EIS 谱，以及作者用平行扩散 Warburg 等效电路（2D/3D 模型）拟合导出的参数表与统计量；原 notebook `EECM based on LMfit.ipynb` 硬编码 Windows 路径，不能直接运行。数据文件不含实验条件（温度、电解液、电极厚度/面积）与参数单位。

## 公开数据派生说明

全部由 `evidence/architect_datasets.py` 从 `source_data/` 派生，**未改动数值**：

| 公开文件 | 源文件 | 派生操作 |
| --- | --- | --- |
| `stages/1/public/data/lnmo_eis_<tag>.csv`（9 个：3_8V、4_2V、4_3V、4_4V、4_5V、4_6V、4_65V、4_7V、4_75V） | `LNMO_<电压>.txt` | 仅把表头改为 `freq_Hz,absZ_Ohm,phase_deg,ReZ_Ohm,negImZ_Ohm`、空白分隔改为逗号；数值逐字符保留（含 `E+000` 科学计数法），未舍入、未筛选、未删点 |
| `stages/2/public/data/lnmo_2d_fit_results.csv` | `fit_results_2D_LNMO_10mHz.csv` | 逐字节复制（`shutil.copy2`，41 数据行） |
| `stages/3/public/data/lnmo_3d_fit_results.csv` | `fit_results_3D_LNMO_10mHz.csv` | 逐字节复制（`shutil.copy2`，36 数据行） |

## 未纳入公开数据的部分及原因

- `NCA_SOC*.txt`（8 个 SOC 谱）与 `fit_results_NCA_1m_1kHz_2D.csv`（9 个 SOC 拟合）：属于 NCA 多孔电极的另一组问题（候选 C2），与本任务“LNMO 2D vs 3D 模型选择”无关，未公开。其风险（无表头、无 Re/Im、SOC20 无原始谱且拟合参数触边界）记录在 `candidate_questions.md`。
- `EECM based on LMfit.ipynb`：原作者拟合 notebook，硬编码 Windows 路径，参数块与导出 CSV 不完全一致且依赖 impedance/lmfit（当前环境不可用），不公开为可运行材料。
- `LNMO_3_8V/4_7V/4_75V` 的拟合结果在数据集中不存在；`LNMO_4_2V/4_3V` 的 3D 拟合结果不存在——任务中明确为“无”，不补造。
- 任何实验条件/元数据：源数据集中不存在，不公开、不编造。
