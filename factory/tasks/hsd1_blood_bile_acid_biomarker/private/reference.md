# 参考答案与复算备注（仅内部）

- 任务 ID：`hsd1_blood_bile_acid_biomarker`
- 数据源：`med_hsd1_biomarker_2023`（Gómez et al., Br J Pharmacol 2023, DOI 10.1111/bph.16251；Zenodo 8403032, DOI 10.5281/zenodo.8403032, CC-BY-4.0）
- 内部泄漏标记：`HSD1_BAP_RATIO_REF_4K7Q`、`G7OXOLCA_REF_DENOM_9M3T`

说明：下列数值全部由 `stages/{1,2,3}/public/data/` 的公开 CSV 复算得到；统计方法：Spearman 相关（并列取平均秩，p 用 t 近似）、Wilcoxon 符号秩（精确符号翻转枚举，双侧）、Mann-Whitney U（组间变化；无并列时精确枚举，有并列时渐近并列校正；下表按实际可复算口径逐项标注，关键处同时给出两种口径）、AUC 定义为对个体变化的两两胜率（平局计 0.5）。样本量小、未做多重比较校正，所有 p 仅作描述性证据。

机制口径：11β-HSD1 把 7-氧代石胆酸（G7oxoLCA，**底物**）还原为 CDCA/UDCA（**产物**）；药物抑制后底物 G7oxoLCA 蓄积，故产物/底物比值（GUDCA/G7oxoLCA、GCDCA/G7oxoLCA）下降。`G7oxoLCA` 绝对浓度单位为 nM，最小值 0.04 nM 是 LLOD/2 替换值（队列 B 6 行、队列 A 血清 11 行），以 0.04 为分母/基线的百分比变化（+1525%/+2344%）对下限极敏感，应同时看绝对变化与 AUC。

## 阶段 1：队列 A 基线（`cohort_a_baseline.csv`，30 行）

### 审计

- 30 行、30 名受试者（`Participant` T01–T30），全部 `Visit=Visit.2`；`Treatment` Active 15 / Placebo 15；`Group` Active.V2 15 / Placebo.V2 15。
- 5 个目标/对照比值列无缺失、无非正值。

### 分布（n=30）

| 列 | 均值 | 标准差 | 中位数 | Q1 | Q3 | 最小 | 最大 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `GUDCA.G7oxoLCA.ratio` | 567.109 | 424.913 | 455.375 | 300.292 | 675.164 | 121.5692 | 2200.0274 |
| `GCDCA.G7oxoLCA.ratio` | 4063.570 | 2511.412 | 3632.782 | 2428.717 | 5468.752 | 755.2034 | 10848.2856 |
| `Urine.a.THF.THF.THE.ratio` | 0.943 | 0.305 | 0.894 | 0.737 | 1.150 | 0.4777 | 1.8639 |
| `Urine.THF.THE.ratio` | 0.562 | 0.156 | 0.591 | 0.456 | 0.665 | 0.2461 | 0.8193 |
| `Urine.Cortisol.Cortisone.ratio` | 0.687 | 0.146 | 0.665 | 0.573 | 0.771 | 0.501 | 1.0732 |

结论：血胆汁酸比值明显右偏（均值 > 中位数），报告应以中位数/IQR 为主，或明确说明均值受高值影响。

### 基线 Spearman 相关

| 对比 | r | p | n |
| --- | ---: | ---: | ---: |
| `GUDCA.G7oxoLCA.ratio` vs `Urine.a.THF.THF.THE.ratio` | 0.3815 | 0.0375 | 30 |
| `GCDCA.G7oxoLCA.ratio` vs `Urine.a.THF.THF.THE.ratio` | 0.2681 | 0.1521 | 30 |
| `GUDCA.G7oxoLCA.ratio` vs `GCDCA.G7oxoLCA.ratio` | 0.5671 | 0.00108 | 30 |

### 基线随机化平衡（双侧 Mann-Whitney U，精确）

| 指标 | Active 中位数 | Placebo 中位数 | U | p |
| --- | ---: | ---: | ---: | ---: |
| `GUDCA.G7oxoLCA.ratio` | 473.74 | 437.01 | 107 | 0.8381 |
| `GCDCA.G7oxoLCA.ratio` | — | — | 118 | 0.8381 |
| `Urine.a.THF.THF.THE.ratio` | 0.830 | 1.072 | 80 | 0.1873 |

### 阶段 1 结论

- 基线血比值与尿比值仅中等偏弱相关（r=0.38），不能据此认为血比值可替代尿读数或检测药物抑制；基线两组分布无显著差异（随机化大致均衡）。
- 仅凭横断面基线最多支持“分布/相关/平衡”，不能支持任何因果或药物反应结论。下一步必须获得同一个体内的前后配对数据。

## 阶段 2：队列 A 配对干预（`cohort_a_paired.csv`，60 行）

### 审计

- 60 行、30 人、每人 Visit.2 与 Visit.4 各 1 行；Active 15 人 / Placebo 15 人；无缺失。必须按 `Participant` 配对，不能把 60 行当独立样本。

### 个体变化（Visit.4 − Visit.2；配对 n=15/15）

| 指标 | 组 | 基线均值 | 终点均值 | 变化中位数 | 中位百分比变化 | 下降>50% 人数 | 臂内 Wilcoxon 精确 p |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `GUDCA.G7oxoLCA.ratio` | Active | 491.622 | 29.353 | −459.925 | −95.06% | 15/15 | 6.1e−05 |
| `GUDCA.G7oxoLCA.ratio` | Placebo | 642.596 | 539.964 | −104.335 | −21.80% | 4/15 | 0.5995 |
| `GCDCA.G7oxoLCA.ratio` | Active | 4253.608 | 299.565 | −3014.527 | −91.08% | 15/15 | 6.1e−05 |
| `GCDCA.G7oxoLCA.ratio` | Placebo | 3873.533 | 4100.702 | −477.874 | −9.61% | 3/15 | 0.8904 |
| `Urine.a.THF.THF.THE.ratio` | Active | 0.847 | 0.071 | −0.751 | −91.95% | 15/15 | 6.1e−05 |
| `Urine.a.THF.THF.THE.ratio` | Placebo | 1.040 | 1.152 | +0.061 | +12.69% | 0/15 | 0.3028 |
| `Urine.THF.THE.ratio` | Active | 0.525 | 0.049 | −0.518 | −90.85% | 15/15 | 6.1e−05 |
| `Urine.THF.THE.ratio` | Placebo | 0.600 | 0.552 | −0.047 | −7.71% | 1/15 | 0.3303 |
| `Urine.Cortisol.Cortisone.ratio` | Active | 0.732 | 0.711 | −0.077 | −12.24% | 1/15 | 0.5995 |
| `Urine.Cortisol.Cortisone.ratio` | Placebo | 0.641 | 0.717 | +0.070 | +11.57% | 0/15 | 0.3591 |

### 组间变化比较（Active vs Placebo，双侧 Mann-Whitney U）

| 指标 | U | p（精确/渐近） |
| --- | ---: | ---: |
| `GUDCA.G7oxoLCA.ratio` | 54 | 0.0145（精确） |
| `GCDCA.G7oxoLCA.ratio` | 32 | ≈0.0009（渐近+连续性校正；精确 0.00048） |
| `Urine.a.THF.THF.THE.ratio` | 0 | ≈3.4e−06（渐近+连续性校正；精确 1.3e−08） |
| `Urine.THF.THE.ratio` | 13 | ≈4.0e−05（渐近+连续性校正；精确 4.8e−06） |
| `Urine.Cortisol.Cortisone.ratio` | 79 | 0.1736（精确） |

### 血–尿相关随干预的变化（Spearman）

| 子集 | r | p | n |
| --- | ---: | ---: | ---: |
| 基线 Visit.2 | 0.3815 | 0.0375 | 30 |
| 终点 Visit.4 | 0.8340 | ≈1e−8 | 30 |
| 全部 60 行 | 0.6965 | 6.4e−10 | 60 |

### 阶段 2 结论

- 队列 A 中 AZD4017 使血 GUDCA/G7oxoLCA 比值大幅下降（Active 中位 −95.06%，15/15 下降>50%；Placebo −21.80%，4/15），组间 p=0.0145；尿读数同向且更强分离（p≈3.4e−06）。
- 阴性对照尿 cortisol/cortisone 比值无显著组间差异（p=0.174），支持效应不是所有类固醇比值的普遍下降。
- 终点相关升高（r=0.834）主要反映两组分离（Active 低、Placebo 高）造成的组间相关，不能单独当作“血比值可替代尿读数”的证据。
- 局限：本表只有比值，没有 GUDCA 与 G7oxoLCA 绝对浓度；只有一个队列；没有药物暴露信息。下一步需要第二个独立队列、绝对浓度和暴露数据。

## 阶段 3：独立队列 B + 队列 A 血清绝对定量

### 数据审计

**队列 B 血浆表（`cohort_b_plasma.csv`，56 行 × 20 列）**

- 56 行、29 名受试者；`Treatment` 行数 Active 32 / Placebo 24；`Group`：Active.Pre 17、Active.Post 15、Placebo.Pre 12、Placebo.Post 12。
- `Sample Type`：Plasma 55 行、Serum 1 行（`S05`，Placebo，Pre 时点，异常基质样本）。
- `Time`：`Pre-Teatment` 29（原表拼写如此）、`Post-Treatment` 27；`Visit`：Baseline 29、12 weeks 27。
- 只有基线、无法配对的受试者：`S19`、`S102`（均 Active，Pre-only）。
- 可配对：27 人，Active 15 / Placebo 12。注：`S05` 的基线样本 `Sample Type=Serum`、12 周为 `Plasma`（同一配对内基质不一致）；`S22`（Active）与 `S05`（Placebo）的基线/12 周尿值完全相同（363/60/67/0.35/1.67/0.17，原表数值，可能为缺失填补/结转）。
- 上述 27 人中有 2 例（Active 1、Placebo 1）的尿数据在基线与 12 周相同，故尿比值的 Wilcoxon 有效 n 为 14/11（零差值对被剔除，不是数据缺失；公开表尿列无空值）。
- S05 敏感性（排除基质不一致的 S05，n=15 vs 11）：GUDCA/G7oxoLCA 比值组间仍显著（U=30，精确 p=0.0054）；G7oxoLCA 仍显著（p≈9e−05）；GUDCA 仍不显著（p=0.33）；方向不变。

**队列 A 血清绝对定量表（`cohort_a_serum_abs.csv`，58 行 × 18 列）**

- 58 行、58 个 `Name`、58 个 `ID`（每行唯一，`ID` 是样本级键不是受试者键）；`Sample Type` 全为 Serum；`Visit`：Visit.2 29 / Visit.4 29；`Group`：Active.Pre 15、Active.Post 15、Placebo.Pre 14、Placebo.Post 14；`Treatment` 行数 Active 30 / Placebo 28。
- 以 `Name` 联接阶段 2 的 `cohort_a_paired.csv`：58/58 全部匹配，得到 29 名受试者（Active 15 / Placebo 14），均可配对。阶段 2 的 30 人中，`T16`（Placebo，样本 `JTserum31`、`JTserum32`）不在本表，故配对 n=29。

### 队列 B 独立复现（Pre → Post；配对 Active 15 / Placebo 12）

| 指标 | 组 | 基线均值 | 终点均值 | 变化中位数 | 中位百分比变化 | 下降>50% | 臂内 Wilcoxon 精确 p |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `GUDCA.G7oxoLCA.ratio` | Active | 861.215 | 43.111 | −508.14 | −95.41% | 15/15 | 6.1e−05 |
| `GUDCA.G7oxoLCA.ratio` | Placebo | 832.545 | 802.264 | −61.73 | −2.42% | 1/12 | 0.7334 |
| `GUDCA` | Active | 80.371 | 74.151 | +3.36 | +7.64% | 4/15 | 0.8040 |
| `GUDCA` | Placebo | 218.330 | 178.841 | +18.69 | +18.38% | 2/12 | 0.6221 |
| `G7oxoLCA` | Active | 0.157 | 4.234 | +2.16 | +1525% | 0/15 | 6.1e−05 |
| `G7oxoLCA` | Placebo | 0.315 | 0.238 | +0.035 | +19.32% | 2/12 | 0.6367 |
| `GCDCA.G7oxoLCA.ratio` | Active | 6000.814 | 585.709 | −4371.58 | −92.27% | 13/15 | 0.000122 |
| `GCDCA.G7oxoLCA.ratio` | Placebo | 6878.083 | 3492.357 | −1417.80 | −36.85% | 4/12 | 0.0269 |
| `Urine.aTHF.THF.THE.ratio` | Active | 0.872 | 0.180 | −0.68 | −81.61% | 14/15 | 0.000122（n=14，剔除 1 个零差值对） |
| `Urine.aTHF.THF.THE.ratio` | Placebo | 0.928 | 0.854 | −0.01 | −1.37% | 0/12 | 0.4014（n=11，剔除 1 个零差值对） |

组间变化 Mann-Whitney U：GUDCA/G7oxoLCA 比值 U=31，p=0.0031（精确）；G7oxoLCA U=173（=15×12−7，取较大侧），p=5.1e−05；GUDCA U=74，p=0.456（精确）；尿 (aTHF+THF)/THE U=10.5，p=0.0001；**GCDCA/G7oxoLCA 比值 U=59，p=0.130（渐近；精确 0.1385，未达显著）**。

结论：队列 B 复现了 GUDCA/G7oxoLCA 比值的大幅下降与 G7oxoLCA 升高，GUDCA 绝对值无明显组间变化；但第二条胆汁酸比值 GCDCA/G7oxoLCA 的组间差异不显著（Placebo 波动大、中位 −36.85%），说明并非所有“X/G7oxoLCA”比值都等价。

### 队列 A 血清绝对定量（Visit.2 → Visit.4；配对 Active 15 / Placebo 14）

| 指标 | 组 | 基线均值 | 终点均值 | 变化中位数 | 中位百分比变化 | 臂内 Wilcoxon 精确 p |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `G7oxoLCA` | Active | 0.127 | 3.249 | +2.30 | +2343.75% | 6.1e−05 |
| `G7oxoLCA` | Placebo | 0.381 | 0.366 | +0.055 | +42.78% | 0.5328 |
| `GUDCA` | Active | 55.822 | 92.122 | +20.59 | +73.12% | 0.0554 |
| `GUDCA` | Placebo | 245.574 | 169.385 | +15.73 | +26.41% | 0.9515 |

组间变化 Mann-Whitney U：G7oxoLCA U=206（=15×14−4，取较大侧），p≈1e−05；GUDCA U=124，p=0.425（精确）；GUDCA/G7oxoLCA 比值 U=40，p=0.0037（精确）；GCDCA/G7oxoLCA 比值 U=20，p=0.000208（渐近；精确 6.82e−05）。

结论：两队列分解一致——比值下降主要由 **G7oxoLCA 升高** 驱动，GUDCA 绝对值组间变化不显著。

### 判别力（个体变化 AUC，平局 0.5）

| 指标 | 队列 B AUC（15 vs 12） | 队列 A 血清 AUC（15 vs 14） |
| --- | ---: | ---: |
| `G7oxoLCA` 绝对值（升高方向） | 0.9611 | 0.9810 |
| 尿 `Urine.aTHF.THF.THE.ratio`（下降方向） | 0.9417 | —（该表无此列） |
| `GUDCA.G7oxoLCA.ratio`（下降方向） | 0.8278 | 0.8095 |
| `GCDCA.G7oxoLCA.ratio`（下降方向） | 0.6722 | 0.9048 |
| `GUDCA` 绝对值（升高方向） | 0.4111 | 0.5905 |

结论：数据**不支持**“比值比 G7oxoLCA 绝对浓度判别更好”；G7oxoLCA 绝对值 AUC 最高（0.96–0.98），尿比值次之（0.94），GUDCA/G7oxoLCA 比值约 0.81–0.83。比值的作用在于提供相对变化的归一化/稳健读数与机制解释，而不是在 AUC 上优于绝对浓度。

### 暴露–反应（队列 B 12 周样本，n=27）

- 合并 Active+Placebo 12 周：`AZD4017 uM` vs `GUDCA.G7oxoLCA.ratio` Spearman r=−0.7413，p=9.7e−06，n=27。
- 仅 Active 组：r=−0.0036，p=0.990，n=15；Active 组 `AZD4017 uM` vs `G7oxoLCA`：r=0.0857，p=0.761，n=15。
- 12 周 Placebo 浓度全为 `0.05`（12/12）；全部基线样本也为 `0.05`（29/29）。`0.05` 是低于定量限时按 LLOD/2 的替换值，不是实测浓度。
- Active 12 周浓度：n=15，均值 287.385，sd 122.099，中位 244.02，Q1 196.745，Q3 393.025，范围 115.76–483.51 µM。

队列 A 血清表 Visit.4：Active 浓度中位 232.53（n=15，161.04–408.53），Active 内浓度 vs 比值 r=0.1643（p=0.558），vs G7oxoLCA r=0.425（p=0.114）；全部 Visit.4 样本（Active+Placebo，n=29）合并 r=−0.7719（p=9.4e−07）——同样是分组驱动。

结论：合并样本的强负相关是“Placebo 全为 0.05、Active 浓度高且比值低”的组间分离造成的辛普森/分组混杂；Active 组内无剂量–反应。在本试验达到的暴露范围内（约 116–484 µM）效应看起来已饱和，不能推断“浓度越高、抑制越强”。

### 阶段 3 整合结论与边界

- **有两个独立队列支持**：口服 AZD4017 使血/浆 GUDCA/G7oxoLCA 比值大幅下降（两队列 Active 中位约 −95%，15/15 下降>50%），G7oxoLCA 绝对值显著升高，GUDCA 绝对值无显著组间变化；与尿 (aTHF+THF)/THE 比值同向，尿读数组间分离更强；阴性对照尿 cortisol/cortisone 无显著变化。
- **被数据削弱/否定**：
  - “比值优于绝对浓度”——G7oxoLCA 绝对浓度 AUC 0.96/0.98 高于比值 0.83/0.81；
  - “存在剂量–反应”——合并相关由分组驱动，Active 组内 r≈0；
  - “所有 X/G7oxoLCA 比值都同样有效”——队列 B 中 GCDCA/G7oxoLCA 组间 p=0.130；
  - “血比值可替代尿读数”——基线相关仅 0.38（队列 B 为 −0.39），终点高相关部分由组间分离制造。
- **证据边界**：两队列人群/性别/干预时长/背景治疗不同（健康男性 7 天 prednisolone vs 女性 IIH 12 周），不能合并；样本量小（配对 12–15）且未做多重校正；单次访视样本（S19、S102）、一个 Serum 样本（S05）、`Pre-Teatment` 拼写与 `28_1` 缺 1 人（T16）需说明；无临床终点、无长期安全性、无机制/动物实验；`AZD4017 uM` 列与原始 `4_5.csv` 的 µg/mL 列量级差约 2.38 倍，本任务只在公开表内比较、不做跨表单位换算。不能外推到其他人群，也不构成个体临床建议。

## 关键复算提示

- 队列 A 比值变化也可从 `cohort_a_serum_abs.csv` 的 `GUDCA.G7oxoLCA.ratio` 经 `Name` 联表复现（Active 中位 −95.06%；Placebo −21.10%，因 T16 缺失且 Placebo n=14）。
- 应答者定义：个体百分比变化 < −50%（即下降超过 50%）。
- 所有 p 值随检验实现（精确 vs 渐近、并列处理）略有差异，报告里注明方法即可；核心效应量与方向应一致。
- 检查答案时重点看：是否正确配对/联表、是否识别 `ID` 不是受试者键、是否发现单次访视与基质异常、是否区分“合并相关”与“组内相关”、是否否定“比值优于绝对值/剂量–反应”。
