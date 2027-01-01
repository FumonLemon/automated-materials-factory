阶段 3：验证与决策（新增 XPS 深度剖面、XRD 衍射图谱与 W per g-Te 基准；阶段 1/2 数据仍可用）。

新增公开数据（`data/`）：
- `xps_depth_profiles.csv`：4 个器件（Reference/PZN06/PZN07/PZN14）的 XPS 深度剖面，列：device, sheet, etch_time_s, In3d5, O1s, Zn2p3, S2p, Cd3d5, Te3d5, Cl2p, C1s（at%）。刻蚀时间从 0 到约 15000–16230 s，各器件采样时刻存在 10 s 偏移；无溅射速率标定，不能换算绝对深度。
- `xrd_patterns.csv`：4 个器件 XRD 20–40° 扫描（每器件 3702 点，2θ 步长约 0.0054°），列：device, two_theta_deg, intensity。原表各曲线已按 CdTe(111) 峰强归一（峰高约 554）。
- `w_per_gte_benchmark.csv`：原工作簿的 12 行 Te 质量归一化功率基准（efficiency_pct, cell_area_cm2, cdte_thickness_nm, W_per_gTe, reference），含本合金论文、First Solar、Paudel 等行（按 Te=0.5·ρ·V、ρ=5.86 g/cm³ 口径计算）。
- `data/README.md`：字段、单位与限制。

任务：
1. 量化 xps_depth_profiles：给出各器件在 0–30 s（表面）、600–5000 s（CdTe 体内窗口，8 个点）的 S 平均 at%，以及 630/1230/1830 s（或对应 620/1220/1820 s）处的 S、Zn 值；检验两件事——(a) 所有 CdCl2 处理器件体内是否存在 S（Reference 是否为零）；(b) 最高 Zn 的 PZN14 体内 S 是否显著更低；Zn 是否进入 CdTe 体内。
2. 分析 XRD：给出 CdTe(111) 峰位（20–30°），以及 36–40° 窗口内的最强峰位与强度；检验 38.2° 附近的强特征是否仅 PZN07 出现，评估能否由单峰指认物相。
3. 结合阶段 1–3：检验“高 Zn 抑制 S 互扩散因此有利”的假说是否成立。比较 PZN14 的体内 S（最低）与其它损失指标（Rs 8.1 vs 3.0 Ω·cm²、FF 56.1% vs 69.8%、Jsc 17.4 最低、Voc 591 mV），形成“S 扩散—串联电阻—效率”的机制判断：PZN14 的失败是否由 S 扩散或窗口光学带隙解释；若都不是，说明哪些证据指向输运/串联电阻损失，哪些仍不可区分。
4. 用 `w_per_gte_benchmark.csv` 计算：本合金 8.8%/500 nm/0.248 cm²（0.601 W/gTe）相对 16.1%/2250 nm（0.244）与 First Solar 22.1%/500 nm（1.509）的比值；给出超薄路线在 Te 利用效率上的收益与效率差距，并做出受限工艺判断（哪些旋钮已验证有效、什么条件下 PZN14 类过量 Zn 不可取、下一步需要什么数据）。
5. 写出完整局限（EQE/Table 2 映射缺口、XPS 无溅射率标定、XRD 仅 20–40° 且归一化、无微观形貌、无电池面积/样本数信息、W/gTe 为文献基准非原始器件数据）。

完成最终 `submission/report.md`、`evidence/` 与可复现代码。
