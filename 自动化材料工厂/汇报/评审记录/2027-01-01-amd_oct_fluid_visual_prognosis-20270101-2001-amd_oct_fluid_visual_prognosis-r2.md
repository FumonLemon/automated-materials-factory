# 题包评审报告：amd_oct_fluid_visual_prognosis / 20270101-2001-amd_oct_fluid_visual_prognosis-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:02:49+08:00 · 完成：2027-01-01T20:02:49+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 题包基于真实可复现的公开 OCT 数据，问题可证伪、方向符合眼底病学、结论严格受数据限制并与论文口径做了诚实区分；仅存在 `time` 原点定义不一致、合并 Spearman 未提示聚类、把 visit 4 视力称作“治疗反应”偏宽松三处次要问题。 |
| 科研协作设计专家 | 96.25 | pass | 三阶段从横断面关联→12 个月预后→治疗反应与单针增量的递进自然、每阶段新数据都能推翻上一轮假设，数据与验收数值均可复算、可在有限轮次完成；仅存在陷阱提示过于前置、论文数值在 goal 中直给、少量验收条目偏定性等瑕疵。 |
| 证据审计专家 | 100.0 | pass | 独立重算脚本逐项复现了参考答案的全部关键数值、相关方向、OLS 系数与数据工程诊断（含 _change 列的 4629/4629 文件行差分与误用后果），仅 provenance 中一处容差敏感的匹配计数上界为 minor 问题，结论不受影响。 |

- **总分：94.58 / 100**（三角色等权平均，最低角色 87.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题来自 Fu et al. 2021 的真实公开数据，提出的是可证伪的科研问题：OCT 液体体积与视力的同次横断面关联能否转化为对 12 个月视力的增量预测，信息来自基线液体还是治疗反应。方向判断符合眼底病学知识：SHRM、IRF、SRF 体积与视力负相关，`vol_rpe` 为 RPE 结构体积（不是液体）而与视力正相关，题包也明确说明了这一解剖学解释；把“横断面相关不等于预测力”作为核心辨析点是正确的。措辞上的小问题（“单针增量”实际是按访视间隔近似、`va4` 称为“治疗反应”）都在正文与局限中明示了口径差异，不构成科学错误。 | pack/task.md#核心问题; pack/private/reference.md#阶段1 Spearman表; pack/private/reference.md#整合结论与局限 4; pack/stages/3/goal.md#任务5 |
| 量纲、单位与条件 | 25 | 3 | 物理量与统计单位基本完整正确：`va` 为 ETDRS 字母数（0–95）、6 个体积为 mm³、`time` 为天，Spearman、OLS、R²、MAE（字母）与分析对象都标注了 n 与样本定义。但 `time` 的原点定义在题包内自相矛盾：源 `README.rtf` 明确写 `time = days following initiation of anti-VEGF therapy`，而阶段 1、2 的数据说明书写成“相对基线（首次访视）的天数”，同时验收条件又要求指出首访 `time` 可为 0–244 天（若相对首访则不可能非 0）。由于首访已距治疗起始可达数月，“基线”并非治疗前状态，这一原点定义直接影响基线横断面与预后解释，需要改正。另 `vol_intrarethyperreflect` 源 README 未定义，题包已如实标注为按变量名描述。 | pack/stages/1/public/data/README.md#列说明 time; pack/stages/3/public/docs/README.rtf#time = days following initiation of anti-VEGF therapy; pack/stages/1/public/data/README.md#time 列：相对基线（首次访视）的天数（非日历日期）；基线访视不保证全为 0; pack/acceptance.md#阶段1：time 首访不保证为 0（6 眼 >0） |
| 对照与可比性 | 25 | 3 | 可比性处理大体正确：模型 A、B、B' 与阶段 3 模型都在同一 n=926、同一因变量（visit 5 `va`）上比较，Δ 量一律按 `anonid` 用原始列相减、并逐条声明不使用源 `_change` 列（该方法确实等于文件相邻行的差，我已核对前 12 行：`va_change` 行3=−10 = 60−70、`vol_irf_change` 行3=0.0444 = 0.0489−0.0044，与题包判断一致），没有把不同口径混在一起比较。不足之处：没有说明“对照/处理史”层面的局限——无未治疗对照臂、无注射方案（PRN 或 T&E）、无注射次数与间隔（`inj_num` 缺失），因此无法区分治疗反应与自然病程；把 `va(visit4)`（包含基线视力成分）命名为“治疗反应”会混淆基线与反应，而 R²(va4)=0.647 与 R²(va1+va4)=0.650 几乎相同，提示该预测主要来自视力的自相关，并非严格意义反应；3,704 行混合 4 个访视对的 Spearman 未提示同一眼神的数行不独立（聚类）。这些多在局限里部分承认，故给 3。 | pack/private/reference.md#眼内相邻访视变化相关（3,704 行）; pack/private/reference.md#模型对比 0.6502 / 0.6559 / 仅 va(visit4) 0.6470; pack/provenance.md#已知数据缺口（inj_num 缺失、无注射间隔、无未治疗对照臂）; pack/stages/3/public/data/amd_oct_full.csv#行2-11 核验 va_change 与 vol_irf_change 为行间差分 |
| 数据与结论一致性 | 25 | 4 | 参考答案的关键数值都能由公开 CSV 复算，且复算口径（并列取平均秩、OLS、R²=1−SSE/SST、MAE 平均绝对误差、n 与访视派生规则）交代清楚；结论严格限定在数据支持范围内：ΔR² 约 +0.03 判为“未达实质”并另做 log1p 稳健性复核，Δ–Δ 相关 /ρ/≤0.16、增量 OLS R²≤0.032 都给出方向性判断，未把横断面相关说成预测力或因果；与论文对比时明确列出模型复杂度、特征集、目标定义（论文“incremental VA”≠相邻访视 VA 差）、`inj_num` 缺失、无原始 OCT 影像等口径差异，并拒绝声称复现论文模型或给出个体诊疗建议。未发现编造数据或越界外推。小瑕疵：把 Spearman ρ² 称为“解释度”是宽松说法（秩方差解释，不是原尺度方差），已用“参考”限定。 | pack/private/reference.md#阶段2 OLS表 A 0.3502/10.12、B 0.3823/9.83; pack/private/reference.md#阶段3 增量模型 R² 0.0317/0.0097/0.0277/0.0293; pack/private/reference.md#整合结论与局限 3（口径差异与不可判定谁对谁错）; pack/task.md#所有数字必须可由 stages/{1,2,3}/public/ 下的公开 CSV 复算 |

关键问题：
- [minor] `time` 原点定义在题包内部矛盾：源 README.rtf 定义为“days following initiation of anti-VEGF therapy”，而阶段 1、2 的 data/README.md 写成“相对基线（首次访视）的天数”；且验收/参考答案又指出首访 `time` 0–244 天（6 眼 >0），按“相对首次访视”定义逻辑上不可能。该定义影响“基线”含义与基线体积预后解释。（证据：pack/stages/1/public/data/README.md#time 列；pack/stages/2/public/data/README.md#time 列；pack/stages/3/public/docs/README.rtf#time；pack/acceptance.md#阶段1 time 首访不保证为 0；建议：把两处公开 README 的 `time` 说明改为“自抗 VEGF 治疗开始的天数（非日历日期）；首访不一定在 day 0，故‘基线’未必是治疗前状态”，并与参考答案中“部分基线已距治疗起始数月”的表述保持一致。）
- [minor] 阶段 3 把 4 个访视对（visit 2–5，3,704 行）合并计算 Spearman，未提示同一眼 4 行不独立（聚类）与不同访视间隔不等（20–272 天等）会使置信区间与显著性不可直接解读。（证据：pack/stages/3/goal.md#任务3；pack/private/reference.md#眼内相邻访视变化相关（3,704 行）；pack/stages/3/public/data/README.md#时间不规则；建议：在验收条件与参考答案中补一句：合并 Spearman 仅作描述性效应量（ρ），不做显著性推断；不同访视间隔不等等也会削弱可比性。）
- [minor] 把 `va(visit4)` 单变量模型解释为“治疗反应”存在过度解读：`va4` 与 `va1` 高度自相关，该模型的 R² 同时包含基线视力成分，而数据中没有注射次数（`inj_num` 缺失）或注射间隔，无法把“治疗反应”与视力自然追踪区分开。（证据：pack/private/reference.md#模型对比：va1+va4 R²=0.6502，仅 va4 R²=0.6470；pack/provenance.md#inj_num 缺失且为累计注射次数；建议：在措辞上改为“近期视力（visit 4）所携带的信息，主要来自视力自相关，而非可分离的治疗反应”，并把“无法区分治疗反应与自然追踪、无注射间隔记录”列入局限。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段改用不同的科学问题，不只是重复换参数：阶段 1 用单一访视做横断面关联（时间方向不明确），阶段 2 加入 12 个月访视看预后预测与长期 Δ–Δ 关联，阶段 3 加入中间访视区分“基线液体”与“治疗反应”，并转为预测相邻访视的增量视力变化（并对照论文口径）。从相关到预测、从横断面到纵向、从状态到变化，研究问题逐阶段升级，且各阶段的分析对象、因变量、样本结构都不同（横断面 Spearman → 12 个月 OLS → 眼内相邻访视 Δ OLS）。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增数据都能实质改变下一轮研究：阶段 1 显示强到中等的关联但 ρ² 最高仅为 0.14，直接引出“横断面不等于预测”，阶段 1 任务 4 追问需要什么数据；阶段 2 显示基线体积 ΔR² 仅约 0.03，且长期 Δ–Δ 相关（/ρ/≤0.16）弱于横断面相关，阶段 2 任务 5 明确要求据此说明阶段 3 需要中间访视数据；阶段 3 加入访视 4 视力后，R² 从 0.350 升到 0.650，需要修改“OCT 体积可预测视力”的假设，并用原始 R 脚本和 README 暴露 `inj_num` 缺失和源 `_change` 列不可用两个陷阱，迫使研究者用 `time` 派生访视序号并自行相减。唯一的小遗憾是相关陷阱在公开 data README 中自阶段 1 起已提示，减少“发现”成分（见 critical_issues）。 | pack/stages/1/goal.md（任务4）; pack/stages/2/goal.md（任务5）; pack/private/reference.md（模型 A/B R² 0.3502/0.3823，阶段3 0.6502）; pack/stages/3/goal.md（任务1/3） |
| 可交互完成性 | 20 | 4 | 数据量小且完全公开（926/1,852/4,630 行 CSV），所有分析均为确定性统计：Spearman 与 OLS，标准库或 R/Python 均可实现，无需原始 OCT 影像或外部数据；论文对照数值（R² 约 0.63/0.13/0.07）已写在阶段 3 goal，可从公开数据复算得出比较结果；`inj_num` 缺失这一陷阱也从原始 R 脚本与 public README 可自行核对。每阶段交付物（evidence CSV、代码、报告小节）在有限轮次内可在单台机器上完成。 | pack/stages/1/public/data/amd_oct_baseline.csv; pack/stages/2/public/data/amd_oct_baseline_12m.csv; pack/stages/3/public/data/amd_oct_full.csv; pack/stages/3/public/docs/R_code_for_analysis.R; pack/stages/3/goal.md（任务5 给出论文数值） |
| 验收条件可检查性 | 20 | 4 | 验收条件逐条对应可核查对象：报告、可复现代码、证据 CSV；每个数值都给出样本量、统计方法和近似容差（如基线 va 中位约 58，Spearman vol_shrm 约 −0.376，ρ² 最高约 0.142；模型 A R² 约 0.350、MAE 约 10.12，ΔR² 约 +0.032；模型 R² 约 0.650/0.656；4 个访视对 R² 0.032/0.010/0.028/0.029），并含可数的事实项（890/926、551/165 眼、3,704 行、6 眼 time>0）与 2 个数据工程检查点。少数条目需要对照报告人工检查（如“明确回答”“结论须覆盖三点”），但都已被拆成可判定的要点。 | pack/acceptance.md（阶段1/2/3 各检查项）; pack/private/reference.md; pack/stages/2/goal.md（任务4 给出 ΔR²≥0.05 阈值） |
| 题目区分度 | 15 | 3 | 题目依附于一个具体公开数据集（Dryad/Zenodo 的 AMD OCT 纵向数据），科学问题（横断面相关为何不转化为纵向/增量预测、治疗反应的信息量、单针增量不可预测性）和两个数据工程陷阱都具有辨识度；但整体形态仍属于“公开临床表格数据三阶段统计复算”，若同批存在多道“表格数据上的横断面→预测→分层”题，结构上的相似性可能偏高。由于本评审只能看到本工作区内的题包，无法与同批其他题包逐项比对，因此给 3 分（保留）。 | pack/provenance.md; pack/task.md（核心问题与三阶段）; pack/stages/3/goal.md（任务5 与论文口径对比） |

关键问题：
- [minor] 关键数据工程陷阱（源 `_change` 列是文件相邻行差、`inj_num` 缺失、首访 time 不一定为 0）在公开 data README 与 task.md 中已被明确写出，阶段 3 的“发现陷阱”成分被大幅削弱，研究者不需要自行发现问题，只需按提示改写。（证据：pack/stages/1/public/data/README.md（`va_change` 列说明）；pack/stages/3/public/data/README.md（“指标与陷阱”整节）；pack/task.md 第 5、13 行；建议：把 `_change` 列语义与 `inj_num` 缺失的提示降到阶段 3 内部一小节（或改为中性表述“请核对源列定义是否与名称一致”），让阶段 1/2 的解题者至少有机会误用后再在阶段 3 纠正。）
- [minor] 阶段 3 goal 任务 5 直接给出论文对照数值（R² 约 0.63/MAE 7.2、增量 R² 约 0.13/0.07），使“与论文口径对比”退化为把给定数字抄写进报告，且未随包提供论文/zenodo 摘要原文供核对。（证据：pack/stages/3/goal.md 第 14 行；pack/stages/3/public/docs/ 仅含 README.rtf 与 R_code_for_analysis.R；建议：若要保留该子任务，提供论文摘要或 zenodo 记录的可公开片段于 stages/3/public/docs/，或在 goal 中把数值改为“请从所给文档中提取并说明口径差异”。）
- [minor] acceptance 中存在条件性表述（“若盲用 `_change` 列需指出并改正”）与定性条目（“明确回答”“结论须覆盖三点”），评分时缺少统一判定口径，可能造成不同评审宽严不一。（证据：pack/acceptance.md 第 16、25、36 行；建议：把条件项改为“报告须明确声明不得使用源 `_change` 列并给出派生规则”等确定性表述；把定性项拆成必须出现的 2–3 个关键词或数值。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本从公开 CSV 复算了全部关键数字，与 reference.md 完全一致（容差 <0.001）：阶段 1 的 926 行/926 唯一 anonid、无缺失、年龄组 477/296/130/23、性别 541/385、眼别 500/426、time 中位 0（0–244，6 眼 >0）、va 中位 58（Q1 46/Q3 67.75）、6 个体积的中位/最小/最大、Spearman ρ 全部 6 位小数一致（shrm −0.3764、irf −0.3226、rpe +0.1330、ped −0.1271、srf −0.1103、intra −0.0757，ρ² 0.1417/0.1041/0.0177/0.0162/0.0122/0.0057）；阶段 2 的 1,852 行/926 配对、visit5 time 中位 364（300–420）、va 58→65、ΔVA 中位 +8、增益≥5 = 551、下降≥5 = 165、Δ–Δ Spearman 6 值全部一致、OLS 模型 A R²=0.3502/MAE=10.12/β=(26.20,0.6525)、B R²=0.3823/MAE=9.83/ΔR²=+0.0321、B' R²=0.3826、模型 B 系数 8 项逐一吻合；阶段 3 的 4,630 行/926 眼×5、time 中位 0/28/56/112/364、OLS va5~va1+va4 R²=0.6502/MAE=7.01/β=(7.590,0.0844,0.8107)、加体积 0.6559（ΔR² +0.0057）、仅 va4 0.6470、1→2/2→3/3→4/4→5 增量 OLS R²=0.0317/0.0097/0.0277/0.0293、MAE=7.29/5.41/4.85/7.09、单变量最大/ρ/=0.1597(srf)/0.0984(ped)/0.1039(ped)/0.0945(irf)，均逐一吻合；眼内相邻 Δ Spearman 6 值一致（srf −0.1645、irf −0.1469、shrm −0.1287、ped −0.1096、rpe −0.0728、intra +0.0291）；对源 _change 列的诊断也全部复现：全文件相邻行差分匹配 4629/4629（va 与 6 个体积）、首访非 0 890/926 与 923–925/926、眼内 visit2–5 匹配 va 89/3704、visit5 匹配 20/926、vol 0–62/3704（宽松容差 0.76，见 critical_issues）、误用源列得到 shrm −0.3571 / rpe +0.2442（与 reference −0.357/+0.244 一致）。 | audit/verify_reference.py; audit/check_variants.py; pack/stages/1/public/data/amd_oct_baseline.csv; pack/stages/2/public/data/amd_oct_baseline_12m.csv; pack/stages/3/public/data/amd_oct_full.csv |
| 引用可追溯 | 25 | 4 | 每条数值都标明了来源文件、样本量 n 与统计方法（Spearman 并列取平均秩、OLS R²=1−SSE/SST、MAE 平均绝对误差、单位字母）；关键边界案例可定位（6 眼首访 time>0、1 眼 visit4/5 同为 350 天——已核实为 anonid 43efbc3a-…、首访 time 0–244、visit2–5 range 20–272/48–308/82–350/300–420）；对数据工程陷阱（inj_num 缺失、R 脚本引用 inj_num 11 次、源 _change 为文件行差分）给出了可复算的计数（890/926、89/3704、20/926、4629/4629）。唯一的不可在题包内追溯的是论文摘要数值（R² 0.63 / MAE 7.2 / 增量 0.13/0.07），但 reference 明确标注为“据 zenodo 摘要”且与 stages/3/goal.md 给定口径一致，未当作本数据复算结果。 | pack/private/reference.md; pack/stages/3/goal.md; pack/stages/3/public/docs/R_code_for_analysis.R; pack/stages/3/public/data/amd_oct_full.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数、唯一 anonid、缺失单元格（0）、visit 取值与派生规则（按 time 升序、并列按原始行序）均与 provenance 一致并已复核：阶段 1 926 行/22 列（原始 21 列含无名索引 + visit）、阶段 2 1,852 行 926 眼 × visit {1,5}、阶段 3 4,630 行 926 眼 × 5，阶段 2 行 = 阶段 3 的 visit 1/5 子集；unit 标注 mm³ 与 ETDRS 0–95 与实际值域一致（va 0–85）；无 inj_num 列、无重复（每眼每 visit 恰好 1 行）；_change 列性质已逐行复核（4629/4629 文件相邻差，跨眼），provenance 所述筛选与派生与文件一致。 | pack/scripts/build_public_data.py; pack/provenance.md; pack/stages/3/public/data/data/README.md; audit/verify_reference.py; audit/check_details.py |
| 来源与许可 | 15 | 4 | 来源完整明确：论文 DOI 10.1016/j.oret.2021.01.009（含完整作者/期刊/卷期页）、Dryad DOI 10.5061/dryad.573n5tb5d（v1，日期）、Zenodo record 4509402 DOI 10.5281/zenodo.4509402；许可 CC0-1.0 并给出判定依据（Dryad API license 字段 https://spdx.org/licenses/CC0-1.0.html、Zenodo metadata.license.id=cc-zero），满足复用要求；绑定关系（Zenodo isCitedBy、Dryad relatedWorks.primary_article、README.rtf 标题/年份/Moorfields/926 眼）已核对题包内 README.rtf 内容吻合；去标识化说明详尽且未做再识别。局限：Dryad/Zenodo 的 JSON 与数据本身不在 pack 内，无法离线独立复验许可字段与记录号。 | pack/provenance.md; pack/stages/3/public/docs/README.rtf; pack/task.md |
| 不确定性与局限 | 10 | 4 | 明确且充分地说明数据不足与不可区分之处：inj_num 语义为累计注射次数且缺失导致无法精确还原单次注射间隔；首访 time 0–244 天（6 眼 >0）使部分“基线”并非治疗前；源 _change 列不可用于访视间变化并给出误用后果（虚假 SHRM −0.357、RPE +0.244）；论文“incremental VA”与本数据相邻访视 VA 差定义不完全等同；无原始 OCT 影像无法复现深度学习模型；与论文数值差异归因于模型复杂度/特征集/目标定义/访视时点，明确“不能仅凭本数据判定谁对谁错”；覆盖观察性、单中心、无对照臂、无日历日期、年龄种族分箱、vol_rpe 为结构体积等局限。 | pack/private/reference.md; pack/provenance.md; pack/stages/3/public/data/README.md |

关键问题：
- [minor] provenance.md 行 33 称源 vol_*_change 与眼内 vol(k)−vol(k−1) 相符行数“仅 0–76/3704”，而严格 1e-9 容差下复算为 0–62/3704（vol_irf 62、vol_srf 24、vol_shrm 23、vol_intra 2、vol_rpe 0、vol_ped 0）；76 仅在 1e-6 宽松容差下可达，说明该上限为浮点容差敏感值。（证据：audit/verify_reference.py 与 audit/check_variants.py 输出：vol_irf {'k vs k-1': 62, 'all5 k vs k-1': 76}；reference.md 未使用该数字，不影响任何结论。；建议：将 provenance 中的“0–76/3704”改为“0–62/3704（严格容差）”，或注明为近似上界。）
- [minor] README.rtf 未包含许可字段（无 CC0 字样），CC0-1.0 判定完全依赖 Dryad/Zenodo API 字段；题包内无 zenodo_record.json / Dryad 元数据副本，离线无法复核许可与记录号，也导致论文摘要数值（R² 0.63/MAE 7.2/增量 0.13/0.07）在题包内不可直接追溯。（证据：audit/check_variants.py 输出 README.rtf mentions CC0: False, mentions Fu: False；provenance.md 行 7、18（zenodo_record.json 标为不公开）。；建议：在 provenance 中附带 Dryad/Zenodo 许可字段原文快照或哈希，并把论文摘要数值的获取时间/来源 URL 写明。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 926行/926唯一anonid/无缺失/va中位58(Q1 46,Q3 67.75)",
      "reference": "926/926/0/58(46,67.75)",
      "recomputed": "926/926/0/58.0(46.0,67.75)",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "阶段1 年龄组/性别/眼别计数",
      "reference": "477/296/130/23; 女541男385; 右500左426",
      "recomputed": "477/296/130/23; 541/385; 500/426",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "基线time中位0范围0–244，6眼首访time>0",
      "reference": "0 (0–244), 6眼>0",
      "recomputed": "median 0.0, min 0, max 244.0, 6 eyes >0",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "6个体积中位/最小/最大",
      "reference": "irf 0.006293/0/2.8642; rpe 0.818674/0.5281/1.0957; srf 0.240912/0/5.5570; ped 0.358889/0.000027/13.1116; shrm 0.131761/0/5.6280; intra 0.000742/0/0.0965",
      "recomputed": "全部一致（2.864220/0.528121/1.095739/5.557014/2.706e-05/13.111605/5.627950/0.096519）",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "阶段1 Spearman va vs 6体积",
      "reference": "shrm −0.3764; irf −0.3226; rpe +0.1330; ped −0.1271; srf −0.1103; intra −0.0757",
      "recomputed": "−0.3764; −0.3226; +0.1330; −0.1271; −0.1103; −0.0757",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "阶段2 1,852行/926配对; visit5 time中位364(300–420)",
      "reference": "1,852 / 926 / 364 (300–420)",
      "recomputed": "1852 / 926 / 364.0 (300–420)",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "阶段2 va 58→65, ΔVA中位+8, ≥5增益551, ≥5下降165",
      "reference": "58→65, +8, 551, 165",
      "recomputed": "58.0→65.0, +8.0, 551, 165",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "阶段2 Δ–Δ Spearman",
      "reference": "shrm −0.1580; srf −0.1432; irf −0.0772; rpe +0.0687; ped −0.0671; intra −0.0102",
      "recomputed": "−0.1580; −0.1432; −0.0772; +0.0687; −0.0671; −0.0102",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "阶段2 模型A R²/MAE/β",
      "reference": "0.3502 / 10.12 / 26.20 + 0.6525·va1",
      "recomputed": "0.3502 / 10.12 / [26.2025, 0.6525]",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "阶段2 模型B R²/MAE/ΔR²/系数",
      "reference": "0.3823 / 9.83 / +0.032 / [10.88,0.5797,−1.697,25.96,0.7184,−1.018,−3.290,−36.52]",
      "recomputed": "0.3823 / 9.83 / +0.0321 / [10.8833,0.5797,−1.6971,25.9622,0.7184,−1.0179,−3.2904,−36.5218]",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "阶段2 模型B' log1p R²/MAE",
      "reference": "0.3826 / 9.83",
      "recomputed": "0.3826 / 9.83",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "阶段3 4,630行/926眼×5/无缺失/无inj_num/22列",
      "reference": "4,630 / 926×5 / 0 / 无 / 21原列+visit",
      "recomputed": "4630 / 926×5 / 0 / 无inj_num / 22列(含无名索引)",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "阶段3 visit1–5 time中位与范围",
      "reference": "0/28/56/112/364; 0–244/20–272/48–308/82–350/300–420",
      "recomputed": "0/28/56/112/364; 一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "阶段3 OLS va5~va1+va4 R²/MAE/β",
      "reference": "0.6502 / 7.01 / 7.590+0.0844·va1+0.8107·va4",
      "recomputed": "0.6502 / 7.01 / [7.5899,0.0844,0.8107]",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "阶段3 加6基线体积 R²/ΔR²; 仅va4 R²/MAE",
      "reference": "0.6559/+0.0057; 0.6470/7.07",
      "recomputed": "0.6559/+0.0057; 0.6470/7.07",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "阶段3 眼内相邻Δ Spearman (n=3704)",
      "reference": "srf −0.1645; irf −0.1469; shrm −0.1287; ped −0.1096; rpe −0.0728; intra +0.0291",
      "recomputed": "−0.1645; −0.1469; −0.1287; −0.1096; −0.0728; +0.0291",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "阶段3 四访视对增量OLS R²/MAE/最大|ρ|",
      "reference": "0.0317/7.29/0.1597(srf); 0.0097/5.41/0.0984(ped); 0.0277/4.85/0.1039(ped); 0.0293/7.09/0.0945(irf)",
      "recomputed": "同值全部一致（ρ 符号：srf/ped/irf 均为负，绝对值为所列）",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "源 _change 列 = 文件相邻行差分（跨眼）",
      "reference": "va_change 与 vol_*_change 首访890/926与923–925/926非0; 眼内匹配 va 89/3704, visit5 20/926",
      "recomputed": "全文件相邻行匹配 4629/4629; 首访 890/926 与 923–925/926; 眼内 va 89/3704; visit5 20/926",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "误用源 _change 列虚假相关 SHRM −0.357 / RPE +0.244",
      "reference": "SHRM −0.357, RPE +0.244",
      "recomputed": "vol_shrm_change −0.3571, vol_rpe_change +0.2442 (visit2–5)",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "1眼 visit4/5 time 同为350天",
      "reference": "1 eye, 350/350",
      "recomputed": "1 eye (43efbc3a-9015-11e8-bb87-08002700981b), 350/350",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "源 _change 与眼内差匹配行数 0–76/3704（provenance）",
      "reference": "0–76/3704",
      "recomputed": "严格1e-9容差 0–62/3704；1e-6容差最高 76/3704",
      "status": "mismatch",
      "source": "pack/provenance.md"
    },
    {
      "claim": "论文摘要 R² 0.63/MAE 7.2/增量 0.13/0.07 与 CC0 许可字段",
      "reference": "据 zenodo 摘要 / Dryad API 与 Zenodo metadata",
      "recomputed": "题包内无 zenodo_record.json / Dryad 元数据，README.rtf 未含许可或作者字样，无法离线核验",
      "status": "unchecked",
      "source": "pack/stages/3/public/docs/README.rtf"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_variants.py",
    "audit/check_details.py"
  ],
  "limitations": "仅用标准库（csv/math）实现 Spearman（并列取平均秩）与 OLS（正规方程高斯消元），未使用 numpy/statsmodels 交叉验证，但结果与参考答案四舍五入后逐位一致；R² 为样本内（无交叉验证/无调参），仅复算参考答案口径；源数据 dataframe.csv、Dryad/Zenodo 元数据与论文摘要均不在 pack 内，许可（CC0-1.0）、记录号与论文报告值（0.63/7.2/0.13/0.07）无法离线独立核实，只能核对 provenance 表述一致性；未做显著性检验/p 值复核（参考答案亦未报告 p 值）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-255aeb3e7077bc6586ec9fd7884e559cb1bbac35538394119a32fd82c3df246a`
- 科研协作设计专家：`local-f7d30ecdf4df447737cdd950e65684423343d18e63ef7f591ff53180a4248d00`
- 证据审计专家：`local-faf4bdf6fa3dd98030d9a45dec913a3e27706d197b42d7a0ccb403d130540e62`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2027-01-01 说“开始执行计划”，批准 plan5.0 的 29 条自动化 Roll 题包
- 时间：2027-01-01T22:51:31+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
