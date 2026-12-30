# Task Forge S0：Source Radar 题源短名单

日期：2026-12-30

- 硬门槛与评分：`factory/forge_rubric.json` v1.0（5 硬门槛 + 5 项软评分，短名单阈值 75）
- 工具：`factory/source_radar.py`（Zenodo API + OpenAlex/Crossref 元数据 + 绑定校验）
- 详细卡片与分数：`factory/forge/source_radar/20261230/`

## SHORTLIST

| source_id | 论文 / 数据 | 许可 | 总分 | 理由 |
| --- | --- | --- | ---: | --- |
| `ti64_lpbf_2022` | Additive Manufacturing 2022（DOI 10.1016/j.addma.2022.102915）+ Zenodo 6587905 | CC-BY-4.0 | 89 | 权威期刊+完整工艺-组织-性能数据；`isSupplementedBy` 绑定明确 |
| `mg_zn_y_2024` | Journal of Magnesium and Alloys 2024（DOI 10.1016/j.jma.2024.06.024）+ Zenodo 12720516 | CC-BY-4.0 | 85 | 快速凝固 vs 铸造的工艺-组织-性能/腐蚀对比；数据小 |
| `al2618_hardness_2023` | Data in Brief 2023（DOI 10.1016/j.dib.2022.108830）+ Zenodo 6787085 | CC-BY-4.0 | 80 | 干净且已有 3 个 pilot 对照；但同源题已存在，新颖性低 |

## 淘汰候选

- `al_mn_ebsd_2022`（Zenodo 7383087）：EBSD 原始文件 >40GB，不适合首版交互题。
- `corrosion_primer_2026`（Zenodo 24775459）：无关联研究论文，数据说明型。
- `al_mg_si_tem_dic_2026`（Zenodo 10964282）：约 50GB 且无 related paper。
- `al2618_tensile_2023`（Zenodo 10377164）：暂未绑定到研究论文。

**F1 选择**：默认进入 `ti64_lpbf_2022` 纸面 dry-run（人工可覆盖为其他候选）。
