# 阶段 3：校正、多重比较与决策

新增公开数据：`data/EXTRACTNOAC_FAS_stage3.csv`（218 行；追加 NOAC 种类与剂量列 `Dabigatran`/`Rivaroxaban`/`Apixaban`/`Edoxaban`、`CHADS-VASc score`、合并症 `Hypertension`/`Diabetes`、术中措施 `Stitches`/`Hemostatics`/`L-PRF`/`Burring`/`Antiobiotics`、`Smoking`，以及安全性/其他终点 `Minor Oral Bleeding (yes/no)`、`Clinically Relevant Oral Bleeding (yes/no)`、`Major Oral Bleeding (yes/no)`、`Non-oral Bleeding (yes/no)`、`Any (oral or non-oral) bleeding (yes/no)`、`Unplanned medical contact (yes/no)`、`Re-interventions for oral bleeding (yes/no)`、`Thrombotic event (yes/no)`、`Allergic reaction (yes/no)`、`Unplanned NOAC interuption (yes/no)`；说明见 `data/README.md`）。前期文件仍在工作区。

任务：

1. 在「多颗牙（≥2）」层内，按 NOAC 种类分层检查延迟出血的分组差异，判断阶段 2 的信号是否由某一种 NOAC 驱动；在同一「≥2 颗牙」层内按 CHADS-VASc 分层（≤3 vs ≥4）检查。
2. 用按拔牙数量分层（1 颗 vs ≥2 颗）的 Mantel–Haenszel（或等价分层）方法给出延迟出血与总体口腔出血的分层 RR，检验基线拔牙数量不平衡是否足以解释阶段 2 的差异；再按性别分层、以及按性别×拔牙数联合分层重复 MH，作为基线性别不平衡的敏感性分析。
3. 对你在本阶段考察的全部终点与全部亚组检验做多重比较校正（Bonferroni 与 Holm 都算），给出校正后是否仍有任何结果保持显著。校正族固定为三族：A = 13 个终点；B = 阶段 2 的 9 个分层亚组（1 颗/≥2/≥3 颗口腔，VAS≥4/≤3 口腔，1 颗/≥2/VAS≥4/≤3 延迟）；C = 本阶段新增的 6 个分层探索检验（4 个 NOAC 分层 + 2 个 CHADS-VASc 分层）。三族分别校正，并说明为何分层检验单独成族。
4. 汇总安全性与其他终点（非口腔出血、任何出血、非计划医疗接触、再次干预、血栓事件），判断效应方向是否一致、是否存在单个终点驱动的假象。
5. 给出决策段落：TXA 漱口是否应被视为对某些患者（如多颗牙拔除）有临床意义？哪些结论是确证性的、哪些只能算探索性？要确证还需要怎样的研究设计与样本量？

产物：证据 CSV（分层 2×2 表、分层 RR、多重比较校正表），完整可复现代码，报告第三阶段小节与总体结论、局限。
