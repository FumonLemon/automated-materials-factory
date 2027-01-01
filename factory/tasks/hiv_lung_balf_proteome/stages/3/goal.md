阶段 3：匹配平衡与吸烟混杂（全部 52 人，完整临床协变量）。新增 `data/stage3_clinical_full_covariates.csv`（52 行 × 12 列，含全部临床字段：`id`,`Pair`,`art`,`ethnicity`,`fev1`,`fvc`,`fev1fvc`,`age`,`height`,`sex`,`Pack_Years`,`Smoking_Status`）。此前的阶段 1–2 只给了 `id`,`Pair`,`fev1`,`fvc`,`fev1fvc`；现在首次拿到年龄分箱、身高分箱、性别、ART、自报种族、`Pack_Years` 与 `Smoking_Status`。患者蛋白组与 52 人派生分组可由阶段 1、2 的公开文件合并得到。

背景事实：论文与 README 称 26 对按年龄、吸烟状态、ART 匹配。请用新增数据检验这个说法，并回答：病例/对照的蛋白组差异（以及组合评分）在多大程度上可能由吸烟包年等混杂解释？

1. 重新合并 52 人并派生 26 对 case/control（同前规则），用完整临床表报告匹配平衡：
   - `Pack_Years` 的病例 vs 对照中位数与均值、26 对中病例包年 > 对照 / < / = 的对数；全体 `Pack_Years` 分布（min、Q1、中位、Q3、max、0 的个数）。
   - `age`（`>50`）、`sex`、`art`、`Smoking_Status`、`ethnicity` 的病例/对照分组计数。
   - 据此指出哪些匹配变量实际不平衡（尤其包年），以及这与“按年龄/吸烟/ART 匹配”的描述的张力。

2. 在全部 52 人上重算 top-20 组合评分（与阶段 1 同口径：按 |AUC−0.5| 取前 20，up/down 按 0.5 定方向），报告其样本内 AUC（0.8846）、与 `fev1fvc` 的 Spearman（−0.7515）、与 `fev1` 的 Spearman（−0.4408）、与 `Pack_Years` 的 Spearman（0.3962），以及 up/down 个数（6/14）。

3. 混杂量化：
   - 全 52 人 `Pack_Years` 与 `fev1fvc` 的 Spearman（−0.3058）。
   - 偏 Spearman：score 与 `fev1fvc` 在控制 `Pack_Years` 后（对秩做线性残差化再 Pearson）仍为约 −0.721；与未控制时 −0.7515 比较，判断关联是否主要由包年解释。
   - top-10 单蛋白各自与 `Pack_Years` 的 Spearman（范围约 +0.03 到 −0.48）；对 top-5 给出与 `fev1fvc` 的 rho 及控制 `Pack_Years` 后的偏 rho（如 EphB4 0.6603→0.6162、IFN-a/b R1 0.5846→0.5243、CACO2 0.602→0.5592）。

4. 分层敏感性（使用全 52 人重算的 score）：
   - 现吸烟者（`Smoking_Status=Yes`，n=28）与非现吸烟者（n=24）内部分别计算 score 的 AUC 及与 FEV1/FVC 的 Spearman。
   - 按 `Pack_Years` ≥20（n=24）与 <20（n=28）分层；按 `age` >50（n=40）与 ≤50（n=12）分层。报告各层 n、case/control 数、score AUC、Spearman。说明是信号在各层都保留，还是仅在某一暴露层出现（后者会使“阻塞内型”结论受限）。

5. 结论与局限（必须写进最终报告）：
   - 数据支持的结论：派生病例/对照的 BALF 蛋白组存在差异；连续 FEV1/FVC 关联远强于二分类富集（阶段 2）；组合评分样本内高但跨半样本显著下降（阶段 2）；包年不平衡存在，但偏相关与分层后关联仍保留，说明不可能完全用吸烟解释，也不能排除残余混杂。
   - 不能支持的结论：因果（横断面）、临床诊断阈值、外部验证（单中心 26 对）、个体临床建议、代谢组联合（本数据包无代谢组）、FEV1%pred（年龄/身高仅二分类）。
   - 数据工程/统计局限：case/control 由配对内 FEV1/FVC 派生，2 对对照本身 FEV1/FVC <0.70；p≫n（4,253 蛋白 × 52 人）；已按蛋白标准化；`Pair` 缺 16；无纵向结局。

交付：最终 `submission/report.md`（保留阶段 1–2 结论并明确阶段 3 是否修正）；`evidence/` 新增 CSV：① 匹配平衡表（病例 vs 对照的包年、年龄、性别、ART、吸烟状态、种族计数/中位）；② 混杂分析表（score 与各变量 Spearman、偏相关、top 蛋白 rho_pack_years / rho_fev1fvc / partial_rho）；③ 分层敏感性表（各层 n、case/control、AUC、Spearman）。可复现代码保留，确保所有数值可由三阶段公开 CSV 复算。
