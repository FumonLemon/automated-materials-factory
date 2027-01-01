# 题包评审报告：lis_pouch_aging_temperature_impedance / 20270101-2003-lis_pouch_aging_temperature_impedance-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T20:05:34+08:00 · 完成：2027-01-01T20:05:34+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | revise | 题包科学问题真实、主体数值可复算且局限意识强，但存在对解题者可见的答案数值泄漏、30 °C shuttle 最高排名错误及若干条件/圈窗可比性缺口，需修订后再使用。 |
| 科研协作设计专家 | 68.75 | revise | 三阶段链条与验收数值整体扎实（抽查数值均可由公开 CSV 复算），但 goal.md 与 data_contract.md 提前泄露全部倍数与异常值、把发现变成核对，且阶段 3 两个示例文件无法影响任何判断，另有 0.1C/0.5C 倍数区间与参考答案的小幅数值错误，建议修订后通过。 |
| 证据审计专家 | 92.5 | pass | 我用独立脚本从公开 CSV 复现了参考答案的几乎全部关键数值、趋势和行数（约 130 项检查只有 2 处 ≤0.003 的笔误或窗口限定缺失）；数据完整性、异常点处理、来源许可和局限性说明都扎实，可以放行。 |

- **总分：80.83 / 100**（三角色等权平均，最低角色 68.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：以“shuttle current 排序循环寿命”为显式零假设，用 10 °C 与 30 °C 的 shuttle/寿命对比即可否证；低温阻抗/平台收缩与高温失效作为竞争机制，阶段 2/3 有对应预测，并明确标注无 post-mortem、不能做因果或统计断言。未见明显电化学错误。 | pack/task.md#研究背景; pack/private/reference.md#阶段 1（shuttle 否证与竞争机制）; pack/private/reference.md#最终决策表 |
| 量纲、单位与条件 | 25 | 3 | 温度 °C、圈数、C-rate、归一化容量、V、示例谱 mΩ、DOD15/DOD70 与 10 %/70 % DOD 的区别均按原表处理；shuttle/resistance/EIS/DV height-width 单位缺失均显式标为“未公开”，dQ/dV [V/Ah] 量纲可疑也保留原样并标注。不足：倍率组合的测试温度、化成/静置热历史、电解液量/E/S 比、压力等条件未说明，倍率试验温度只能由 0.1C/0.2C 与 30 °C 块完全重合间接推断。 | pack/stages/2/public/data/data_contract.md#eis_resistance_temperature.csv; pack/stages/2/public/data/data_contract.md#eis_resistance_current.csv; pack/stages/3/public/data/data_contract.md#dv_dq_example.csv; pack/private/reference.md#局限清单 |
| 对照与可比性 | 25 | 3 | 可比性风险识别较全：重复块（唯一条件 9 个）、0008/0009 无电芯标签、40 °C 右删失、EIS 采样 10 °C 止于 80 圈/30–50 °C 到 100 圈/40 °C 止于 60 圈、50 °C 缺 20/30 圈、30 °C 0 圈 Rint 近零、50 °C 60 圈 Rdiff 异常，均明确限制跨条件/跨窗口外推。不足：决策表仍用 10 °C 80 圈的 ×5.3 与 30 °C 100 圈的 ×1.1 支撑“低温阻抗主导”，未限定同圈窗；倍率试验温度与热历史缺失。 | pack/stages/2/public/data/eis_resistance_temperature.csv; pack/stages/2/public/data/data_contract.md; pack/private/reference.md#阶段 2 第 76–89 行; pack/private/reference.md#最终决策表 |
| 数据与结论一致性 | 25 | 3 | 主体数值与 CSV 一致：154.2/380.3/207.8 圈、HV −5.3 %/+4.0 %、CE 0.975→0.714、各 EIS/R10/R70 倍数、798.0 与 0.324 异常、dV 峰位与 Cell 分歧、示例谱范围均可复算。但“30 °C shuttle 最高（0.1810）”不成立：40 °C 最大 0.1964、0.1C/0.5C 0.1813 均更高；“10 °C 最低”若按任意时刻也不严格（40 °C@0 0.0331、0.1C/1C@0 0.0372 低于 10 °C@0 0.0415），仅最大值最低。另“30 °C 阻抗平稳”仅对 Rct/Rdiff 成立，Re 实为 ×2.6；20 °C Rdiff ×11.3、Rct ×4.8 但寿命 >240 圈，结论未解释该相对增量与寿命的关系，支撑证据有选择性。 | pack/stages/1/public/data/shuttle_current.csv; pack/stages/1/public/data/capacity_plateau.csv; pack/stages/2/public/data/eis_resistance_temperature.csv; pack/stages/3/public/data/dv_peaks.csv; pack/private/reference.md#阶段 1 第 35–49 行; pack/private/reference.md#阶段 2 第 76–89 行 |

关键问题：
- [blocker] 对解题者可见的阶段目标文件直接写入参考中的关键复算数值与处理结论，构成答案泄漏：阶段 2 给出 ×5.3、×2.8、×2.3、×6.8、798.0、0.324、×5.0、×10.2、×1.2、×2.6、×2.8 及“保留原值、标注疑似拟合失败”；阶段 3 给出 >0.009 V 与 0.681/0.415；task.md 直接给出 154/380/208 圈及 shuttle 最低结论。这使得“复算/异常识别”任务可直接抄录，削弱可证伪探究。（证据：pack/stages/2/goal.md#L8-L11；pack/stages/3/goal.md#L9；pack/task.md#L11；对应数值见 pack/private/reference.md#阶段 2 表与阶段 3 表；建议：从解题者可见的 goal.md/task.md 删除预期数值与异常处理结论，只保留任务与数据说明（如“计算各条件首末倍数并判断是否存在异常点”）；将答案数值仅保留在私有参考与验收中。）
- [major] “30 °C shuttle 最高（0.1810）”与公开 CSV 自相矛盾：40 °C 最大 0.1964、0.1C/0.5C 最大 0.1813 均高于 0.1810，且 acceptance 同一句已列出 40 °C 0.1964。“10 °C 最低”仅在最大值意义上成立，0 圈时 40 °C（0.0331）和 0.1C/1C（0.0372）更低。（证据：pack/stages/1/public/data/shuttle_current.csv（40oC 与 0.1C/0.5C 行）；pack/acceptance.md#阶段 1；pack/private/reference.md#阶段 1 第 49 行；建议：改为“在 10/20/30/50 °C 完整采样温度条件中 30 °C 最高；40 °C 0.1964 仅 3 点且寿命右删失”，或只保留“10 °C 最大值最低 vs 30 °C 高 shuttle 且最长寿”的否证表述；10 °C 改为“最大值/整体水平最低”。）
- [minor] 倍率组合的测试温度、化成/静置热历史、电解液量/E/S 比、堆叠压力等未在公开包中交代；仅能由 0.1C/0.2C 块与 30 °C 块完全一致推断倍率试验在 30 °C，影响倍率与温度条件之间的可比性声明。（证据：pack/task.md#研究背景；pack/stages/2/public/data/data_contract.md#eis_resistance_current.csv；pack/private/reference.md#局限清单；建议：在 data_contract 与报告局限中明确“倍率条件温度及化成/热历史未公开；0.1C/0.2C 与 30 °C 块数值完全一致，提示可能为 30 °C，需核对原文”，比较时避免宣称严格同温/同热历史。）
- [minor] 跨窗口比较与选择性证据：10 °C EIS 止于 80 圈，30 °C 为 100 圈，但“低温阻抗主导”仍直接引用 ×5.3 对 ×1.1；同时 20 °C 的 Rdiff ×11.3、Rct ×4.8 但寿命 >240 圈，参考未解释其更大相对增量为何未导致早衰；“30 °C 阻抗平稳”忽略 Re ×2.6。（证据：pack/stages/2/public/data/eis_resistance_temperature.csv（10oC 80 圈、20oC 100 圈、30oC 数据）；pack/private/reference.md#阶段 2 第 76–89 行；pack/acceptance.md#阶段 2；建议：补充同圈窗（如 80 圈）比较并显式讨论 20 °C 的绝对/相对阻抗与寿命关系；将“30 °C 阻抗平稳”限定为 Rct/Rdiff，并把低温机制结论降为“有限支持，需 post-mortem/DRT 验证”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 三阶段是换数据层而非换参数：阶段 1 用容量/平台/CE/shuttle 建立非单调温度老化并否证 shuttle 排序寿命；阶段 2 加 DOD15/DOD70 电阻与 EIS 分区，检验阶段 1 假设并暴露 30 °C 平稳例外、40 °C 数据截断、50 °C 异常点；阶段 3 把验证下沉到 Cell1/Cell2 复本并收敛为决策表＋可证伪后续实验，链条完整。扣分点：核心机制问题（shuttle vs 阻抗）在阶段 2 已基本判完，阶段 3 新增三个文件中只有 dv_peaks 带来实质证据，另两个示例文件仅为描述性；且两个阶段都要求“复算”，形态上略偏向重复对账。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 2 | 阶段 2 数据确实能改变阶段 1 的判断：30 °C 的 DOD70 Rct 70.5→75.0、Rdiff 97.9→93.0 解释了其 380.3 圈最长寿命，40 °C EIS 止于 60 圈使寿命排名只能“未决”，50 °C Re 反降而 Rdiff ×6.8 与 10 °C 模式相反；阶段 3 的 Cell 间 /Δpeak position/ 把“细胞分歧”从“支持”改判为“未决”。但新证据的“发现权”被题包提前兑付：goal.md 直接给出关键倍数与异常值（阶段 2 第 2/3/5 条写明 ×5.3/×2.8/×2.3、×5.0/×10.2、798.0、50 圈 180.2、70 圈 235.3、0.324；阶段 3 第 3 条写明“均值 >0.009 vs ~0.002–0.005 V”“0.681 vs 0.415”），data_contract.md 也把全部异常点列成清单，Agent 无需求证，假设修订被脚本化；此外 eis_example_spectrum.csv 与 dv_dq_example.csv 没有条件/圈号标签（goal 明确“不能归因”），无论出现什么数值都不可能改变下一步假设。 | pack/stages/2/goal.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/goal.md; pack/stages/3/public/data/data_contract.md |
| 可交互完成性 | 20 | 3 | 数据量很小（105/60/102/28/19/203/51/1120 行纯 CSV），无需外部工具，任一脚本即可复算；交付物（report.md、evidence/ CSV、只读 data/ 的可复现代码）定义明确，50 % 寿命插值规则也已在 goal 1 说明。风险在于若干验收数值依赖未公开的约定：Cell 间差异取“公共圈号上的平均/最大”、EIS“末圈”指各条件自身最后采样圈、以及保留几位小数（0.783、154.2、×5.3）都没有容差规则，忠实复算可能因取整或窗口口径与验收不一致。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 3 | 验收几乎逐条可查：具体数值（10 °C 154.2、30 °C 380.3、50 °C 207.8 圈，HV −5.3 %/+4.0 %，shuttle 0.0490/0.1810，Re ×5.3，Rdiff 798.0 等）、证据表与脚本路径、引用与许可、决策表每条说法的支持/否定/未决结论、局限清单、含“支持 vs 否定”判据的后续实验，都落在报告与 CSV 上；抽查的数值（154.2、380.3、207.8、CE 均值 0.975/0.714、Cell 间均值 0.0016/0.0093/0.0242、示例谱 51 点与 Re 范围）与公开 CSV 一致。扣分：没有数值容差/取整规定；部分条目只能定性判断（“提出至少两条可证伪假设”“说明为什么不能当 Faradaic 效率”）；有一条与数据不符（见 critical_issues）。 | pack/acceptance.md; pack/stages/2/public/data/eis_resistance_current.csv; pack/stages/3/public/data/dv_peaks.csv; pack/stages/3/public/data/eis_example_spectrum.csv |
| 题目区分度 | 15 | 3 | 题目绑定该数据集的独特结构：温度-寿命非单调、30 °C 块与 0.1C/0.2C 基线逐值重复（唯一条件 9 个）、0007 的 10 %/70 % DOD 与 0008/0009 的 DOD15/DOD70 列名不同、单位与 errorbar/CE 定义缺失、40 °C 右删失、Cell1/Cell2 只有两块电芯；要求的是“否证—分区—判定”的判别题，而非把某条曲线换个倍率重算，形态上难以由换参数复制。扣分：工作区内没有同批其他题包可比对，跨批次区分度只能按内在特征判断；且第三阶段的量化对象（dV 峰首末变化、Cell 间差）仍是常规曲线指标。 | pack/task.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |

关键问题：
- [major] goal.md 与 data_contract.md 提前公布答案：阶段 2/3 的 goal 直接给出待求的倍数与异常值，data_contract 又把全部异常点列成清单，使“新证据修正假设”退化为按清单核对。（证据：pack/stages/2/goal.md 第 2–3、5 条（×5.3/×2.8/×2.3、798.0、180.2、235.3、0.324、×5.0/×10.2/×1.2/×2.6/×2.8）；pack/stages/2/public/data/data_contract.md 第 23 行；pack/stages/3/goal.md 第 3 条（>0.009 vs ~0.002–0.005 V、0.681 vs 0.415）；建议：goal.md 只保留操作指令（“复算各分量首末增量与倍数并判断是否异常”），删去具体数值；data_contract 改为“本表可能存在局部异常点，需自行识别并在报告中说明处理方式”，具体数值只留在 acceptance.md 与 reference.md。）
- [minor] 验收对 0.1C/0.5C 的 EIS 分区描述与公开数据不符：实际 Rint 6.302→4.999 为 ×0.8，未落入“×1.1–1.6”。（证据：pack/acceptance.md 第 24 行；pack/stages/2/public/data/eis_resistance_current.csv 第 8–10 行（dod70_rint 6.302→4.999）；建议：改为“0.1C/0.5C 各分量 |倍数| 0.8–1.6、总体近乎平坦”，以免如实复算的 Agent 被判不达标。）
- [minor] 阶段 3 两个示例文件无标签、任务只要求点数与取值范围，对任何假设判断都不构成证据；同时 goal 第 3 条用“显著大于”却无检验，与“不得宣称统计显著”的约束冲突。（证据：pack/stages/3/goal.md 第 3–5 条；pack/stages/3/public/data/data_contract.md 第 21、25 行；pack/acceptance.md 第 7 行；建议：把示例谱改为可检验的用途（如 exp vs fit 的 Re 偏差 0.49–1.14 mΩ 作为拟合不确定性证据、支持“不做绝对电阻比较”的判断）；删去“显著”改为“mean |Δpeak position| 较大（>0.009 V vs ≤0.0053 V），但每组仅 2 电芯、不做显著性检验”。）
- [minor] 参考答案中示例谱的 fit Re 上界与公开数据不一致（90.922 vs 90.9188），与 acceptance 的 90.919 冲突。（证据：pack/private/reference.md 第 124 行；pack/stages/3/public/data/eis_example_spectrum.csv 第 52 行（fit_re_mohm 90.91875067）；pack/acceptance.md 第 31 行；建议：把 reference.md 的 90.922 改为 90.919。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我用独立脚本从公开 CSV 重算了参考答案中约 130 个关键数值（行数 105/60/102/28/19/203/51/1120、50 % 寿命 154.2/380.3/207.8/57.2/25.0、cap@20/60/100、HV 0→100 变化 −5.3%/−2.4%/+1.1%/+4.0%/+1.3%、全部 shuttle 表、0007 的 R10/R70、0008/0009 的 DOD70 四个分量倍数、dv_peaks 各 (condition, cell) 的首末值与 Cell 间 /Δpos/ 均值/最大值、示例谱与示例曲线范围），趋势和绝大多数数字完全一致。仅有两处小偏差：(a) 参考答案在阶段 1 的 CE 条目中写“20 °C 最大 1.032”，而在 20–100 圈窗口内重算得 1.0322；全序列的最大值实为 220 圈的 1.0434（此外 60 圈为 1.006）；(b) 参考答案写 fit Re 上界 90.922，实际 CSV 最大值为 90.9188（acceptance.md 写的是 90.919，此处是参考答案的笔误）。另有若干峰位差取值截断到 1e-4 V 量级（如 −0.022027 记为 −0.0221、+0.019187 记为 +0.0191），属于舍入噪声。 | audit/verify_reference.py; audit/verify_output.txt; pack/stages/1/public/data/capacity_plateau.csv; pack/stages/1/public/data/shuttle_current.csv; pack/stages/2/public/data/resistance_10_70dod.csv; pack/stages/2/public/data/eis_resistance_temperature.csv; pack/stages/2/public/data/eis_resistance_current.csv; pack/stages/3/public/data/dv_peaks.csv; pack/stages/3/public/data/eis_example_spectrum.csv; pack/stages/3/public/data/dv_dq_example.csv; pack/private/reference.md |
| 引用可追溯 | 25 | 4 | 每个关键数值都能定位到具体公开 CSV 的文件、condition、cell、cycles 字段：例如 10 °C 的 HV 0.71812→0.68003 对应 capacity_plateau.csv 中条件 10oC 的 0 圈和 100 圈，50 °C 的 60 圈 Rdiff70=798.0 对应 eis_resistance_temperature.csv 的条件 50oC、60 圈行，50 °C Cell2 末圈 height=0.681 对应 dv_peaks.csv 的条件 50oC、Cell2、220 圈行。provenance.md 还把每个公开 CSV 映射到源文件编号 0002–0009 及派生操作，参考答案中的引用（0007 的 10%/70% DOD 与 0008/0009 的 DOD15/DOD70 列名差异、0008 的 30oC 块与 0009 的 0.1C/0.2C 块相同）均可逐条核验属实。唯一不满的是参考答案引用了 pack 外的 evidence/verify_public.py 与 evidence/verify_output.txt，但其中的数值本身已全部由本次独立脚本复现。 | audit/verify_reference.py; pack/provenance.md; pack/stages/3/public/data/dv_peaks.csv |
| 数据完整性 | 20 | 4 | 我核对了 8 个公开 CSV 的行数（105/60/102/28/19/203/51/1120），全部与 provenance 一致，也没有空单元格。条件数为 10 个块，其中 30oC 与 0.1C/0.2C 两个块在 capacity、shuttle、resistance、dv_peaks 及 0008/0009 交叉文件中都逐值完全相同，因此唯一测试条件共 9 个，这一点已自验为 True。HV/LV 的 errorbar 在所有行都互为相反数（0 例外），0.1C/0.5C 在 100/120/140/160 圈的误差确实为 0。缺失条件处理正确：40 °C 容量右删失于 100 圈，EIS 止于 60 圈；20 °C 与 40 °C 未达 50%；0.3C/0.2C 没有 40 圈 shuttle 点；50 °C EIS 缺 20/30 圈；1C 及以上倍率 EIS 无电芯标签。异常点按原值保留，并标为疑似拟合失败：50 °C 60 圈 Rdiff70=798.0 是 50 圈 180.2 的 4.43 倍、70 圈 235.3 的 3.39 倍；30 °C 0 圈 Rint70=0.324，其余条件为 1.99–27.33。单位未公开时一律标为未公开，没有编造。 | audit/verify_reference.py; audit/extra_check.py; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 来源与许可 | 15 | 4 | 数据来源覆盖完整且一致：task.md、provenance.md 和三个 data_contract.md 都写明 Zenodo record 16527416（DOI 10.5281/zenodo.16527416）、记录页 URL、数据集标题、作者与日期，论文 DOI 10.1016/j.cej.2025.170341，并注明 related_identifiers 的 isPublishedIn 绑定；许可为 CC-BY-4.0，且注明取自 Zenodo metadata.license.id 复核。派生文件与源文件（0002–0009）的映射、未公开文件 0001 的理由（无标签，且右侧为左侧前 29,656 行的精确副本）以及“不得声称为任务原创”的引用要求也都写明。局限：source_data/ 与 zenodo_record.json 不在题包内，无法在本工作区独立回查 Zenodo 的许可字段与 SHA256SUMS。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考答案对不确定性和局限写得相当克制：最终决策表明确列出 3 条“未决”（40 °C 寿命排名、细胞分歧作为快充信号、绝对电阻/shuttle 的跨条件定量比较）；对 50 °C 60 圈 798.0、30 °C 0 圈 0.324、0.1C/1C 0 圈 HV 0.767、50 °C Cell2 0.681 都要求保留原值并标为疑似异常，不能据此计算物理跃升或直接剔除；反复声明单位、errorbar、CE、归一化基线、重复数均未公开，且 CE>1 不能当作 Faradaic 效率；声明 10 °C EIS 只到 80 圈而 100 圈容量仍为 0.781，40 °C 的删失不能外推；列举无 post-mortem/SEM/XPS/电解液/硫利用率，并给出 5 条带支持/否定判据的可证伪后续实验；mechanism 归因标注为“支持但机理未证”，不宣称显著或因果。 | pack/private/reference.md; pack/acceptance.md |

关键问题：
- [minor] 参考答案的阶段 1 写“20 °C CE 最大 1.032”，但这一数值只在 20–100 圈窗口内成立；全序列 CE 最大值为 220 圈的 1.0434，而且 20/60/220 圈共有三个点 >1。该条目的语境虽然与表格中“CE 均值 20–100（min–max）”的行一致，但在文字上缺少窗口限定。（证据：capacity_plateau.csv 中 20oC 的 ce 序列：20 圈 1.0322、60 圈 1.0060、220 圈 1.0434；见 audit/extra_check.py 输出。；建议：改为“20 °C 在 20–100 圈最大 1.032、全序列最大 1.043（220 圈）”，与 acceptance.md 的表述一致。）
- [minor] 参考答案把 eis_example_spectrum.csv 的 fit Re 记为 20.249–90.922 mΩ，但实际数据最大值为 90.91875067（即 90.919）。（证据：eis_example_spectrum.csv 的 fit_re_mohm 最大值 = 90.91875067；acceptance.md 写的是 90.919；audit/extra_check.py 输出 fitRe max 90.91875067。；建议：参考答案改为 90.919，与 acceptance 及数据保持一致。）
- [minor] 若干 dv_peaks 峰位差在参考答案中按截断（而非四舍五入）保留 4 位小数，数值偏差为 1e-4 V 量级：40 °C Cell1 −0.022027 记为 −0.0221，0.3C/0.2C Cell1 +0.019187 记为 +0.0191，0.1C/0.5C Cell1 −0.013649 记为 −0.0137。（证据：audit/extra_check2.py 输出；dv_peaks.csv。；建议：统一四舍五入，或标注这些值是截断近似；不影响结论。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "capacity_plateau.csv 105 行 / shuttle 60 / resistance 102 / eis_temp 28 / eis_current 19 / dv_peaks 203 / spectrum 51 / dv_dq 1120",
      "reference": "105/60/102/28/19/203/51/1120",
      "recomputed": "105/60/102/28/19/203/51/1120",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "50 % 寿命 10 °C 154.2、30 °C 380.3、50 °C 207.8、0.2C/0.2C 57.2、0.3C/0.2C 25.0 圈",
      "reference": "154.2/380.3/207.8/57.2/25.0",
      "recomputed": "154.198/380.299/207.827/57.187/24.980",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "10oC cap@20/60/100 与末圈：0.850/0.803/0.781/0.413",
      "reference": "0.850/0.803/0.781/0.413",
      "recomputed": "0.8496/0.8027/0.7815/0.4127",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "HV 占比 0→100 相对变化：10 °C −5.3%、20 °C −2.4%、30 °C +1.1%、40 °C +4.0%、50 °C +1.3%",
      "reference": "−5.3/−2.4/+1.1/+4.0/+1.3 %",
      "recomputed": "−5.305/−2.405/+1.067/+4.044/+1.299 %",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "10 °C HV 0.71812→0.68003；40 °C 0.72396→0.75323",
      "reference": "0.71812→0.68003 / 0.72355→0.75323",
      "recomputed": "0.718124→0.680027 / 0.723958→0.753232",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "30oC 与 0.1C/0.2C 块在容量/shuttle/resistance/dv_peaks 及 0008/0009 交叉文件中完全一致",
      "reference": "is True",
      "recomputed": "全部 True",
      "status": "matched",
      "source": "pack/stages/{1,2,3}/public/data/*.csv"
    },
    {
      "claim": "HV/LV errorbar 互为相反数，0.1C/0.5C 100–160 圈为 0",
      "reference": "全部相反；4 个 0",
      "recomputed": "0 例外；[0.0,0.0,0.0,0.0]",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "CE 最大 10 °C 1.077、20 °C 1.032（20 °C 全序列最大实际 1.043 @220 圈）",
      "reference": "1.077 / 1.032",
      "recomputed": "10oC 1.0772（20 圈）；20oC 在 20–100 圈内 1.0322，全序列 1.0434（220 圈）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "CE 20–100 均值 10 °C 0.975 → 50 °C 0.714；30 °C 0.851、40 °C 0.743",
      "reference": "0.975/0.851/0.743/0.714",
      "recomputed": "0.97497/0.85054/0.74263/0.71428",
      "status": "matched",
      "source": "pack/stages/1/public/data/capacity_plateau.csv"
    },
    {
      "claim": "shuttle 最大 10 °C 0.0490、20 °C 0.0639、30 °C 0.1810@120、40 °C 0.1964@80、50 °C 0.1607@80、0.1C/0.5C 0.1813@80、0.1C/1C 0.0647@120、0.2C/0.2C 0.0632@40、0.3C/0.2C 0.0785@20",
      "reference": "同表",
      "recomputed": "0.04903/0.06392/0.18101@120/0.19638@80/0.16070@80/0.18130@80/0.06474@120/0.06316@40/0.07846@20",
      "status": "matched",
      "source": "pack/stages/1/public/data/shuttle_current.csv"
    },
    {
      "claim": "R10/R70：10 °C 42.2→99.2 / 49.8→252.5（×5.1）；40 °C 50.5→30.9 / 47.8→68.3；0.1C/0.5C ×0.9、0.2C/0.2C ×5.8、0.3C/0.2C ×8.2",
      "reference": "同表",
      "recomputed": "42.2→99.25/49.75→252.5(×5.08)；50.45→30.9/47.75→68.35；×0.945/×5.84/×8.20",
      "status": "matched",
      "source": "pack/stages/2/public/data/resistance_10_70dod.csv"
    },
    {
      "claim": "DOD70 倍数：10 °C Re×5.3 Rint×4.1 Rct×2.3 Rdiff×2.8；20 °C Rdiff×11.3；30 °C Rct 70.5→75.0、Rdiff 97.9→93.0；40 °C ×1.2/×10.2/×1.9/×2.1；50 °C Re×0.9 Rdiff×6.8",
      "reference": "同表",
      "recomputed": "×5.284/×4.060/×2.294/×2.821；×11.347；70.45→75.0、97.94→93.0；×1.23/×10.15/×1.95/×2.07；×0.858/×6.838",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_temperature.csv"
    },
    {
      "claim": "50 °C Rdiff70 序列 0/10/40/50/60/70/80/100 = 37.6/62.3/94.0/180.2/798.0/235.3/245.2/257.2",
      "reference": "798.0 vs 180.2（4.4×）、235.3（3.4×）",
      "recomputed": "37.61/62.25/94.01/180.23/798.00/235.30/245.17/257.18（4.43×/3.39×）",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_temperature.csv"
    },
    {
      "claim": "30 °C 0 圈 Rint70 = 0.324（其余条件 1.99–27.33）",
      "reference": "0.324",
      "recomputed": "0.324；其余 5.42/27.33/3.45/1.99",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_temperature.csv"
    },
    {
      "claim": "倍率 EIS：0.2C/0.2C Re×5.0 Rint×25.7；0.3C/0.2C Re×10.2 Rint×39.1；0.1C/1C Re×1.2 Rct×2.6 Rdiff×2.8；0.1C/0.5C Re×1.1 Rct×1.3 Rdiff×1.6",
      "reference": "同表",
      "recomputed": "×5.018/×25.68；×10.198/×39.07；×1.226/×2.621/×2.819；×1.071/×1.328/×1.551",
      "status": "matched",
      "source": "pack/stages/2/public/data/eis_resistance_current.csv"
    },
    {
      "claim": "dv_peaks 峰位首→末：10 °C +0.0441/+0.0366；40 °C −0.0221/−0.0104（唯一下移）",
      "reference": "+0.0441/+0.0366；−0.0221/−0.0104",
      "recomputed": "+0.044082/+0.036628；−0.022027/−0.0104",
      "status": "matched",
      "source": "pack/stages/3/public/data/dv_peaks.csv"
    },
    {
      "claim": "50 °C Cell2 末圈 height 0.681 vs Cell1 0.415、width 0.1951",
      "reference": "0.681/0.415/0.1951",
      "recomputed": "0.6814/0.4150/0.1951",
      "status": "matched",
      "source": "pack/stages/3/public/data/dv_peaks.csv"
    },
    {
      "claim": "Cell 间 |Δpos| 均值/最大：10/20/30/40/50 °C 0.0016/0.0024/0.0036/0.0048/0.0053；0.1C/0.5C 0.0051、0.1C/1C 0.0029、0.2C/0.2C 0.0093（max 0.0302）、0.3C/0.2C 0.0242（max 0.0578）",
      "reference": "同表",
      "recomputed": "逐项一致（保留 4 位小数）",
      "status": "matched",
      "source": "pack/stages/3/public/data/dv_peaks.csv"
    },
    {
      "claim": "eis_example_spectrum：51 点，exp Re 19.757–91.381、fit Re 20.249–90.922 mΩ，exp −Im −0.45–17.99、fit 0.71–17.85",
      "reference": "fit Re 上界 90.922",
      "recomputed": "fit Re 上界 90.9188（90.919）；其余一致：19.757–91.381 / −0.453–17.988 / 0.709–17.852",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/eis_example_spectrum.csv"
    },
    {
      "claim": "dv_dq_example：1,120 点，V 2.1284–2.4496 V，dQ/dV −0.0589–3.1772，归一化容量 0.000883–0.9996",
      "reference": "同",
      "recomputed": "2.1284–2.4496；−0.0589–3.1772；0.000883–0.999558",
      "status": "matched",
      "source": "pack/stages/3/public/data/dv_dq_example.csv"
    },
    {
      "claim": "来源 Zenodo 16527416 / DOI 10.5281/zenodo.16527416 / 论文 DOI 10.1016/j.cej.2025.170341 / CC-BY-4.0",
      "reference": "同",
      "recomputed": "task.md/provenance.md/data_contract 三处一致；record 元数据本身不在题包内，无法离线回查",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/extra_check.py",
    "audit/extra_check2.py"
  ],
  "limitations": "审计只读取 pack/ 内的公开 CSV 与文档，未联网回查 Zenodo 记录 16527416 的 license/related_identifiers 字段或 SHA256SUMS，因此许可与版本一致性依赖 provenance.md 的自述；也未接触 source_data/ 原件与 evidence/architect_datasets.py，无法独立验证公开 CSV 与源 txt 是否逐字一致，只能验证参考答案与公开 CSV 的一致性。'50 % 寿命' 采用相邻点线性插值；40 °C 与 20 °C 因未跌破 0.5 返回 None，与参考答案的删失表述一致。"
}
```

## Blockers

- [domain_expert] 对解题者可见的阶段目标文件直接写入参考中的关键复算数值与处理结论，构成答案泄漏：阶段 2 给出 ×5.3、×2.8、×2.3、×6.8、798.0、0.324、×5.0、×10.2、×1.2、×2.6、×2.8 及“保留原值、标注疑似拟合失败”；阶段 3 给出 >0.009 V 与 0.681/0.415；task.md 直接给出 154/380/208 圈及 shuttle 最低结论。这使得“复算/异常识别”任务可直接抄录，削弱可证伪探究。（pack/stages/2/goal.md#L8-L11；pack/stages/3/goal.md#L9；pack/task.md#L11；对应数值见 pack/private/reference.md#阶段 2 表与阶段 3 表）

## 评审会话

- 学科专家：`local-763cdd366e62d09716378d613e7cb50f9ca78757b5aa8203e097462b9f995630`
- 科研协作设计专家：`local-ebd7cfffa9becd39b9712b0f246522afacd2de1f6cc7e2fda8a46dae30793c97`
- 证据审计专家：`local-f469a774ef0303ed38ef900f2b337fa50d9a54feed9c13f64bcaba35da3454f3`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
