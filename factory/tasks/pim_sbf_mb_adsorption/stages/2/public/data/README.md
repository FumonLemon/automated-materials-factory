# 阶段 2 数据说明

- `bet_summary.csv`：从 `PIM-SBF-Me_BET.xlsx` 与 `PIM-SBF-tBu_BET.xlsx` 报告摘要行提取（BET Surface Area、One Point BET (Ps/Po=0.3)、Total Pore Volume、Sample Wt、Outgas Time）。单位：比表面 m²/g、孔容 mL/g、质量 g、时间 min。
  - 注意：`SBF-PIM-4_Me_Me_SBF.xlsx` 与 `PIM-SBF-Me_BET.xlsx`、`SBF-PIM-5_tBu-SBF.xlsx` 与 `PIM-SBF-tBu_BET.xlsx` 解析后逐行相同，是重复文件，本表只保留一份。
- `gpc_summary.csv`：从 `SBF_Me_GPC.xlsx` / `SBF_tBu_GPC.xlsx` 摘要字段提取（流动相 THF）；PDI 由 Mw/Mn 计算。
- `ftir_5ppm.csv`：由 `SDS.csv`、`5PPM_MB_5MG_METH_SDSCONC.csv`、`5PPM_MB_5MG_TERT_SPS_CONC.csv` 按波数对齐合并（3,551 点，4000→450 cm⁻¹，`%T` 透射率）。原始文件为透射率，数值越低表示该波数吸收越强。
  - 未纳入 `PIM-SBF-4/5-MB-SDS_FTIR_10ppm_MB.xls`（旧二进制格式，条件为 10 ppm，与 CSV 的 5 ppm 不同）。
  - 无峰归属表、无定量标定；仅可作定性比较。
- 未纳入 `.mnova` NMR（MestReNova 专有格式，无法用标准库解析）。
