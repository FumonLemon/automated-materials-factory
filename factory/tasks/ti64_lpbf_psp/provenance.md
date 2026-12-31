# 来源记录

- 数据：Zenodo record 6587905，*Processing, microstructure, mechanical property dataset for laser powder bed fusion additively manufactured Ti-6Al-4V*。
- DOI：https://doi.org/10.5281/zenodo.6587905；记录页：https://zenodo.org/records/6587905
- 许可：CC-BY-4.0（2026-12-30 通过 Zenodo API `metadata.license.id` 核对）。
- 论文：Luo, Q., Yin, L., Simpson, T.W., & Beese, A.M. (2022). *Effect of processing parameters on pore structures, grain features, and mechanical properties in Ti-6Al-4V by laser powder bed fusion*. Additive Manufacturing, 102915. DOI: https://doi.org/10.1016/j.addma.2022.102915
- 数据论文：Luo et al. (2023). *Dataset of process-structure-property feature relationship for laser powder bed fusion additive manufactured Ti-6Al-4V material*. Data in Brief, 108911. DOI: https://doi.org/10.1016/j.dib.2023.108911
- 派生说明：本候选题包的公开 CSV 由 `evidence/analyze.py` 从原始 xlsx 文件选列、拆分阶段生成；原始 xlsx、zip 来自 Zenodo 6587905，未改动数值。原记录 4.48GB 的 `Ti64_OM_summary.pptx` 未下载、未使用。所用 7 个原始文件的 SHA-256（来自 `source_card.md`，该卡未随题包分发，故在此列出以便核对）：`Ti-6Al-4V PSP feature table.xlsx` 82d1ce6965246604eba5a7fa7314b7b4a8957863db1e7284ad5558e6d4ac8af9；`mechanical property table.xlsx` 431bc5753dffa70da9041dfe55d0ce81ec159a9eccce317149df919f6de92c2b；`surface roughness table.xlsx` 3eacef06d4ac0278b4ccaec1563b37d3d1c910bb1435d4e4f41106677d182027；`vickers microhardness table.xlsx` b4b3da76cea0742bf9018272bdcc6fb096a765554437a7a406d3b2dab91c2040；`defect pore morphology.zip` 6770e607596afee69f8b100831a0e2afd31b51771fc73324223d25a62545a2d4；`prior-beta grain morphology.zip` 562d71bc6451a9cd4b60b9c5f62cfa0190bab582fa0055d1f2fde9c599c18297；`stress-strain curves.zip` 7152314da10eea9c8aab3adf42982d94d14d80d5a55653f51ec5f43753a81600。
- 单位说明：`processing_conditions.csv` 的 `linear_energy_density_j_m` 按源表 `PSP linkage` 列名 `LED (J/m)` 与公式 P×1000/V(mm/s) 派生，单位 J/m（不是 J/mm）。
- 引用要求：报告中注明数据来源与许可；不得把数据声称为本任务原创。

# 数据说明

- `processing_conditions.csv`、`mechanical_summary.csv` 为阶段 1；`porosity_summary.csv` 为阶段 2；`grain_morphology.csv`、`tensile_replicates.csv`、`vickers_replicates.csv` 为阶段 3。
- 42 个处理参数组；35 组有孔隙数据（缺失 19、22–27）；原始拉伸 4 张子表、维氏硬度 390 个压痕读数。
