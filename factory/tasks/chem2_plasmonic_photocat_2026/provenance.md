# Provenance 与数据绑定

## 数据源

- Source ID：`chem2_plasmonic_photocat_2026`
- 数据仓库：Zenodo record 21826883，DOI https://doi.org/10.5281/zenodo.21826883
- 数据许可：CC-BY-4.0（Zenodo `metadata.license.id = cc-by-4.0`）
- 数据发布：2026-08-06；2 个文件（1 个 zip + readme），解压后 14 个图级数据表（另含空目录 Fig4）
- 文件校验：`source_data/SHA256SUMS.txt`，原始文件均通过 `shasum -a 256 -c`

## 论文绑定

- 论文：Yuan, Y., Schirato, A., Deneen, S. Z., Chung, S., Fabiano, C. J., Smith, W., Bayles, A., Dhindsa, P., et al. (2026). *Optimizing Plasmonic Photocatalysis by Controlling the Temporal Distribution of Incident Photons*. ACS Catalysis, 16(10), 9074–9083.
- DOI：https://doi.org/10.1021/acscatal.6c00415
- 绑定证据：Zenodo `related_identifiers` 含 `relation=isPublishedIn, identifier=10.1021/acscatal.6c00415`；`00_Readme.txt` 明确给出论文标题与 DOI。
- 反应体系：NH3 分解；`H2_per_photon` 为每入射光子 H2 产额，不是水分解效率。

## 任务数据派生

公开 CSV 由对应的原始 tab 分隔 txt 逐值转换而来（分隔符 `\t` → `,`，表头首尾空白清理，数值原样保留，空单元格保持为空），未做任何插值、平滑或补造。映射关系：

| 任务公开文件 | 原始文件 | 阶段 |
| --- | --- | --- |
| `stages/1/public/data/fig2_a_tof.csv` | `Fig2/Fig2_A_Dataset-(exp-sim)_Temperature[degC]_Reprate[MHz]_Pulseseparation[ns]_TOF[s-1]_stdev[s-1].txt` | 1 |
| `stages/1/public/data/fig2_b_eqe.csv` | `Fig2/Fig2_B_Dataset-(exp-linreg)_Temperature[degC]_Reprate[MHz]_Pulseseparation[ns]_EQE[%]_stdev[1]_H2perphoton[1]_stdev[1].txt` | 1 |
| `stages/1/public/data/fig2_d_tir.csv` | `Fig2/Fig2_D_Dataset-(exp-sim)_Temperature[degC]_Reprate[MHz]_Pulseseparation[ns]_TIR[degC]_stdev[degC].txt` | 1 |
| `stages/2/public/data/fig2_e_photo_vs_thermo.csv` | `Fig2/Fig2_E_Dataset-(photo-thermo)_Reprate[MHz]_Pulseseparation[ns]_TIR[K]_stdev[K]_TOF[s-1]_stdev[s-1].txt` | 2 |
| `stages/2/public/data/fig2_f_arrhenius.csv` | `Fig2/Fig2_F_Dataset-(photo-{exp-linreg}-thermo)_Reprate[MHz]_Pulseseparation[ns]_TIR_1000invT_TOF[s-1]_stdev[s-1].txt` | 2 |
| `stages/3/public/data/fig3_a_tof.csv` | `Fig3/Fig3_A_Dataset-(exp-sim)_PowerDensity[Wcm-2]_Reprate[MHz]_Pulseseparation[ns]_TOF[s-1]_stdev[s-1].txt` | 3 |
| `stages/3/public/data/fig3_b_eqe.csv` | `Fig3/Fig3_B_Dataset-(exp-linreg)_PowerDensity[Wcm-2]_Reprate[MHz]_Pulseseparation[ns]_EQE[%]_stdev[1]_H2perphoton[1]_stdev[1].txt` | 3 |
| `stages/3/public/data/fig3_d_tir.csv` | `Fig3/Fig3_D_Dataset-(exp-sim)_Power[W]_PowerDensity[Wcm-2]_Reprate[MHz]_Pulseseparation[ns]_TIR[degC]_stdev[degC].txt` | 3 |
| `stages/3/public/data/fig5_b_fixed_pulse_energy.csv` | `Fig5/Fig5_B_Dataset-(exp-sim)_PulseEnergy[nJ]_PowerDensity[Wcm-2]_Reprate[MHz]_Pulseseparation[ns]_TONperpulse[1]_stdev[1].txt` | 3 |

## 已知边界

- `source_data/Fig4/` 为空：Fig4 数据未公开，任务不涉及。
- `source_data/Fig2/Fig2.zip` 与解压后的 Fig2 txt 为重复副本；任务仅使用解压的非嵌套副本，避免重复计数。
- 数据为图级汇总表（每行一个实验/模拟/回归点），不含原始光谱、时间轨迹或独立重复测量。
- 未公开或不可推导的变量（原始脉冲能量分布、瞬态吸收、实测表面温度）不得编造。
- 各阶段 `data_contract.md` 描述字段、分组和已知数据特征，与原始文件一致。
