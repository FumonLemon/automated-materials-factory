---
tags: [Roll, 任务表, 自动化材料工厂]
created: 2027-01-01
status: 执行完成（28/29 PASS + 1 DROP）
---

# Roll5.0 任务表

关联：[[plan5.0]] · [[任务清单5.0]] · [[Roll5.0-执行记录]]

> 29 条自动化任务：28 PASS + 1 DROP（`hiv_lung_balf_proteome` 重试后 870>800 字失败）；3 条人工交互题包已排除。

## 自动化 Roll 任务（29 条）

| 领域 | source_id | task_id | review_id | 分数 | 分组 | 状态 | run_id |
|---|---|---|---|---:|---|---|---|
| 材料 | `mat_cdzns_cdte_2017` | `cdzns_cdte_three_knob_losses` | `20270101-1919-cdzns_cdte_three_knob_losses-r2` | 91.25 | remaining | PASS | `20270101-2320-cdzns_cdte_three_knob_losses` |
| 材料 | `mat_cfrp_thermal_2025` | `mat_cfrp_thermal_2025` | `20270101-1851-mat_cfrp_thermal_2025-r2` | 92.92 | remaining | PASS | `20270101-2320-mat_cfrp_thermal_2025` |
| 材料 | `mat_haynes230_lpbf_2025` | `haynes230_lpbf_hip_tradeoff` | `20270101-1946-haynes230_lpbf_hip_tradeoff-r1` | 86.67 | remaining | PASS | `20270101-2326-haynes230_lpbf_hip_tradeoff` |
| 材料 | `mat_lis_pouch_aging_2025` | `lis_pouch_aging_temperature_impedance` | `20270101-2006-lis_pouch_aging_temperature_impedance-r2` | 95.0 | pilot | PASS | `20270101-2252-lis_pouch_aging_temperature_impedance` |
| 材料 | `mat_mullite_fdm_2021` | `mullite-fdm-mgo-densification-chain` | `20270101-1843-mullite-fdm-mgo-densification-chain-r1` | 90.42 | remaining | PASS | `20270101-2335-mullite-fdm-mgo-densification-chain` |
| 材料 | `mat_niti_rus_2025` | `mat_niti_rus_2025` | `20270101-2002-mat_niti_rus_2025-r1` | 89.17 | remaining | PASS | `20270101-2335-mat_niti_rus_2025` |
| 材料 | `mat_qp_steel_2025` | `qp1000_plastic_fracture_anisotropy` | `20270101-1845-qp1000_plastic_fracture_anisotropy-r1` | 86.67 | remaining | PASS | `20270101-2341-qp1000_plastic_fracture_anisotropy` |
| 材料 | `mat_stellite6_impact_2026` | `stellite6_impact_hardness_vs_crater` | `20270101-2016-stellite6_impact_hardness_vs_crater-r2` | 90.42 | remaining | PASS | `20270101-2350-stellite6_impact_hardness_vs_crater` |
| 材料 | `mat_yag_ce_sputter_2026` | `yagce_sputter_quench_attribution` | `20270101-1952-yagce_sputter_quench_attribution-r2` | 89.58 | remaining | PASS | `20270101-2350-yagce_sputter_quench_attribution` |
| 化工 | `chem2_arsenic_ix` | `chem2_arsenic_ix` | `20270101-2055-chem2_arsenic_ix-r2` | 88.75 | remaining | PASS | `20270101-2310-chem2_arsenic_ix` |
| 化工 | `chem2_co2rr_feni` | `chem2_co2rr_feni_chain_branching` | `20270101-2102-chem2_co2rr_feni_chain_branching-r1` | 92.08 | remaining | PASS | `20270102-0029-chem2_co2rr_feni_chain_branching` |
| 化工 | `chem2_fixedbed_co2` | `co2_meth_axial_profile_anchor` | `20270101-2114-co2_meth_axial_profile_anchor-r2` | 95.0 | remaining | PASS | `20270101-2314-co2_meth_axial_profile_anchor` |
| 化工 | `chem2_mos2_her_2024` | `mos2_her_ph_exfoliation` | `20270101-1754-mos2_her_ph_exfoliation-r3` | 97.92 | pilot | PASS | `20270101-2253-mos2_her_ph_exfoliation` |
| 化工 | `chem2_pec_corrosion` | `chem2_pec_corrosion` | `20270101-2051-chem2_pec_corrosion-r1` | 88.33 | remaining | PASS | `20270101-2326-chem2_pec_corrosion` |
| 化工 | `chem2_pepico_zsm5` | `chem2_pepico_zsm5` | `20270101-1735-chem2_pepico_zsm5-r1` | 94.17 | remaining | PASS | `20270101-2326-chem2_pepico_zsm5` |
| 化工 | `chem2_plasmonic_photocat_2026` | `chem2_plasmonic_photocat_2026` | `20270101-1708-chem2_plasmonic_photocat_2026-r1` | 97.92 | remaining | PASS | `20270101-2337-chem2_plasmonic_photocat_2026` |
| 化工 | `chem2_rubda_waterox_2026` | `chem2_rubda_waterox_2026` | `20270101-1724-chem2_rubda_waterox_2026-r3` | 95.83 | remaining | PASS | `20270101-2346-chem2_rubda_waterox_2026` |
| 化工 | `chem2_sers_serum` | `sers_serum_protocol_reliability` | `20270101-1746-sers_serum_protocol_reliability-r2` | 89.17 | remaining | PASS | `20270101-2346-sers_serum_protocol_reliability` |
| 化工 | `chem2_zeolite_nh4_2024` | `chem2_zeolite_nh4_2024` | `20270101-1729-chem2_zeolite_nh4_2024-r3` | 94.58 | remaining | PASS | `20270101-2355-chem2_zeolite_nh4_2024` |
| 医疗 | `med2_aki_crrt_phosphate` | `aki_crrt_phosphate_24h` | `20270101-2008-aki_crrt_phosphate_24h-r1` | 91.25 | remaining | PASS | `20270101-2322-aki_crrt_phosphate_24h` |
| 医疗 | `med2_amd_oct_fluid` | `amd_oct_fluid_visual_prognosis` | `20270101-2001-amd_oct_fluid_visual_prognosis-r2` | 94.58 | pilot | PASS | `20270101-2303-amd_oct_fluid_visual_prognosis` |
| 医疗 | `med2_angioimmune_tcga` | `angioimmune_tcga_dss_confounding` | `20270101-2015-angioimmune_tcga_dss_confounding-r2` | 90.42 | remaining | PASS | `20270101-2322-angioimmune_tcga_dss_confounding` |
| 医疗 | `med2_cyp2b6_pk_ddi` | `med2_cyp2b6_pk_ddi` | `20270101-1957-med2_cyp2b6_pk_ddi-r2` | 90.83 | remaining | PASS | `20270101-2331-med2_cyp2b6_pk_ddi` |
| 医疗 | `med2_hcc_biomarkers` | `med2_hcc_biomarkers_c1_panel_tradeoff` | `20270101-1838-med2_hcc_biomarkers_c1_panel_tradeoff-r1` | 90.83 | remaining | PASS | `20270101-2339-med2_hcc_biomarkers_c1_panel_tradeoff` |
| 医疗 | `med2_hiv_lung_proteome` | `hiv_lung_balf_proteome` | `20270101-1948-hiv_lung_balf_proteome-r1` | 90.83 | remaining | DROP（重试失败） | `20270102-0030-hiv_lung_balf_proteome；旧 run 保留，见执行记录` |
| 医疗 | `med2_pet_radiomics_nsclc` | `med2_pet_radiomics_nsclc` | `20270101-1841-med2_pet_radiomics_nsclc-r2` | 88.33 | remaining | PASS | `20270102-0040-med2_pet_radiomics_nsclc` |
| 医疗 | `med2_stress_paradigms` | `stress_paradigms_system_separation` | `20270101-1918-stress_paradigms_system_separation-r1` | 88.75 | remaining | PASS | `20270101-2354-stress_paradigms_system_separation` |
| 医疗 | `med2_tb_cough_dynamics` | `med2_tb_cough_dynamics` | `20270101-1947-med2_tb_cough_dynamics-r1` | 93.75 | remaining | PASS | `20270101-2354-med2_tb_cough_dynamics` |
| 医疗 | `med2_yellow_fever_coverage` | `yf_coverage_scenario_gap` | `20270101-1904-yf_coverage_scenario_gap-r2` | 90.0 | remaining | PASS | `20270102-0005-yf_coverage_scenario_gap` |

## 人工交互题包（排除，不进入自动化 Roll）

| 领域 | source_id | task_id | 分数 | 处理 |
|---|---|---|---:|---|
| 材料 | `mat_vitrimer_can_2026` | `mat_vitrimer_can_2026_tg_ea_decoupling` | 94.58 | 人工交互 |
| 化工 | `chem2_luminophores_2023` | `nqpy_tadf_tradeoff_2023` | 97.92 | 人工交互 |
| 医疗 | `med2_synbiotic_sepsis_rct` | `synbiotic_sepsis_rct_subtype_sensitivity` | 96.67 | 人工交互 |

> 共 29 条自动化（28 可用 + 1 DROP）+ 3 条人工交互 = 32 条新增准合格。

- 人工交互 3 条由用户自行完成，不计入本轮自动化可用数；加人工 3 条后总新增可用 31/32（最低目标 30 已达成，冲刺 32 差 1）。
- 2027-01-02 上传：28 条 PASS 轨迹已上传 Trace Dock（材料/化工/医疗 3 个新 job）并归档到 `pj-trajs` 与 GitHub；唯一 DROP `hiv_lung_balf_proteome` 未上传。详见 [[上传回执-2027-01-02]]。
