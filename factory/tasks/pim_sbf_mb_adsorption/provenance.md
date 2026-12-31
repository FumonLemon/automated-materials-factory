# 来源记录

- 数据：Dryad, "Data from: Spirobifluorene-based polymers of intrinsic microporosity for the adsorption of methylene blue from wastewater: effect of surfactants", DOI https://doi.org/10.5061/dryad.n2z34tmtq（Zenodo record 3975127 提供镜像/元数据；SHA256SUMS.txt 校验 19/19 通过）。
- 数据许可：CC0-1.0（Dryad API `license=CC0-1.0`；Zenodo `metadata.license.id=cc-zero`，2026-12-31 核对）。
- 论文：Al-Hetlani, E., Amin, M. O., Bezzu, C. G., & Carta, M. (2020). Spirobifluorene-based polymers of intrinsic microporosity for the adsorption of methylene blue from wastewater: effect of surfactants. Royal Society Open Science 7(9), 200741. DOI https://doi.org/10.1098/rsos.200741。
- 绑定说明：Dryad 记录标题为论文标题加 "Data from:" 前缀，creators 与论文 4 位作者一致；Zenodo/Dryad 的 `related_identifiers` 仅为 `isCitedBy 10.1039/C8TA02601G`（同组 2018 合成论文），不是该吸附论文 DOI，引用时勿混用。
- 派生说明：
  - 阶段 1 CSV 由原始 `5_mg_Meth_MB_concentration_effect_*_ppm.xlsx`、`5_mg_Tert_MB_concentration_effect_*_ppm.xlsx` 逐单元格解析为长表；`derived_removal_5mg.csv` 为 A664−A800 相对同表对照的表观去除率。
  - 阶段 2 `bet_summary.csv`、`gpc_summary.csv` 为原始 BET/GPC xlsx 报告摘要行提取（重复的 `SBF-PIM-*` xlsx 已去重）；`ftir_5ppm.csv` 合并 3 个 FTIR CSV（SDS、5 ppm MB+5 mg Meth、5 ppm MB+5 mg Tert）。
  - 阶段 3 CSV 由 `METH_TERT_MB_1_AND_10_DOSE.csv` 16 对 Wavelength/Abs 列重排为长表。
  - 生成脚本：`evidence/build_public.py`（位于题源目录；仅标准库，只读 source_data/）。参考答案复算脚本：`evidence/ref_numbers.py`。
  - 未改动的原始数据包括 4 个 `.mnova` NMR、2 个 10 ppm FTIR `.xls`、`SHA256SUMS.txt`、`zenodo_record.json`，均未纳入公开阶段。
- 引用要求：报告须注明数据来源与许可，不得声称为本任务原创。
