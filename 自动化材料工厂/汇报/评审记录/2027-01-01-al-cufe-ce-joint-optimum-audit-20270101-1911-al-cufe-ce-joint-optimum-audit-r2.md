# 题包评审报告：al-cufe-ce-joint-optimum-audit / 20270101-1911-al-cufe-ce-joint-optimum-audit-r2

- 轮次：r2 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T19:13:59+08:00 · 完成：2027-01-01T19:13:59+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 68.75 | revise | 题包选题真实、分层克制、单位与双来源核对基本可靠，但 x=0 曲线在 363 °C 有未识别的 ~1.95 µm 阶跃（直接左右 30–500 降幅与 30–400 排序）、关键排序裕量小于自定容差，且阶段 2 题面泄露参考反例数值，需修订后再用。 |
| 科研协作设计专家 | 95.0 | revise | 阶段递进、新证据驱动纠偏与验收可检查性均属优秀，唯 CTE 温度轴未固定而验收按 ±0.5 ppm/K 卡值，需在 acceptance/goal 中钉死 Tr_C 后再定稿。 |
| 证据审计专家 | 92.5 | pass | 参考答案的全部核心数值（CTE 两套口径、XRD 峰强比、DSC 升温支特征与合并伪值、硬度统计与 3-循环错位）均已用独立脚本从公开 CSV 逐项复现，引用、许可与不确定性说明充分，仅存若干派生数字的口径/舍入级小瑕疵，不影响任何结论。 |

- **总分：85.42 / 100**（三角色等权平均，最低角色 68.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题来自真实的 RSOS 210584 / Dryad 数据集，可证伪：x=1 是否为 CTE 与硬度的联合最优，以及 XRD/DSC 的相指纹能否支撑“Al13Ce2Cu13 弥散 + I 相分数最大 + β 相最少”的机制。题包没有把“I 相分数最大”“43.9°=β / 45.2°=I”这类没有得到数据支撑的归属当成事实，反而在任务、goals 和参考答案中明确把它们列为不能支撑的结论；成分体系（吸铸 Al63Cu25Fe12 + x at% Ce）、相名（I/β/Al13Ce2Cu13）和测量手段（TMA/DSC/XRD/纳米压痕）都与领域常识一致，未发现明显科学错误。 | pack/task.md#背景与核心问题; pack/task.md#硬约束; pack/private/reference.md#4 分层结论; pack/provenance.md#论文/数据集 |
| 量纲、单位与条件 | 25 | 3 | 单位与量纲基本完整且正确：at%、µm、°C、ppm/K、W/g、counts、2θ、µN、nm²、GPa 均已写明，H[GPa]=Pmax[µN]/area[nm²]×1000 换算正确，逐行核对 hardness_indents.csv（如 0 号第 1 点 4999.0245/3006397.7×1000=1.6628）一致；DSC 明确区分 Ts（样品温度）与 Tr（程序温度），并要求改用 Ts；给出了 20 °C/min、Ar、~30 mg、Cu Kα λ=0.1542 nm、4°/min、25 °C、Pmax≈5000 µN、n=6 等条件。扣分项：(1) TMA 标距 L0 未记录，参考答案却默认取 2 mm（对 φ2×5 mm 样品沿长轴测量时，常规应为 5 mm），且用“论文报告量级 ~14.7 ppm/K”反推；该数值不在公开数据中，属于题包自定的“不得引用外部数值”规则之外的依据，仅报告 ×0.4 的敏感性；(2) 压痕条件缺压头型号/载荷函数/保载时间/点间距，DSC 缺坩埚/基线信息；(3) A2 称“Tr 整体高 3–8 °C”，实测 dsc_raw 中 x=0 index 1980：Tr=1060.0、Ts=1050.58（差 9.4 °C），高温端超出该范围。 | pack/stages/1/goal.md#公开数据/测量条件; pack/stages/1/public/data/data_contract.md#cte_raw; pack/stages/3/public/data/data_contract.md#H 与 Pmax/area 自洽; pack/stages/3/public/data/hardness_indents.csv; pack/private/reference.md#1 阶段 1 参考答案（L0 取 2 mm 与 ~14.7 的依据）; pack/acceptance.md#A2 |
| 对照与可比性 | 25 | 2 | 题包正确要求拆分 CTE/DSC 升温-降温支、按 Ts 分析 DSC、硬度双来源交叉核对且不得默配，并指出 x=0.1 异常、x=0.5 缺测、硬度标签 3-循环错位。但可比较性仍有实质缺陷：(1) 把 x=0 当作“可信成分”，而 cte_raw 的 x=0 曲线在 Tr 363.25→363.5 °C 存在一个 0.3 K 内 ~1.95 µm 的阶跃（1802.71→1804.18→1804.66 µm，为 30–500 °C 总膨胀 14.79 µm 的 13%），x=1 与 x=2 同区间平滑（2 K 内 +0.06/+0.05 µm）；该阶跃会直接抬高 x=0 在 30–400 和 30–500 窗口的 CTE，使跨成分比较不可比，但参考答案和验收未识别、未处理；(2) 被当作关键结论的排序差异远小于题包自定的 ±0.5 ppm/K 容差：x=1 与 x=2 在 30–300 仅差 0.08 ppm/K（13.88 vs 13.96），在 30–400 仅差 0.07 ppm/K（14.19 vs 14.12），且 data_contract 允许 CTE 用 Tr_C 或 Ts_C（我在数据上抽查两轴会把斜率移 ~3%），足以翻转排序；(3) 未说明压痕试样与 TMA/DSC 试样是否同为铸态或经同一热历史。 | pack/stages/1/public/data/cte_raw.csv（x=0 行 4888–4901 的 1802.71→1804.66 µm 阶跃；x=1 行 11742/11694、x=2 行 25422/25374 同区间平滑）; pack/stages/1/public/data/data_contract.md#报告须写明哪一列作温度轴（Tr 或 Ts 均可）; pack/acceptance.md#B5; pack/private/reference.md#1 阶段 1 参考答案; pack/stages/3/goal.md#测量条件 |
| 数据与结论一致性 | 25 | 2 | 能复核的部分与数据一致：XRD 43.9°/45.2° 峰位与强度（x=0 为 43.86°/1134 与 45.22°/734，比值 1.545；x=1 为 43.82°/703 与 45.20°/781，比值 0.900）与 43.9–45.2 的顺序极值吻合；硬度逐行自洽，且文件标签均值与 paper_reported_hardness.csv 的 3-循环错位是精确相等的（1.939/2.105/3.952），核对无误；DSC 的 Tr–Ts 差与 index 0–2550 升温段结构核对无误。问题在于几条关键结论不能被题包中的真实数据稳健支持：(1) 头号数字“x=1 在 30–500 比 x=0 低 12.3%（合并 16.8%）”以及“30–400 起 x=2 反超”依赖 x=0 在 363 °C 的未标注 1.95 µm 阶跃；扣除该阶跃后 x=0 30–500 约 14.0–14.4 ppm/K（与 x=1 的 14.54 基本持平，降幅基本消失），30–400 约 13.2–13.9 ppm/K（反而最低，x=2 并未反超）；(2) “x=1 在 30–300/30–400 最低”的裕量只有 0.5–0.6%，低于验收要求自身的 ±0.5 ppm/K 容差，也低于 Tr/Ts 轴选择带来的 ~3% 变化；(3) 我用抽样点做 OLS 得 x=0 30–100 ≈13.45、30–300 ≈14.1、30–400 ≈16.1，与参考值 13.74/14.38/15.65 相差 0.2–0.5 ppm/K，参考答案所声明的“线性拟合”给不出这些精确值，说明用它支撑 0.05 ppm/K 级的排名差异不成立；(4) 参考答案引用论文 CTE ~14.7 ppm/K（公开数据中不存在）作为 L0=2 mm 的依据，与 A3 自相矛盾。未见编造，但存在关键结论被数据伪影与超容差排序支配的问题。 | pack/private/reference.md#0 一句话答案（12.3%/16.8%、30–400 起 x=2 更低）; pack/private/reference.md#1 阶段 1 参考答案（L0 与 ~14.7）; pack/acceptance.md#B5 |

关键问题：
- [major] x=0 的 TMA 曲线在 Tr≈363.3 °C 有 0.3 K 内 ~1.95 µm 的阶跃（占 30–500 °C 总膨胀 13%），x=1/x=2 同区间无此突变。题包把 x=0 当作可信成分、只标注 x=0.1 异常，导致 x=0 的 30–400/30–500 CTE 被伪影抬高，进而支撑了“x=1 比 x=0 低 12.3%/16.8%”和“30–400 起 x=2 反超”的说法。（证据：pack/stages/1/public/data/cte_raw.csv 第 4893–4901 行：0,3999,359.0950,363.2500,1802.7100 → 0,4000,359.1770,363.3330,1804.1800 → 0,4002,359.3480,363.5000,1804.6400；对照 1 号 1691.22→1691.28（362→364 °C）、2 号 1723.63→1723.68。reference.md#1 与 acceptance.md#B5 未提及。；建议：在阶段 1 的参考答案和验收中识别并量化该阶跃，按分段稳健拟合或剔除该点后重算 x=0 各窗口 CTE；若剔除后排序改变，则把 30–400/30–500 的排序表述为不可分辨，并删除依赖该伪影的 12.3%/16.8% 降幅结论，或明确标注为受伪影影响的上限。）
- [major] 验收要求的排序结论裕量（x=1 vs x=2 在 30–300 差 0.08 ppm/K，30–400 差 0.07 ppm/K；合并口径 x=1 vs x=2 在 30–500 差 0.13 ppm/K）小于题包自定的 ±0.5 ppm/K 数值容差，且 data_contract 明确允许 CTE 选用 Tr_C 或 Ts_C，两轴会使斜率变化约 3%，足以翻转这些排序；这会把做题正确但窗口/温度轴略有差异的答卷判为不合格。（证据：pack/private/reference.md#1 表（13.88 vs 13.96；14.19 vs 14.12；13.79 vs 13.92）；pack/stages/1/public/data/data_contract.md 行 11（Tr_C 或 Ts_C 均可但须说明）；pack/acceptance.md#B2/B3/B5。；建议：将排序类要求的容差放宽到与方法不确定度一致（例如 ±0.5 ppm/K 内视为并列），或把具体排序改为“报告两套口径并承认 30–300/30–400 在不确定度内不可分辨”；同时固定 CTE 温度轴口径（如规定只用 Tr_C）。）
- [major] 阶段 2 的公开 goal.md 直接泄露了私有参考中的计算结果（合并两支后 x=1 在 940–1010 °C 窗口最小 1009.9 °C、基线差 0.4–0.6 W/g），这恰是验收 C5 要求做题者自行发现的反例数值，属于把参考值写进题面。（证据：pack/stages/2/goal.md 行 23–24 与 pack/acceptance.md#C5、pack/private/reference.md#2.2“典型陷阱”完全一致（1009.9 °C、0.4–0.6 W/g）。；建议：删除 goal.md 中的具体数值，只保留“禁止合并升/降温支、可在报告中给出合并口径的反例”这一方法要求，让做题者自行复算伪值。）
- [minor] 答案用“论文报告量级 ~14.7 ppm/K”来论证 L0 取 2 mm，该数值不在公开数据中（task.md 只说论文报告 x=1 的 CTE 最低，未给数值），与题包自定的“不得引入公开数据之外数值”的约束不一致。（证据：pack/private/reference.md#1 阶段 1 参考答案“取 2 mm 时 x=0 的 30–100 为 13.74 ppm/K，与论文报告量级（~14.7）相符”；pack/task.md#硬约束第三条；pack/stages/1/goal.md 行 12–13。；建议：删除该外部数值依据，改为仅以 L0 未记录、取 2 mm 与 5 mm 的 ×0.4 敏感性以及排序与 L0 无关来陈述；若要引用论文 CTE，需把该数值作为带出处标注的第二来源放入公开阶段文件。）
- [minor] A2 称用 Tr_C 得到的温度“整体高 3–8 °C”，但数据在高温端差值达 ~9.4 °C；另外硬度缺压头型号、载荷函数、保载时间、点间距，DSC 缺坩埚信息。（证据：pack/stages/2/public/data/dsc_raw.csv x=0 index 1980：Tr=1060.0，Ts=1050.58（差 9.4 °C）；index 2549：Tr=1249.67，Ts=1242.72（差 7.0 °C）；pack/stages/3/goal.md 行 10–11；pack/acceptance.md#A2。；建议：将差值表述改为“3–9 °C（随温度升高增大）”并在阶段 3/2 的测量条件中补齐压痕载荷函数、保载时间与 DSC 坩埚/气氛流量等元数据，或明确说明 readme 未提供。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段的递进关系属于“每阶段增加一种测量模态，并且要求推翻上一阶段的判断”，并非同一问题换参数重做：阶段 1 只有 CTE（4 个可测成分，缺 x=0.5），只能回答“能否择优”；阶段 2 引入 5 个成分的 DSC/XRD 相指纹，把问题从“热膨胀最小”升级为“相组成指纹是否有同向极值”；阶段 3 再加入独立性能端（压痕硬度与论文第二来源），把问题收敛为“联合最优能下到哪一层”。每一阶段的目标与交付物都随之变化（阶段 3 goal 明确要求三张表与“支持/一致但非证明/不能支撑”分节），不存在阶段重复。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 4 | 新证据确实会触发纠偏与下一步研究方向的改变：阶段 1 发现只有 3 个可信成分（x=0.1 异常、x=0.5 缺测），因此无法定位机制，并给出了需要重测的具体方向；阶段 2 补上 x=0.5 后反而发现 DSC 的三类指纹极值都在 x=0.5，而 x=1 不在 DSC 上取极值，这推翻或大幅削弱了“x=1 相组成极值”的假设，只剩 XRD 强度比支撑，从而迫使阶段 3 引入独立性能端；阶段 3 又暴露硬度文件标签与论文值在 0.1/0.5/2 上构成 3-循环置换，直接否定了“x=2 硬度最低”这类可下结论的配对。此外，升/降温支与 L0 的处理口径会使 30–400 以上“谁最低”翻转，这也迫使研究者显式承认口径依赖。 | pack/private/reference.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 可交互完成性 | 20 | 4 | 所需数据全部以小型 CSV 形式提供（cte 28252 行、dsc 25505 行、xrd 19780 行、硬度 30 行、论文硬度 5 行），只需 Python/pandas 即可在有限轮次内完成：阶段 1 做线性拟合与分支拆分，阶段 2 做导数/移动平均/窗口极值/峰强比，阶段 3 做分组均值与逐行自洽校验；方法与窗口（30–100…30–500 五个窗口、650–710/850–900/940–1010、31 点平滑、Ts_C 与升温支）都已在各阶段 goal 中写明，容差在 acceptance 中明确，交付物只要求三份 md 加脚本。工作量合理，不需要外部数据或专用工具。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/1/public/data/data_contract.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 3 | 验收条件非常可检查：每条都有具体文件/表/数值与容差（CTE ±0.5 ppm/K、DSC ±1.5 °C、XRD ±0.1°/±2 counts、比值 ±0.02、H ±0.02 GPa），还要求 n、L0、窗口、Ts_C 而非 Tr_C、升温支等定义，以及“≥3 项不能支撑”“≥3 项未解决张力”这类可计数的报告内容要求，并附结构校验 E1/E2。扣分点：CTE 温度轴没有在 goal 或 acceptance 中明确规定，而 `pack/stages/1/public/data/data_contract.md` 明确写“用 Ts_C 亦可但须说明”，参考解使用 Tr_C，B2/B3 却按 ±0.5 ppm/K 卡数值；使用 Ts_C 的 Agent 可能因斜率衰减而超出容差而被误判。另有 E1/E2 引用了 `../../bin/factory` 与 `evidence/verify_public.py`，这两者不在题包的 `public/` 内，科研 Agent 无法自检。 | pack/acceptance.md; pack/stages/1/public/data/data_contract.md; pack/private/reference.md |
| 题目区分度 | 15 | 4 | 题目本身有很强的识别度：它要求回答“1 at% Ce 是否为 CTE 与硬度的联合最优”，并且要在“数据能支撑到哪一层”上做分层判定，同时叠加了多个不易复现的真实数据陷阱（CTE 缺 x=0.5、x=0.1 位移基线异常且依赖未记录的 L0、CTE/DSC 升降温两支持续存在、合并后产生伪极小 1009.9 °C、硬度文件名与论文值 3-循环错位），因此它不是常规曲线拟合题；即使复用同一批 Al-Cu-Fe-Ce 原始数据，核心问题也从机制叙述转为联合最优审计与来源可信度裁决，不属于只换参数或换窗口的重复题。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md; pack/acceptance.md |

关键问题：
- [major] CTE 的温度轴未在题面或验收中写死，但数据契约明确允许用 Ts_C，而验收 B2/B3 用 ±0.5 ppm/K 校验按 Tr_C 拟合出的数值；用 Ts_C 做回归会因样品温度滞后/噪声产生斜率衰减，正确遵循契约的 Agent 可能被判错。（证据：pack/stages/1/public/data/data_contract.md 第 9–11 行；pack/stages/1/goal.md 第 20–22 行；pack/acceptance.md B2/B3；建议：在 stages/1/goal.md 第 2 问与 acceptance B2 中显式规定 CTE 拟合用 Tr_C（或对 Tr_C/Ts_C 两种口径各给一组容差），使口径与判定一致。）
- [minor] 阶段 2 的 goal 直接给出了本应由研究者自己发现的陷阱数值（合并两支时 x=1 在 940–1010 窗口给出 1009.9 °C 的降温支伪值），使“识别峰检测陷阱”任务的探索价值降为对照验证。（证据：pack/stages/2/goal.md 第 23–24 行；pack/acceptance.md C5；建议：goal 中只保留“合并两支会因 0.4–0.6 W/g 基线差制造伪窗口极值，必须避免并在报告中作为反例”的方法提示，删除 1009.9 °C 与具体窗口结果，让 C5 的数值由 Agent 自行算出。）
- [minor] 参考答案 §3.3 的联合表把 x=0/1/2 的 CTE 写成 16.57/13.79/13.92（合并两支口径）而表头只写“CTE 30–500 ppm/K”，未标口径，与同文档 §1 强调的“30–500 谁最低对口径翻转”以及验收 D4 要求的双口径表述存在被误读的风险。（证据：pack/private/reference.md §3.3 与 §1 第 44–45 行；pack/acceptance.md D4；建议：在该表表头标注“30–500（合并口径，对照；升温支为 16.57/14.54/13.92）”或在表内并列两列。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 所有核心数值均能由公开 CSV 独立复现：CTE 四个成分在升温支五个窗口与合并口径两套数值（x=0/0.1/1/2 30-100=13.74/42.00/12.57/13.29；30-500 升温支=16.57/47.45/14.54/13.92，合并=16.57/44.92/13.79/13.92）、x=1 vs x=2 的 30-400/30-500 优劣翻转、x=0.1 位移基线 5428.59–5472.97 µm、XRD 五个成分峰位/强度/比值 1.545/1.585/0.981/0.900/1.447、DSC 升温支全部特征温度（含合并后 x=1 1009.9 °C 伪极小、升温支 974.4 °C、弱极小 1017.9 °C）、硬度 1.610/1.939/2.105/5.388/3.952±SD、H=Pmax/area×1000 自洽（最大偏差 5.5e-6 GPa）、文件标签与论文 3-循环错位与 3.35× 均一致。少数派生数字有小的不一致：x=0.1 slope 比值 2.4–3.3× 实为合并口径（按参考答案自称的升温支口径应为 2.9–3.4×）；30-500 升温支比差实为 −12.25%（写作 −12.3%）；DSC 升温支点数实为 2551（写 2552）；“两支基线差 0.4–0.6 W/g”仅在 x=1 高温成立。核心结论不受影响。 | pack/stages/1/public/data/cte_raw.csv; pack/stages/2/public/data/xrd_raw.csv; pack/stages/2/public/data/dsc_raw.csv; pack/stages/3/public/data/hardness_indents.csv; pack/stages/3/public/data/paper_reported_hardness.csv; audit/verify_reference.py; audit/probe.py; audit/probe2.py |
| 引用可追溯 | 25 | 4 | 每个数值均可定位到具体文件、成分、列名、窗口与分支（Tr_C 拟合、Ts_C 作 DSC 温度轴、650–710/850–900/940–1010 窗口、中心差分 ±10 点、31 点平滑、43.3–44.4° 与 44.8–45.8° 窗口）。细节瑕疵：x=0.1 升温支“index 0–403”实际是表行位置，index 列值为 0–2821（步长 7）；DSC 升温支行数写 2552 实为 2551。不影响可追溯性。 | pack/stages/1/public/data/cte_raw.csv; pack/stages/2/public/data/dsc_raw.csv; audit/probe.py |
| 数据完整性 | 20 | 4 | 行数全部复核一致：CTE 28252（6840/892/13680/6840，缺 x=0.5）、DSC 5×5101=25505（升温段 2551 点、降温段 2550 点）、XRD 5×3956=19780、硬度 30 行、论文表 5 行。单位与列含义与 data_contract 一致；分支拆分（x=0/x=2 单调，x=0.1/x=1 含降温支）已独立确认；x=0.1 被抽稀（Tr 步长 1.1667 °C，30–100 仅 61 点）已复现；未发现重复值或异常缺测；缺失的 x=0.5 CTE 已明确标注。 | pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py; audit/probe.py |
| 来源与许可 | 15 | 4 | provenance.md 给出论文标题/DOI（10.1098/rsos.210584，RSOS 2021）、数据集 Dryad DOI 10.5061/dryad.c866t1g6f 与 Zenodo record 4757483（concept 4757482）、作者全名与单位、发布日期与 revision、许可 CC0-1.0、access_right open，并逐文件说明派生变换与“数值未改”。论文报告硬度表明确标注为论文转录的第二来源而非 Zenodo 数值。小瑕疵：未显式写出 RSOS 论文的许可/URL。 | pack/provenance.md; pack/stages/3/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 非常充分地说明了不确定性：L0 未记录导致 2 mm/5 mm 差 2.5×；x=0.1 异常性依赖 L0 且需重测；x=0.5 CTE 缺失；硬度 3-循环错位无法由数据集裁决；DSC 升温/降温合并伪值；CTE 口径翻转导致排序敏感；仅 3 个可信 CTE 成分、单曲线、n=6 压痕离散大、无误差传播；单列 6 项“数据不能支撑”并明确不采信机制猜测（Al13Ce2Cu13 弥散/I 相分数/晶粒细化）。 | pack/private/reference.md |

关键问题：
- [minor] x=0.1 的 slope 范围（0.0663–0.0898 µm/K）与“是其余成分 2.4–3.3×”按合并两支口径算出，与同节“拟合只用升温支”的口径不一致；升温支下 x=0.1 30-500 slope=0.0949 µm/K，其余 0.0278–0.0331，比值 2.9–3.4×。（证据：audit/probe2.py 输出：x=0.1 merged 30-500 slope=0.08984（30-100=0.0662），rise 30-500 slope=0.09490；合并口径各窗口比值 2.41–3.25；建议：写明该倍数所用的分支口径，或改报升温支口径（0.0949 vs 0.0278–0.0331，2.9–3.4×）。）
- [minor] 30–500 升温支 x=0→x=1 的相对变化算得 −12.248%，参考答案写作 −12.3%。（证据：audit/probe2.py: rise x0=16.5691 x1=14.5398 pct=-12.248%；建议：改为 −12.2%（或写 −12.25%）。）
- [minor] DSC 升温支点数写作 2552，实际 index 0–2550 含端点为 2551 点；x=0.1“index 0–403 为升温支”使用的是表行位置而非 index 列值（该段 index 列为 0–2821，步长 7）。（证据：audit/verify_reference.py 输出 n_rise=2551；dsc_raw.csv index 2550 处 Tr=1250.000（峰值）、2551 处 Tr=1249.670；cte_raw.csv x=0.1 index 步长恒为 7；建议：写“index 0–2550 共 2551 点”；x=0.1 改述为“行 0–403（index 0–2821）”。）
- [minor] “升/降温两支热流基线相差 0.4–0.6 W/g”仅对 x=1 在高温段（~1150–1230 °C 差值 0.36–0.68 W/g）成立；其余成分同温差值多为 0.02–0.33 W/g。（证据：audit/probe.py、audit/probe2.py rise-fall hf diff 输出；建议：限定为“x=1 高温段基线差可达 0.4–0.7 W/g”，或改为定性描述“两支存在明显基线偏移”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "CTE 行数 28252（6840/892/13680/6840），缺 x=0.5",
      "reference": "28252",
      "recomputed": "28252（6840/892/13680/6840）",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "升温支 30-500 CTE（x=0/0.1/1/2）",
      "reference": "16.57 / 47.45 / 14.54 / 13.92",
      "recomputed": "16.569 / 47.451 / 14.540 / 13.924",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "合并口径 30-500 CTE（x=0/0.1/1/2）",
      "reference": "16.57 / 44.92 / 13.79 / 13.92",
      "recomputed": "16.569 / 44.919 / 13.787 / 13.924",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "升温支 30-100 CTE（x=0/0.1/1/2）",
      "reference": "13.74 / 42.00 / 12.57 / 13.29",
      "recomputed": "13.74 / 42.00 / 12.57 / 13.29（n=841/61/841/841，R²=0.995/0.999/0.997/0.998）",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "合并 30-100 CTE 与 R²",
      "reference": "x=0.1 33.12(R²=0.253), x=1 11.96(R²=0.254)",
      "recomputed": "33.12(0.253), 11.96(0.254)",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "30-400 起升温支 x=2 反超 x=1",
      "reference": "30-400: 14.12 vs 14.19；30-500: 13.92 vs 14.54",
      "recomputed": "14.124 vs 14.190；13.924 vs 14.540",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "x=0.1 位移范围 ~5429–5473 µm vs 其余 1680–1810",
      "reference": "5428.59–5472.97 vs 1680.49–1810",
      "recomputed": "5428.59–5472.97 vs x=0 1793.39–1809.79, x=1 1680.49–1696.09, x=2 1714.31–1728.64",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "x=0.1 slope 是其余 2.4–3.3×",
      "reference": "0.0663–0.0898 vs 0.0239–0.0331 → 2.4–3.3×",
      "recomputed": "合并口径 0.0662–0.0898 vs 0.0239–0.0331 → 2.41–3.25×（成立）；升温支口径 0.09490 vs 0.0278–0.0331 → 2.9–3.4×（不成立）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "x=1 vs x=0 30-500 升温支变化 −12.3%",
      "reference": "-12.3%",
      "recomputed": "-12.248%（应写 −12.2%）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "合并 30-500 x=1 相对 x=0 变化 −16.8%",
      "reference": "-16.8%",
      "recomputed": "-16.79%",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "x=0.1 30–100 仅 61 点，Tr 步长 ~1.167 °C",
      "reference": "61 点，1.167 °C/行，7× 抽稀",
      "recomputed": "61 点，步长 1.1667 °C，index 步长 7（相对其他成分 Tr 步长 0.0833 为 14×）",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "XRD 43.9°/45.2° 峰位与强度",
      "reference": "43.86/43.90/43.86/43.82/43.94, 1134/1980/1460/703/1143; 45.22/45.24/45.24/45.20/45.26, 734/1249/1488/781/790",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/xrd_raw.csv"
    },
    {
      "claim": "XRD I43.9/I45.2 比值",
      "reference": "1.545 / 1.585 / 0.981 / 0.900 / 1.447",
      "recomputed": "1.545 / 1.585 / 0.981 / 0.900 / 1.447",
      "status": "matched",
      "source": "pack/stages/2/public/data/xrd_raw.csv"
    },
    {
      "claim": "DSC 低-T 最陡点（升温支 650–710）",
      "reference": "677.7 / 681.7 / 689.5 / 678.3 / 678.0 °C",
      "recomputed": "677.7 / 681.7 / 689.5 / 678.3 / 678.0 °C",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "DSC I 区（850–900）窗口最小与平滑局部极小",
      "reference": "875.3/878.9/885.8/878.5/880.5；873.7/876.9/884.8/878.9/880.5",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "DSC β 区（940–1010 升温支）窗口最小",
      "reference": "969.1 / 960.3 / 984.5 / 974.4 / 976.8 °C",
      "recomputed": "969.1 / 960.3 / 984.5 / 974.4 / 976.8 °C",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "DSC β 区平滑局部极小（930–1040）",
      "reference": "968.2 / 959.0 / 983.2 / 975.5 / 976.8，x=1 弱极小 ~1017.9",
      "recomputed": "完全一致，x=1 另见 1017.9 °C",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "DSC 合并两支时 x=1 940–1010 窗口最小为 1009.9 °C",
      "reference": "1009.9 °C",
      "recomputed": "1009.86 °C（index 3255，降温支）",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "DSC 升温支点数 2552",
      "reference": "2552 点（index 0–2550）",
      "recomputed": "2551 点（index 0–2550 含端点）",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "DSC 两支基线差 0.4–0.6 W/g",
      "reference": "0.4–0.6 W/g",
      "recomputed": "x=1 高温 0.36–0.68 W/g；其余成分多数 0.02–0.33 W/g",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "硬度复算（H 均值±样本 SD, n=6）",
      "reference": "1.610±0.247 / 1.939±0.493 / 2.105±0.197 / 5.388±1.124 / 3.952±0.443",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/hardness_indents.csv"
    },
    {
      "claim": "H≈Pmax/area×1000 最大偏差 <1e-4 GPa",
      "reference": "<1e-4 GPa",
      "recomputed": "5.5e-6 GPa；Pmax 均值 4999.0–4999.1 µN",
      "status": "matched",
      "source": "pack/stages/3/public/data/hardness_indents.csv"
    },
    {
      "claim": "硬度两来源 3-循环错位",
      "reference": "论文0.1=文件0.5(2.105)，论文0.5=文件2(3.952)，论文2=文件0.1(1.939)；x=0、x=1 一致",
      "recomputed": "完全一致（最近邻匹配，残差 ≤2e-4 GPa）",
      "status": "matched",
      "source": "pack/stages/3/public/data/paper_reported_hardness.csv"
    },
    {
      "claim": "H(x=1)/H(x=0)=3.35×",
      "reference": "3.35×",
      "recomputed": "3.347×",
      "status": "matched",
      "source": "pack/stages/3/public/data/hardness_indents.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe.py",
    "audit/probe2.py"
  ],
  "limitations": "仅能核对 pack/stages/*/public/ 下的派生 CSV，无法访问原始 source_data/*.txt/*.et 与 SHA256SUMS 验证派生过程未改数值（依赖 provenance 声明）；无法联网核对论文 DOI 与 paper_reported_hardness.csv 的转录准确性；L0=5 mm 的数值仅按线性缩放（×0.4）确认，未重新拟合；DSC 平滑/导数算法按参考答案描述实现，若其平滑边界处理细节不同可能有 ±0.2 °C 级差异。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-5601c20c47bd9b83c66fe19a27dca6863a93fb524a5f2b8d0021eb71d70d7591`
- 科研协作设计专家：`local-8ff328b9b510e855fd443a8fad43994a2b5a8f181099359bf8cddd956c54028f`
- 证据审计专家：`local-1a86cc643ffbd5851f8300c1f8650310bd18e35373be853b65cc9e09a45e973b`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
