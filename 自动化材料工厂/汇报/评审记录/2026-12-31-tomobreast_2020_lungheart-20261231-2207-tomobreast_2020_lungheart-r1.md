# 题包评审报告：tomobreast_2020_lungheart / 20261231-2207-tomobreast_2020_lungheart-r1

- 轮次：r1 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:08:34+08:00 · 完成：2026-12-31T22:08:34+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 题包基于真实公开队列，假设可证伪、混杂与测量构成问题处理得当、结论保守且被数据支持，仅存肺功能量纲未标注、fAE 比例分母层级与首末变化的随访时长/Time<0 可比性等次要瑕疵。 |
| 科研协作设计专家 | 86.25 | pass | 三阶段由剂量-反应混杂→预设 2020 前基线→区分 2020 信号与测量构成自然递进，新证据（2018 同类型下移、配对与横断面矛盾、2021 回落、死亡无超额）确实能改变结论，验收数值与产物高度可检查；仅存趋势残差与“有测量患者”口径未公开固定等次要问题。 |
| 证据审计专家 | 88.75 | revise | 参考答案的绝大部分数字、趋势、行数与配对口径都能用独立脚本从公开 CSV 逐位复现，局限与不可识别性也说明得充分；但阶段 1 声明“死亡本阶段不可见”与阶段 1 公开数据自带的 Died 列（10 例）及阶段 1 README 矛盾，需要修正，另外趋势残差与重复行的计算口径未写明。 |

- **总分：87.5 / 100**（三角色等权平均，最低角色 86.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：以公开前瞻队列（TomoBreast，Zenodo 5919956，Cancers 2022;14(24):6241）检验“2020 年心肺下降/死亡增加是否为疫情年特异信号”，并明确把“不可识别”作为可接受结论。题目没有把 RTdose 当随机对照，反而要求学生识别 RTdose 与手术方式/技术/分次/分期/年龄的系统绑定；任务边界（无感染/检测/死因字段、仅方法学练习、不给个体临床建议）在 task.md 与三阶段 goal 中都写明，未见明显学科错误。 | pack/task.md#第3-13行; pack/private/reference.md#第16-19行; pack/stages/1/goal.md#任务3-4; pack/provenance.md#论文与数据 |
| 量纲、单位与条件 | 25 | 3 | 剂量（42/50/51/66 Gy，含低分次/常规与同步整合/序贯 boost 说明）、Time（距随机化天数，负值为随机前）、Year、LVEF（%）、fAE（1–5，5=无事件，越高越好）、fDY/fFA/fPA（0–100）均有定义且方向明确。不足：肺功能在 README 仅写“原始单位测量”，FVC/FEV1(L)、DLCO 均未在公开说明中给单位，参考答案对 DLCO 也只报数值（如 −1.20、−2.59）而无量纲，DLCO 的量级（13–17）在 mL/min/mmHg 与 mmol/min/kPa 两种惯例下方向含义相反，无法做临床解释；此外 Year 仅到年，无法与 2020 年疫情波次/测量月份对齐，Age 为带多位小数的随机化时年龄，未说明按年计。 | pack/stages/1/public/data/README.md#第25-41行; pack/stages/1/public/data/source_readme.txt#第41-55行; pack/private/reference.md#第23-30行; pack/stages/3/public/data/longitudinal_2020_2021.csv#第2-3行（仅 Year 列） |
| 对照与可比性 | 25 | 3 | 对照设计在该数据条件下做得相当扎实：并列给出未校正年度横断面、同人配对（两种口径：当年最后值 vs 当年均值，并说明口径不同结论不同）、以每例 2019 前线性趋势的残差（≥3 个测量年份）为主、用 2018 作内部波动参照并指出 2018 已出现同类 fAE 下移、给出 2018↔2019/2019↔2020 重叠人数与逐年行数/患者数、报告极端个案（LVEF 残差 +22.04/−17.96）影响均值，并说明 2021 回落与年龄的剂量组差异。仍有三处可比性缺口：(1) fAE <5 比例与年度均值以“测量行”为分母（2020 fAEHeart 46 行、fAELung 44 行，而有测量患者仅 71 人，同一患者可多行），报告未标注分母是行还是人；(2) 阶段 1/2 的“首末变化”按 Time 排序取首末，含 217 行 Time<0 记录且未校正各例随访时长差异（66 Gy 组年龄更大、死亡更多 9/44，随诊窗更短），跨剂量组直接比较变化幅度时不可比；(3) 2020 年死亡者“平均年龄 70.8 vs 60.8”用的是随机化时年龄而非死亡时年龄，且按剂量比较死亡数时未提年龄/分期差异的校正。 | pack/private/reference.md#第91-104行; pack/private/reference.md#第52-56行; pack/private/reference.md#第127行（Time<0 与重复行）; pack/stages/3/public/data/longitudinal_2020_2021.csv#第2-12行（2020 年 fAE 与 LVEF 分行记录）; pack/private/reference.md#第108-110行（死亡年龄为随机化时 Age） |
| 数据与结论一致性 | 25 | 4 | 结论与数据一致且明显保守：主结论止于“2020 横断面均值低于 2019、测量量骤降 220→134 行/96→71 人、同人配对 n=3–18 且方向不一致、趋势残差被极端值主导、2020 死亡 4 例与 2019 相同（无数量超额），故不支持疫情特异恶化/死亡超额的因果陈述”；未把未校正均值差写成因果，未外推，未给个体建议，并列出缺感染/检测/死因字段、PRO 2020 断档等下一步需求。我抽查核对了分段行数（2020=134、2021=168、2018=317）、4 个剂量组例数（42=23/50=21/51=35/66=44）与 2020 四例死亡者基线年龄（Nr16 71.3、Nr42 58.8、Nr45 78.6、Nr103 74.5，均值 70.82），与参考答案一致；verify_reference.py 覆盖行数、首末变化、年度 n/均值、<5 比例、2019→2020 配对与死亡计数的子集，数值口径自洽。仅存两处需注意：与论文“2020 年 5 例非癌症死亡”差 1 例（Nr 116 记 2021）及“非癌症”无法验证已明确标注；阶段 1 表格里仍列出各组死亡数（4/3/4/9）却标“本阶段不可见”，属私有参考答案的表述瑕疵，不影响公开题包结论。 | pack/private/reference.md#第112-120行; pack/private/verify_reference.py#第46-50、95-114、139-156行; pack/stages/3/public/data/longitudinal_2020_2021.csv（2020=134 行、2021=168 行）; pack/stages/1/public/data/baseline.csv#Nr16/42/45/103 行; pack/private/reference.md#第11-16行（阶段1表含死亡列） |

关键问题：
- [minor] 公开数据说明只写“肺功能原始单位测量”，未给出 FVC/FEV1 的单位（L）与 DLCO 的单位；参考答案报 DLCO 均值/变化时也无量纲，DLCO 在常见单位制下量级含义相反。（证据：pack/stages/1/public/data/README.md#第37行；pack/stages/1/public/data/source_readme.txt#第50行；pack/private/reference.md#第23-30行；建议：在公开 README 与 source_readme 引用处补注单位惯例（若源 README 未给，明确写“源数据未标注 DLCO 单位，仅按相对变化解读”），参考报告与验收表中 DLCO 一律标注“未标单位的原始读数/相对变化”。）
- [minor] fAE <5 比例与年度横断面均值以“测量行”为分母（2020 fAEHeart 46 行、fAELung 44 行，而有测量患者 71 人），同人多行会被重复计入，报告未说明分母层级，易与“患者比例”混淆。（证据：pack/private/reference.md#第62-73行、第78-86行；pack/stages/3/public/data/longitudinal_2020_2021.csv#第2-12行（同人多年/多行同一 fAE 值）；建议：在所有 <5 比例与年度均值处标注“分母=该年该变量测量行数（非患者数）”，并补一列患者级去重口径（每人当年取末值或最差值）供对照。）
- [minor] 阶段 1/2“每例首末变化”按 Time 排序取首末，含随机前（Time<0）记录且未校正各例随访时长差异；66 Gy 组年龄更大、死亡更多，随访窗更短，跨剂量组比较首末变化幅度不可比。（证据：pack/private/reference.md#第21-32行、第127行；pack/private/verify_reference.py#第55-65行；建议：在阶段 1/2 说明首末变化依赖随访时长（可给每例随访天数、按组中位数），或改用固定时间窗（如 2 年/5 年）内的变化并说明 Time<0 记录的处理方式。）
- [minor] 2020 年死亡者“平均年龄 70.8 vs 60.8”为随机化时年龄而非死亡时年龄；按剂量比较总死亡（4/3/4/9）时群体年龄与分期构成不同但未标注。（证据：pack/private/reference.md#第108-110行；pack/stages/3/public/data/baseline_full.csv#Age 与 YearLFU 列；建议：改称“随机化时年龄”，或用 Age + LengthFU/365.25 估算死亡时年龄并标注为近似；按剂量死亡数旁注明年龄/分期不均衡、未校正。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 三阶段各有独立的科学问题和决策出口：阶段 1 判断 RTdose 剂量-反应能否识别（混杂结论），阶段 2 在尚未见到 2020 数据时预先建立 2015–2019 年度基线与配对口径，阶段 3 用 2020–2021 与死亡字段做判定。递进不只是换参数：阶段 2 把问题从“剂量效应”重构为“测量构成 vs 同人变化”，阶段 3 再区分信号与构成变化。扣分点：阶段 2 任务 1 基本是阶段 1 首末变化的延长版（截至 2019 重算一次），阶段 1 的剂量-反应线索在阶段 3 只在死亡按剂量组与结论复述中轻微回收，未真正被新证据追问。 | pack/stages/1/goal.md (任务 3 判断剂量-反应因果是否成立); pack/stages/2/goal.md (任务 1 重算截至 2019 首末变化，与阶段 1 对照); pack/stages/2/goal.md (任务 4 预设 2020 对照基线，为阶段 3 铺路); pack/task.md (三阶段概述) |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增资料都能实质撼动上一阶段的工作假设。阶段 2 的 2018 年数据显示 fAEHeart/fAELung <5 比例 20.2%/24.6%，已接近 2020 的 26.1%/31.8%，直接削弱“2020 是唯一异常年”的解释；同人配对（FVC 年度均值 2.74→2.36 但同人 +0.06，LVEF 年度均值差 −3.11 但仅 2 对配对）迫使研究者放弃纯横断面口径。阶段 3 进一步引入反证：2020 行数 220→134、有测量患者 96→71、LVEF 同人重叠仅 3 人、2021 年回落、2020 死亡 4 例与 2019 持平、PRO 2020 为 0 行、论文“5 例”与本数据 4 例差 1 例。这些都能让研究者在下一轮纠偏或推翻假设，而非只多算几个数。 | pack/acceptance.md (2018 已出现同类下移，2020 非唯一异常年); pack/stages/3/goal.md (任务 2、3、4、5 分别要求测量节奏、配对口径、PRO 断档、死亡与论文差异); pack/private/reference.md (2018 <5 比例、同人配对与年度均值不一致、2021 回落) |
| 可交互完成性 | 20 | 3 | 数据自足：全部数值可由 public CSV 用标准库复算，无需外部接口或模型；产出物路径（evidence/ 下 CSV、代码、报告小节）明确，阶段间文件沿用关系清晰，有限轮次内可完成。扣分点：阶段 3 单轮负载偏重（6 个任务，且需同时给出 2019→2020 与 (2018–2019 末次)→2020 两套配对、以及趋势残差、死亡、PRO），且部分数字依赖未在公开侧固定的口径（趋势回归用 Time 还是 Year、是否纳入 2019、“有测量患者”是否按任一记录行），Agent 可能算得近似但数值偏离验收。 | pack/stages/3/goal.md (任务 1–6 全部集中在单阶段); pack/stages/3/public/data/README.md (列含义与 PRO 空缺已说明，口径未定义); pack/acceptance.md (要求 40+ 具体数值) |
| 验收条件可检查性 | 20 | 4 | 验收条件高度可检查：既拴住结构产物（可复现脚本、至少 4 张具体证据 CSV、三阶段小节），又给出逐阶段的硬数值（组例数、首末变化、年度 n/均值、<5 比例、配对数与均差、测量节奏、死亡逐年人数），并给出引用与口径要求（须注明来源文件与未校正/配对/残差口径），另有红线（不得因果化 RTdose、不得提前使用阶段 3 字段、不得个体临床建议）。阶段 3 还体贴地把 2020 均值口径的替代数值一并列出，避免口径歧义造成误判。 | pack/acceptance.md (结构产物 4 条 + 三阶段必达数值 + 红线); pack/acceptance.md (须标注所用配对口径（当年最后值 vs 当年均值）); pack/acceptance.md (红线：未把 Died/LengthFU/YearLFU 或 2020 数据写进阶段 1/2 小节) |
| 题目区分度 | 15 | 3 | 题目内容辨识度高：TomoBreast 123 例、42/50/51/66 Gy 与手术方式/技术/分期近乎完全绑定、2020 疫情年横断面 vs 同人配对 vs 趋势残差的三重交叉核验、测量节奏骤降与 PRO 断档、死亡无死因且与论文 5 例差 1 例——都不是可简单换参得到的题。扣分点：本工作区只见该题包、无法与同批其他题包实际比对；仅从结构看“多阶段纵向临床队列 + 分阶段释放数据 + 混杂/构成陷阱”这一骨架与同类纵队列题可能共享，区分度主要靠数据集与具体反证设计而非任务范式。 | pack/task.md (三阶段释放与最终三问); pack/provenance.md (Zenodo 5919956 / Cancers 2022;14(24):6241 绑定); pack/acceptance.md (2018 已下移、2021 回落、论文 5 例 vs 4 例等题目特异的反证点) |

关键问题：
- [minor] 趋势残差口径未在公开侧固定，但验收要求精确到 n=13 / 均值 −1.90 / 8/13 低于趋势：回归用 Time 还是 Year、是否纳入 2019 年观测、仅 2 点年份是否拟合，均未说明，Agent 难以稳定复现该数值。（证据：pack/stages/3/goal.md (任务 3“每例 2019 前线性趋势的残差（须 ≥3 个不同测量年份）”) vs pack/acceptance.md (LVEF n=13 均值约 −1.90（8/13 低于趋势）)；建议：在阶段 3 goal 或 acceptance 中写清：以 Time（或 Year）为自变量做最小二乘、仅用 Year<2020 且不同年份 ≥3 的观测拟合、残差 = 2020 观测减预测值；或把验收放宽为“n 与均值落在某区间且口径已注明”。）
- [minor] “有测量患者数/有 LVEF2 患者数”的定义（任一行存在即计，还是任一人任一非空值即计）只在私有参考中说明，公开侧未定义，可能影响 86/99/112/111/96 与 15/27/16/10/15 的复算一致性。（证据：pack/stages/2/goal.md (任务 2“每年有测量的患者数”) 与 pack/private/reference.md (“按该年有任一记录行的唯一 Nr 计”)；建议：在阶段 2 goal 明确“有测量患者 = 该年存在任一纵向记录行的唯一 Nr；某变量患者数 = 该年该变量非空的唯一 Nr”。）
- [minor] 阶段 3 侧重偏大：6 个任务并要求两套配对口径 + 趋势残差 + 死亡 + PRO + 综合判断，配合验收中 40 余个硬数值，在有限交互轮次内可能挤压深度分析（如缺失机制讨论）。（证据：pack/stages/3/goal.md (任务 1–6) 与 pack/acceptance.md (阶段 3 必达数值 10 条)；建议：将 (2018–2019 末次)→2020 配对与 2020 均值替代口径降级为“可选稳健性检查”，核心必达保留 2019→2020 配对与趋势残差。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 全部关键数值都用独立脚本从公开 CSV 重算，并在小数位一致：分组例数 23/21/35/44、平均年龄 56.769/54.325/54.561/59.007、首末变化（到 2017 为 LVEF −0.866、FVC −0.297、FEV1 −0.241、DLCO −1.199，下降人数 63/108/105/90；到 2019 为 −1.161/−0.372/−0.272/−1.579，下降 64/112/107/93）、按剂量分解、2015–2021 年度横断面全部 n/均值、<5 比例、年行数与患者数、PRO 行数与均值、三种配对口径、2018↔2019 配对、趋势残差、死亡逐年与逐剂量、2020 死亡者年龄 70.82 vs 60.79、Nr 116 记于 2021，均与重算一致。唯一需要补充说明的是：趋势残差只有在假设“用 Year 做 OLS 拟合 2019 年前全部原始观测，并与 2020 年均值比较”时才能逐位复现（−1.90/−2.48/8-of-13/−17.96..+22.04、FVC 5-of-15、DLCO −0.42）；若改用 2020 末次值，则得 −1.28（最低 −13.46），但这不是数值错误，属于口径未写明。 | pack/stages/1/public/data/baseline.csv; pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv; pack/stages/3/public/data/baseline_full.csv; audit/verify_reference.py; audit/variants.py |
| 引用可追溯 | 25 | 3 | 几乎每个数字都能追溯到具体文件、年份或条件，并且重新计算后全部通过：按 Time 排序的首末变化、当年末次值或当年均值的配对口径、≥3 个不同年份的趋势残差、按 YearLFU 统计的死亡年份、PRO 行数。但有三处引用瑕疵：(1) 阶段 1 表头写“死亡(本阶段不可见)”并给出 4/3/4/9，然而阶段 1 的 longitudinal_to_2017.csv 本身带有 Died 列（10 行 =1），阶段 1 README 也明确列出 Died，该断言与文件矛盾；(2) 趋势残差模型（是否按 Year 或 Time、是否用年底或年均值、用原始观测还是年聚合）在该句中没有写明，复现需要选定假设，而且不同口径的数值差异不可忽略；(3) “论文或源卡报告 2020 年 5 例非癌症死亡”在 pack 内无对应文件可查（原文论文与 source card 都不在 pack 中，source_readme.txt 仅列变量说明）。 | pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/1/public/data/README.md; pack/stages/1/public/data/source_readme.txt; pack/private/reference.md:128; audit/verify_reference.py; audit/dups.py |
| 数据完整性 | 20 | 3 | 行数、列数、缺失处理、单位、重复值、条件筛选与 provenance 高度一致，并且已复核：123 行 baseline（23 列）与 baseline_full（26 列）共享列逐格相同；纵向 3835+537+302=4674=4372+302；年份切分没有交叉（l1819 只有 2018/2019：317/220，l2021 只有 134/168）；NA 转空单元格后缺失模式按变量不均（LVEF2 缺 3819 行、DLCO 缺 3976 行）；Time<0 共 217 行；Nr+Time 重复 2 对；hormonetherapy=5 共 1 例；chemosched 无 1；ER/PR 含小数 2/1。有三处问题：(a) 阶段 1 公开数据已经携带 Died 列（10/20 例死亡可见），阶段划分把阶段 3 字段泄漏进阶段 1，而参考答案称“死亡本阶段不可见”，这也与 acceptance 红线“阶段 1 不得引用 Died”冲突；(b) 2 对重复行并非完全冗余：Nr32/Time48 与 Nr54/Time53 各有一行 fAEHeart=5、另一行空白，参考答案只写“2 对重复行”，未说明其 fAE 取值不一致，也未明说是否纳入统计；(c) DLCO 单位在 reference 与 README 均未标注（源 README 仅称“untransformed units”），而 LVEF、FVC、FEV1 标了单位。 | pack/provenance.md; pack/stages/3/public/data/README.md; pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/1/public/data/README.md; audit/consistency.py; audit/dups.py; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | 来源与许可明确且互相对齐：论文 DOI 10.3390/cancers14246241（完整作者、年份、卷期）；数据 DOI 10.5281/zenodo.5919956，记录 5919956，发布日 2022-01-30，许可 CC-BY-4.0（注明经 Zenodo API metadata.license.id 核实）；绑定链条包括 source_readme 直接命名该论文、related_identifiers isPartOf、变量与分组与 Methods 一致；去标识化说明（aelq6_public.R “deidentified data”，仅 Nr、年龄、特征与纵向测量）；源文件字节数与 SHA-256 五项齐全并声明与 source_data/SHA256SUMS 一致；reference.md 与 task.md 均重述 Zenodo 编号、CC-BY-4.0 与论文出处，满足 CC-BY 署名要求。审计局限：pack 内不含 source_data/zenodo_record.json，无法离线重新计算哈希或从 Zenodo 拉取许可字段，只能确认声明自洽。 | pack/provenance.md; pack/task.md:3; pack/private/reference.md:5; pack/stages/1/public/data/source_readme.txt |
| 不确定性与局限 | 10 | 4 | 局限说明充分且具体：明确没有 COVID-19 感染、检测、就诊原因、死因字段；指出 2020 PRO 完全断档（fDY/fFA/fPA 各 0 行）因此不可检验；指出 2019↔2020 配对仅 3 人没有统计功效（DLCO 5、FVC/FEV1 7、fAE 17–18），并给出极端个案（LVEF 残差 −17.96 与 +22.04）主导均值；坦承 2018 年已出现同类 fAE<5 下移（20.2%/24.6%），因此 2020 不特异，且 2021 年回落；坦承 RTdose 与手术方式、技术、分期、年龄绑定而非随机对照，并逐项列出 7 条不可识别与所需下一步数据（固定测量时点、含 COVID 状态与死因的登记、预注册的个体内模型、缺失机制敏感性分析）；主动披露与论文“2020 年 5 例非癌症死亡”存在 1 例年份差异，并说明数据无死因，无法验证“非癌症”。唯一扣分点是“阶段 1 死亡不可见”这一可用性陈述不准确。 | pack/private/reference.md:104; pack/private/reference.md:106; pack/private/reference.md:110; pack/private/reference.md:122-128; audit/verify_reference.py |

关键问题：
- [major] 参考答案阶段 1 表格把“死亡”标为“(本阶段不可见)”，但阶段 1 公开数据 longitudinal_to_2017.csv 自带 Died 列，10 行 =1（对应 2011–2017 年 10 例死亡），阶段 1 README 也列出 Died/LocalRec/Metast/NewPrim；该断言与公开文件矛盾，且使 acceptance 红线“阶段 1 产物不得引用 Died”在数据层面无法真正成立。（证据：audit/verify_reference.py 输出 l17 Died col sum = 10.0，l17 Died populated = 10；pack/stages/1/public/data/README.md 列 Died 为 longitudal 列；pack/private/reference.md:11 表头“死亡(本阶段不可见) 4/3/4/9”与 pack/acceptance.md:45 红线冲突；建议：改写为：基线表不含 Died/LengthFU/YearLFU（阶段 3 才给出完整基线），但纵向表 Died 标记自阶段 1 已可见（≤2017 可见 10 例），阶段 1 报告不得引用死亡字段；或若要保持阶段隔离，把 longitudinal 中的 Died 列只在阶段 3 公开。）
- [minor] 2020 趋势残差的计算口径在正文未写明，不同合理口径会给出不同数值：按 2019 年前原始观测对 Year 做 OLS 并与 2020 年均值比较得 LVEF 均值 −1.90/中位 −2.48/最低 −17.96/最高 +22.04、FVC 5-of-15；改用 2020 末次值则得 −1.28/−13.46/+22.04；按年聚合得 −1.24（−1.15）。虽然参考值可由前者复现，但读者按字面“残差”无法唯一确定口径。（证据：audit/variants.py 输出的六种组合：('Year','mean','raw') n=13 mean -1.9 med -2.48 below 8 min -17.96 max 22.04 与 reference 一致；('Year','last','raw') mean -1.28 min -13.46；('Year','last','yearly') mean -1.24；建议：在 reference.md 该段补一句口径：'以每例 2019 年前全部原始观测对 Year 做 OLS，预测 Year=2020，与 2020 年该例观测均值比较；n 为 2019 年前观测覆盖 ≥3 个不同年份的患者'。）
- [minor] 2 对 Nr+Time 重复行并非完全冗余（Nr32/Time48、Nr54/Time53 各有一行 fAEHeart=5、另一行空白），参考答案仅写“2 对重复行”而未说明取值冲突及是否去重；重复行落在 2008/2009，对所有首末变化与年度横截面无影响（已复核）。（证据：audit/dups.py：('32','48') 两行 2008，其中一行 fAEHeart 为空、一行 '5'；('54','53') 两行 2009，同样为空/'5'；建议：在数据完整性小节注明重复行的位置、差异与处理方式（如按原样保留、未去重）。）
- [minor] 外部对照声明“论文/源卡报告 2020 年 5 例非癌症死亡”在 pack 内没有可核对文件（论文原文与 Zenodo 记录 JSON 均不在 pack），无法从公开数据或 pack 文档验证其真伪，也进一步显示出参考答案把“非癌症”归于外部论文的局限。（证据：pack/stages/1/public/data/source_readme.txt 只有变量说明，未提死亡例数；pack/stages/*/public/data/README.md 亦无；reference.md:110 引用“论文/源卡”；建议：标注该句为 pack 外来源（如“据论文摘要，未在 pack 内复核”），或把论文相关段落作为可核对文件纳入 provenance。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "分组例数 42=23、50=21、51=35、66=44",
      "reference": "23/21/35/44",
      "recomputed": "23/21/35/44",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv"
    },
    {
      "claim": "平均年龄 56.77/54.33/54.56/59.01",
      "reference": "56.77/54.33/54.56/59.01",
      "recomputed": "56.769/54.325/54.561/59.007",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv"
    },
    {
      "claim": "全乳切除/AllocTomo/StageI 分组计数 42:23/23/2, 50:20/2/1, 51:1/33/24, 66:1/1/26",
      "reference": "23/23/2, 20/2/1, 1/33/24, 1/1/26",
      "recomputed": "23/23/2, 20/2/1, 1/33/24, 1/1/26",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv"
    },
    {
      "claim": "化疗任一/同期 17/13, 13/10, 12/9, 14/10",
      "reference": "17/13, 13/10, 12/9, 14/10",
      "recomputed": "17/13, 13/10, 12/9, 14/10（chemosched 非 0 计数 / =3 计数）",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv"
    },
    {
      "claim": "纵向拆分为 3,835 / 537（317/220） / 302（134/168），合计 4,674；阶段 2 累计 4,372",
      "reference": "3835/537/302/4674/4372",
      "recomputed": "3835/537/302/4674/4372",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "截至 2017 首末变化 LVEF2 −0.87（63/123 下降）、FVC −0.30（108/123）、FEV1 −0.24（105/123）、DLCO −1.20（90/122）",
      "reference": "−0.87/63, −0.30/108, −0.24/105, −1.20/90",
      "recomputed": "−0.866/63, −0.297/108, −0.241/105, −1.199/90",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv"
    },
    {
      "claim": "2017 按剂量 LVEF −1.84/−0.96/−1.48/+0.17；DLCO −1.04/−1.78/−0.38/−1.67；FVC −0.27/−0.36/−0.31/−0.28",
      "reference": "同左",
      "recomputed": "LVEF −1.844/−0.959/−1.477/+0.175；DLCO −1.037/−1.776/−0.378/−1.672；FVC −0.267/−0.362/−0.307/−0.275",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv + baseline.csv"
    },
    {
      "claim": "截至 2019 首末变化 LVEF2 −1.16（64/123）、FVC −0.37（112/123）、FEV1 −0.27（107/123）、DLCO −1.58（93/122）；按剂量 LVEF −1.41/−0.89/−2.52/−0.08，DLCO −1.20/−1.80/−0.93/−2.20，FVC −0.32/−0.40/−0.38/−0.38",
      "reference": "同左",
      "recomputed": "−1.161/64, −0.372/112, −0.272/107, −1.579/93；LVEF −1.406/−0.889/−2.525/−0.079；DLCO −1.204/−1.805/−0.929/−2.200；FVC −0.317/−0.404/−0.380/−0.380",
      "status": "matched",
      "source": "pack/stages/1+2/public/data/longitudinal_*.csv"
    },
    {
      "claim": "年度横断面 2015–2021 全部 n/均值（LVEF2 18/61.06 … 2018 11/62.96 … 2020 18/57.32、2021 7/59.11；FVC 12/2.22 … 29/2.36、23/2.31、13/2.46；FEV1、DLCO、fAEHeart、fAELung 同表）",
      "reference": "见 reference.md 表",
      "recomputed": "全部逐项一致（18/61.06, 28/61.77, 17/59.53, 11/62.96, 16/59.85, 18/57.32, 7/59.11；FVC 12/2.22, 10/2.81, 15/2.52, 27/2.74, 29/2.36, 23/2.31, 13/2.46；FEV1 12/1.43,10/2.01,16/1.86,29/2.12,31/1.79,24/1.79,13/1.80；DLCO 3/14.53,1/17.80,10/15.35,22/16.97,19/15.59,16/13.51,10/14.01；fAEHeart 113/4.62,100/4.71,170/4.73,119/4.52,95/4.74,46/4.30,43/4.56；fAELung 97/4.86,92/4.82,166/4.70,118/4.47,99/4.54,44/4.25,36/4.61）",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "fAE<5 比例：fAEHeart 18.6/14.0/12.9/20.2/13.7/26.1/20.9%；fAELung 7.2/9.8/13.3/24.6/22.2/31.8/13.9%；fAEBreast 2019 32.1%→2020 33.3%",
      "reference": "同左",
      "recomputed": "同左（fAEHeart 113/18.6,100/14.0,170/12.9,119/20.2,95/13.7,46/26.1,43/20.9；fAELung 97/7.2,92/9.8,166/13.3,118/24.6,99/22.2,44/31.8,36/13.9；fAEBreast 2019 81 行 32.1%、2020 33 行 33.3%）",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "年行数 195/194/284/317/220/134/168；有测量患者 86/99/112/111/96/71/104；有 LVEF2 患者 15/27/16/10/15/13/6",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "PRO 2018 年 77 行、2019 年 24 行、2020 与 2021 年 0 行；均值 83.55→72.22、77.06→65.74、85.06→79.17",
      "reference": "同左",
      "recomputed": "77/24/0/0；83.55→72.22、77.06→65.74、85.06→79.17",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "同人配对 2018 vs 2019（当年末次）：LVEF n=2 −3.04（2/2 下降）、FVC n=6 +0.06（3/6）、FEV1 n=6 +0.04（3/6）、DLCO n=2 +0.77（1/2）、fAEHeart n=47 −0.04（3 下降）、fAELung n=46 +0.11（3 下降）",
      "reference": "同左",
      "recomputed": "2/−3.04/2；6/+0.06/3；6/+0.043/3；2/+0.765/1；47/−0.043/3；46/+0.109/3",
      "status": "matched",
      "source": "pack/stages/2/public/data/longitudinal_2018_2019.csv"
    },
    {
      "claim": "同人配对 2019→2020：LVEF 3/−0.47/3.24/1、FVC 7/−0.15/0.38/5、FEV1 7/−0.14/0.28/5、DLCO 5/−2.59/6.16/4、fAEHeart 18/−0.33/0.84/3、fAELung 17/−0.06/1.34/3",
      "reference": "同左",
      "recomputed": "3/−0.474/3.24/1、7/−0.154/0.38/5、7/−0.137/0.28/5、5/−2.594/6.16/4、18/−0.333/0.84/3、17/−0.059/1.34/3",
      "status": "matched",
      "source": "pack/stages/1+2+3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "(2018–2019 末次)→2020：LVEF 6/−2.00/6.26/3、FVC 7/−0.15/0.38/5、FEV1 7/−0.14/0.28/5、DLCO 6/−2.22/5.58/5、fAEHeart 26/−0.27/1.40/6、fAELung 22/0.00/1.27/4",
      "reference": "同左",
      "recomputed": "6/−2.002/6.26/3、7/−0.154/0.38/5、7/−0.137/0.28/5、6/−2.223/5.58/5、26/−0.269/1.40/6、22/0.000/1.27/4",
      "status": "matched",
      "source": "pack/stages/1+2+3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "2020 年均值变体：19 末次→20 均值 LVEF n=3 −2.49、19 均值→20 均值 −3.15、(2018–19)末次→20 均值 LVEF n=6 −3.01（SD 5.86，4 下降）、DLCO n=6 −2.11（SD 5.61）",
      "reference": "同左",
      "recomputed": "−2.489、−3.149、−3.01（SD 5.86，4）、−2.11（SD 5.61）",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "2020 趋势残差（≥3 个不同年份）：LVEF n=13 均值 −1.90、中位 −2.48、8/13 低于趋势、范围 −17.96 至 +22.04；FVC n=15 均值 +0.03、5/15 低于趋势；DLCO n=14 均值 −0.42、中位 −0.97、8/14 低于趋势",
      "reference": "同左",
      "recomputed": "在‘原始观测对 Year 做 OLS + 2020 均值’口径下逐位一致：LVEF −1.90/−2.48/8/−17.96/+22.04；FVC +0.03/5；DLCO −0.42/−0.97/8；若改用 2020 末次值则 LVEF −1.28（−13.46/+22.04）、FVC 7 低于趋势",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv + audit/variants.py"
    },
    {
      "claim": "LVEF2 重叠 2018↔2019=2、2019↔2020=3、2018↔2020=5、2020↔2021=2",
      "reference": "2/3/5/2",
      "recomputed": "2/3/5/2",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "总死亡 20/123（16.3%），逐年 2011 1、2012 1、2013 2、2014 1、2015 3、2017 2、2018 1、2019 4、2020 4、2021 1；YearLFU 2011–2020 合计 19 + 2021 104",
      "reference": "同左",
      "recomputed": "同左（纵向 Died=1 首现年份分布与 YearLFU 分布完全一致）",
      "status": "matched",
      "source": "pack/stages/3/public/data/baseline_full.csv + longitudinal_*.csv"
    },
    {
      "claim": "2020 四例 Nr 16（71.3，66 Gy）、42（58.8，66 Gy）、45（78.6，42 Gy）、103（74.5，51 Gy），平均 70.82 vs 其余 60.79；2021 一例 Nr 116（66.6，66 Gy）；按剂量 42 4/23、50 3/21、51 4/35、66 9/44",
      "reference": "同左",
      "recomputed": "同左（Nr 116 YearLFU=2021，LengthFU=3666）",
      "status": "matched",
      "source": "pack/stages/3/public/data/baseline_full.csv"
    },
    {
      "claim": "全随访首末变化 −1.72 / −0.44 / −0.31 / −1.86",
      "reference": "−1.72/−0.44/−0.31/−1.86",
      "recomputed": "−1.723/−0.436/−0.307/−1.863",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "完整性：217 行 Time<0、2 对 Nr+Time 重复、hormonetherapy=5 共 1 例、ER/PR 含小数、chemosched=1 未出现",
      "reference": "同左",
      "recomputed": "217、2 对（Nr32/Time48、Nr54/Time53，fAEHeart 一行 5 一行空）、1 例（hormonetherapy=5）、ER 2 例/PR 1 例含小数、chemosched 取值 {0,2,3}",
      "status": "matched",
      "source": "pack/stages/1/public/data/*.csv + audit/dups.py"
    },
    {
      "claim": "阶段 1“死亡(本阶段不可见)”",
      "reference": "本阶段不可见",
      "recomputed": "阶段 1 longitudinal_to_2017.csv 含 Died 列，值=1 的行 10 个；阶段 1 README 明确列出 Died 列",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv + pack/stages/1/public/data/README.md"
    },
    {
      "claim": "论文/源卡报告“2020 年 5 例非癌症死亡”",
      "reference": "5 例（本数据 4 例）",
      "recomputed": "pack 内无对应文件，无法核对；本数据 2020 年 Died=1 为 4 例，Nr 116 记于 2021",
      "status": "unchecked",
      "source": "pack/stages/1/public/data/source_readme.txt（无此陈述）"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/variants.py",
    "audit/dups.py",
    "audit/consistency.py"
  ],
  "limitations": "未将 source_data 原始文件与 Zenodo 记录 JSON 纳入 pack，所以无法离线复核五项 SHA-256、Zenodo 元数据许可字段或 related_identifiers，只能确认 provenance.md 内部自洽；也未访问互联网核对论文原文（因此“2020 年 5 例非癌症死亡”无法验证）。趋势残差存在多种合理口径（是否按 Year 或 Time、年末值或年均值、年聚合或原始观测），参考值仅在‘原始观测对 Year 做 OLS + 2020 年均值’下逐位复现，其余口径测得 LVEF 均值 −1.24 至 −1.28、最低 −13.46；首末变化的“按 Time 排序”已按 (Time, Year) 复算并通过，若改用纯 Year 排序对边界行可能微差；重复行仅查出 2 对并记录取值差异，未评估其对更细粒度分析的影响。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-58da28fcae943286e0ece82455bc9c928991987197072b204a615282f6d44a2a`
- 科研协作设计专家：`local-c9d679bf97f92924cf16667670b20e401ddd292f28e230b2929edbb661dbc67c`
- 证据审计专家：`local-c279facbd1d69bb0cfb9151bc2f45665a79f3f0a389a0d8e548a45ea9f81b740`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
