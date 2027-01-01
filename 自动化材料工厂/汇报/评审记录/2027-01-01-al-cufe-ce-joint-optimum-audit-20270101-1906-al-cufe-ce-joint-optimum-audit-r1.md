# 题包评审报告：al-cufe-ce-joint-optimum-audit / 20270101-1906-al-cufe-ce-joint-optimum-audit-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T19:08:21+08:00 · 完成：2027-01-01T19:08:21+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | revise | 题包假设真实可证伪，公开数据核对后与参考答案全部一致，分层结论克制，但标距 L0 取 2 mm、不确定度低估（约 5–7% 与可能的 2–5 mm 差距）以及 DSC 升/降温支合并、30–500 °C 混用口径这三处影响定量结论，需修正后再通过。 |
| 科研协作设计专家 | 95.0 | pass | 三阶段由性能→相指纹→独立硬度跨来源对账自然递进，每个新证据都能切实改变下一步判断（缺 x=0.5、x=0.1 异常、分支翻转、x=1 β 伪极小、硬度 3-循环错位），验收条件几乎全部数值化可复算，仅存在 CTE 温度轴口径与容差绑定的两处轻微措辞问题。 |
| 证据审计专家 | 71.25 | revise | 98 个关键数值（CTE 五窗口两口径、XRD 峰/比、DSC 三区特征、硬度均值和 3-循环错位）全部独立复现无失败；但参考答案关于“升温支下 x=1 在 30–400 °C 仍最低”与“x=1 30–100 R² 升温支仍低”两条趋势陈述被公开数据推翻（翻转自 30–400 开始；升温支 R²=0.997），且已写入 acceptance 判分键，另有  |

- **总分：84.58 / 100**（三角色等权平均，最低角色 71.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：以公开的 Al63Cu25Fe12-xCex 吸铸合金 TMA/DSC/XRD/纳米压痕数据检验“1 at% Ce 是 CTE 与硬度联合最优”以及“XRD/DSC 相指纹能否支撑 Al13Ce2Cu13 弥散 + I 相分数最大 + β 相最少 的机制”。题包没有把机制当作已知事实，而是明确要求把结论分为数据支持、一致但非证明、数据不能支撑三档，并禁止用 SEM/TEM 未提供的晶粒尺寸、相分数、弥散状态来填补证据；DSC 峰位、XRD 强度比、CTE 窗口排序都可以推翻 x=1 极值假设，因此具有可证伪性。题包中 Al13Ce2Cu13/I 相/β 相的指认来自原论文设定，公开数据中虽无 hkl 标定，但这正是题目要检验的对象，不构成学科错误。 | pack/task.md#核心问题; pack/task.md#硬约束; pack/private/reference.md#4. 分层结论; pack/stages/2/goal.md#本阶段要回答 |
| 量纲、单位与条件 | 25 | 3 | 大多数单位、量纲和条件都完整正确：CTE = slope/L0 的单位是 ppm/K；H_GPa = Pmax_uN/area_nm2×1000 的量纲正确（µN/nm²=1000 GPa）；DSC 强制使用 Ts_C，不误用 Tr_C，并写成 20 °C/min、Ar、~30 mg；XRD 写明 Cu Kα λ=0.1542 nm、4°/min；硬度测量条件写明 Ti Premier、25 °C、Pmax≈5000 µN、n=6；TMA 写明 5 °C/min、Ar 和 30–500 °C 窗口。主要缺陷在标距 L0：readme 写的是样品 φ2 mm × 5 mm，TMA 通常沿试样长度测量，因此 L0 取 5 mm 更自然；取 2 mm 得到的绝对 CTE 与论文 ~14.7 ppm/K 相符，但对 L0 选择带来的不确定度，参考答案只报约 5–7%。若 L0 在 2–5 mm 之间，绝对 CTE 会相差 150%（x=0 从 16.57 降到 6.6 ppm/K），所以“≥5%”的验收要求会明显低估标定不确定度。另外，阶段 2 goal 中的窗口（650–720 °C、930–1010 °C、2θ 20–90°）与 acceptance 使用的窗口（650–710 °C、940–1010 °C）及文件实际范围（10–90°）不一致；虽有小注，但仍可能产生口径歧义。 | pack/stages/1/goal.md#公开数据; pack/stages/1/public/data/data_contract.md; pack/private/reference.md#1. 阶段 1 参考答案; pack/acceptance.md#B2; pack/stages/2/goal.md#测量条件; pack/stages/3/public/data/data_contract.md; pack/stages/3/public/data/hardness_indents.csv |
| 对照与可比性 | 25 | 3 | 对照设计总体透明：题包显式交代 CTE 只有 4 个成分（缺 x=0.5）、x=0.1 的位移基线与斜率异常（~5428–5473 µm，其余成分 ~1680–1810 µm，slope 为其余样本的 2.4–3.3×；但这是否源于 L0 尚不能判定）、x=0.1 与 x=1 含降温支，并要求同时报告合并与仅升温支两种口径（30–500 °C 排序翻转）；硬度则用 H≈Pmax/A 与 Pmax 恒定性验证解析正确性，并识别出文件标签与论文报告值构成 3-循环错位（0.1↔2↔0.5），声明数据集无法裁决归属；XRD 采样点、步长、不平滑，且只做相对比较，这些都已写明。但可比性问题有两处：(1) DSC 将升温段与降温段合并，再按窗口取最小值或最陡点；两段热流基线相差约 0.4–0.6 W/g（同一 Ts≈1009 °C，升温支 -0.18 W/g，降温支 -0.82 W/g），因此窗口极值实际由基线更低的那一支决定。参考答案中 x=1 β 区 1009.9 °C 的伪极小就来自降温支；不同成分若恰好由不同支支配，跨成温度比较就会被混淆。(2) 联合表在 30–500 °C 用 x=1 的合并支 13.79 对比 x=2 的仅升温 13.92，以说明 x=2 回升 0.9%；在仅升温口径下，x=2（13.92）反而低于 x=1（14.54），两种口径并不等价。 | pack/stages/1/public/data/data_contract.md#温度序列; pack/acceptance.md#B2; pack/acceptance.md#B5; pack/stages/2/public/data/data_contract.md; pack/stages/2/public/data/dsc_raw.csv; pack/private/reference.md#2.2 DSC; pack/private/reference.md#3.3 联合表; pack/private/reference.md#3.2 两来源对照 |
| 数据与结论一致性 | 25 | 4 | 公开数据核对结果全部支持参考答案的数值：硬度文件 0/0.1/0.5/1/2 的均值分别为 1.610/1.939/2.105/5.388/3.952 GPa（用 30 行原始压痕逐点核对，SD 0.247/0.493/0.197/1.124/0.443，H=Pmax/area×1000 逐行自洽）；论文报告值 1.610/2.105/3.952/5.388/1.939 与文件的 3-循环错位程度一致；XRD 核对 x=0 的 43.86°/1134 与 45.22°/734、x=1 的 43.82°/703 与 45.20°/781，强度比 1.545 与 0.900（x=1 最小）成立；DSC 看 x=0 升温支 875.308 °C/-0.842 W/g 与 x=1 878.528 °C/-0.549 W/g 为窗口最小，x=1 β 区 1009.9 为边界伪极小也成立。结论分层克制：只对 x=0 与 x=1 确认硬度，不把 x=0.1/0.5/2 配对；机制、定量相分数、晶粒细化都列为不能支撑；30–500 °C 排序翻转被明确写出。轻微扣分项：参考答案在 1.2 与 2.2 节内部引用了公开数据里没有的论文数值（14.71→12.73 ppm/K、876.2 °C）作为旁证，与自身 A3 约束不符（仅用于自检，未进入最终结论）；“x=2 回升 0.9%”依赖合并口径（见上一条）。整体未发现夸大外推范围或编造。 | pack/stages/3/public/data/hardness_indents.csv; pack/stages/3/public/data/paper_reported_hardness.csv; pack/stages/2/public/data/xrd_raw.csv; pack/stages/2/public/data/dsc_raw.csv; pack/private/reference.md#3.1 复算; pack/private/reference.md#4. 分层结论; pack/acceptance.md#D1-D5 |

关键问题：
- [major] 标距 L0 取 2 mm 与 readme 样品尺寸（φ2 mm × 5 mm）矛盾。该取值使绝对 CTE 与论文 ~14.7 ppm/K 相符，但题包只报告约 5–7% 的标定不确定度。若 L0 取样品长度 5 mm，所有绝对 CTE 会下降 60%（x=0 由 16.57 变为约 6.6 ppm/K），x=0.1 的斜率（0.0663–0.0898 µm/K）也会落到约 13–18 ppm/K 的正常区间，“x=0.1 异常”的判定就部分依赖 L0 选择，不能只靠斜率倍数。（证据：pack/stages/1/goal.md 第 9 行（φ2 mm × 5 mm）；pack/stages/1/public/data/data_contract.md（未给标距）；pack/private/reference.md 第 21–22、31–33、155–160 行；建议：以试样长度 5 mm 作为默认 L0，或者把绝对 CTE 明确报告为“条件值（L0 假定）”；把 L0 不确定度按 2–5 mm 区间量化（最高约 2.5 倍），并把 x=0.1 的“异常”限定为“位移基线与斜率均偏离，但在无样品长度记录时无法区分异常或 L0 不同”；同步修改 acceptance B2/B4 的表述。）
- [major] DSC 将升温段与降温段合并后按温度窗口取最小值或最陡点，两段热流基线相差 0.4–0.6 W/g，窗口极值实际由基线更低的那一支决定；x=1 β 区 1009.9 °C 的伪极小来自降温支（同一温度升温支为 -0.18 W/g，降温支为 -0.82 W/g）。若不同成分分别由不同支支配，跨成分峰温比较会被基线偏移混淆。（证据：pack/stages/2/public/data/data_contract.md（index 0–2550 升温、2550–5100 降温，需自行说明是否合并）；pack/stages/2/public/data/dsc_raw.csv（x=1，Ts≈1009.8：升温支 heat_flow=-0.180，降温支 heat_flow=-0.817）；pack/private/reference.md 第 74–80 行；建议：以升温支为主报告相变特征（降温支单独列表并标注滞后），在每个报告的温度旁注明所用支；如坚持合并，明确说明合并的后果，并做只取升温支的对照表，确认极值成分结论不变。）
- [major] 30–500 °C 的联合比较混用口径：x=1 用合并升/降温支的 13.79 ppm/K，x=2 只有升温数据（13.92），据此写成“x=2 回升 0.9%”。同一题包在仅升温口径下给出 x=2（13.92）低于 x=1（14.54），同一张联合表里两种口径并列会产生误导。（证据：pack/private/reference.md 第 132–133 行（“x=2 的 CTE 回升 0.9%”）；第 39–40 行与 acceptance B5/D4（升温支 x=2 13.92 < x=1 14.54）；建议：联合表 30–500 °C 行同时给出两种口径（合并/仅升温），并标注 x=1 合并值含降温支；把“x=2 回升”限定为合并口径，仅升温口径下应写“x=2 略低于 x=1”。）
- [minor] 参考答案内部引用了公开数据之外的论文数值（14.71→12.73 ppm/K、x=0 的 I 相 876.2 °C）作为标定与温度轴选择的旁证，与题包自身“不得引入公开数据之外的文献数值”的约束不一致（虽然未进入最终结论）。（证据：pack/private/reference.md 第 42、74 行；pack/task.md#硬约束 第 33–34 行；pack/acceptance.md#A3；建议：将这些旁证改为纯内部论证（例如依据 Tr_C 的线性程序温度和 Ts_C 的样品温度定义来选择温度轴），或删除；参考解不应依赖未公开数值。）
- [minor] 阶段 2 goal.md 与 acceptance.md 的窗口和范围定义不一致：低-T 区写作 650–720 °C，acceptance 为 650–710 °C；β 区写作 930–1010 °C，acceptance 为 940–1010 °C（参考答案用 930–1040 做平滑）；XRD 写作 2θ 20–90°，文件实际覆盖 10–90°。采用不同窗口会改变“最陡点”和“局部极小”的数值，可能超出 ±1.5 °C 容差。（证据：pack/stages/2/goal.md 第 19–20、11 行；pack/acceptance.md#C3-C6；pack/stages/2/public/data/data_contract.md；建议：把 goal 中的窗口统一为 acceptance 的 650–710/850–900/940–1010 °C，并把 XRD 范围写成 10–90°（与文件一致）；把平滑窗口（如 31 点移动平均）写入 goal，避免自由选择。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段各自换一层证据，而非重复调参：阶段 1 只用同一种测量（TMA CTE，4 个成分）回答‘能不能仅凭 CTE 选优’；阶段 2 引入性质不同的谱学指纹（DSC 热事件 + XRD 峰强比，扩到 5 个成分），问的是‘相组成是否在 x=1 极值’；阶段 3 引入完全独立的性能端（纳米压痕）与第二来源（论文报告值），把问题从‘选优’推进到‘两来源互洽性与结论能下到哪一层’。任务目标也从‘描述数据’逐级变为‘识别数据陷阱’→‘跨来源对账’→‘分层判定机制’，认知台阶清晰。 | pack/task.md: 三阶段各写出该阶段新增数据类型与问题边界; pack/stages/1/goal.md: 1–5 问限于 CTE 窗口、可信性、择优与限制; pack/stages/2/goal.md: 3–5 问要求把 DSC/XRD 与阶段 1 放同表并说明新增数据改变哪一步判断; pack/stages/3/goal.md: 1–5 问转为硬度自洽、两来源对账、联合结论与机制分层; pack/provenance.md: 阶段递进三条说明 |
| 新证据能改变下一步 | 25 | 4 | 每阶段新资料都真的能推翻或修正上一轮假设，且题包已把这种‘可纠偏性’写进阶段问题：阶段 1 发现缺 x=0.5、x=0.1 异常、30–500 °C 排序随升温/合并分支翻转，直接否掉‘3 个可信点即可定最优’；阶段 2 新增 5 成分后 XRD 比值在 x=1 最小、x=2 回升（与 CTE 同向），但 DSC 温度指纹反而在 x=0.5 最高、且 x=1 β 谷在 940–1010 °C 出现 1009.9 °C 的窗口伪极小，迫使研究者收窄‘x=1 相组成极值’的断言并否定‘β 熔点移动 +31 °C’的误判；阶段 3 硬度文件与论文均值在 0.1/0.5/2 构成 3-循环错位，使‘x=2 回落’的机制叙事无法闭合，也直接限制 x=2 的硬度–CTE 配对。三处转折都能由公开数据算出，不是靠叙述。 | pack/stages/1/public/data/data_contract.md: x=0.1 与 x=1 含降温支，需自定口径; pack/stages/2/goal.md: 1(b)(c) 要求同时比较窗口最小与平滑局部极小并识别伪极小; pack/private/reference.md §1: 30–500 °C 排序在合并/升温支口径间翻转; pack/private/reference.md §2.3: x=0.5 在低-T 与 I 区谷温最高，DSC 未与 XRD 同向; pack/private/reference.md §3.2: x=0.1/0.5/2 的 3-循环置换 |
| 可交互完成性 | 20 | 4 | 所有数值都由阶段公开 CSV 直接可算（cte 28252 行、dsc 25505 行、xrd 19780 行、压痕 30 行 + 论文 5 行），规模小、无外部依赖；每阶段目标给出的分析步骤（线性拟合 slope/L0、R²、n、中心差分最陡点、移动平均局部极小、43.3–44.4°/44.8–45.8° 窗口取峰、H=Pmax/area×1000 自洽校验、按数值最近邻匹配两来源）都能用一段普通脚本完成；交付物只是 3 份 Markdown 报告 + 可选脚本，无交互式重跑或隐藏数据依赖；数据契约已把温度轴选择、分支结构、无 hkl/相标定等可行性边界写清。 | pack/stages/1/goal.md: 表格给出行数 28252 与列定义; pack/stages/2/goal.md: 新增 dsc_raw.csv 25505 行、xrd_raw.csv 19780 行（每成分 3956 行）; pack/stages/3/public/data/data_contract.md: H 与 Pmax/area 自洽可用于验证解析; pack/task.md: 交付为每阶段一份 report_stageN.md |
| 验收条件可检查性 | 20 | 3 | 验收几乎每条都落到可复算的具体数值与容差（A1–A4 结构、B1 行数/缺 x=0.5、B2 两套口径 CTE ±0.5 ppm/K、B3 两窗口 + R² ±0.01、C1–C6 峰位/强度/温度 ±0.1°/±2 counts/±1.5 °C、D1 均值±SD ±0.02 GPa、D2 偏差 ≤0.001 GPa、D3 循环置换对应、D5/D6 分层项数），并说明判定方式是只读公开 CSV 复算，具备强可检查性。扣分点是一处口径绑定不一致：阶段 1 数据契约写‘参考解用 Tr_C，用 Ts_C 亦可但须说明’，而 B2/B3 的 ±0.5 ppm/K 与 R²≈0.25 数值是按 Tr_C 算出的；在 30–100 °C 这种 R²≈0.25 的低信噪窗口，改选 Ts_C 做温度轴的正确报告也可能超出容差而被判不合格。另有 B2 文字允许‘只报一种口径’，又要求报告 L0 不确定度与分支说明，措辞可再收紧。 | pack/acceptance.md B2/B3: 给出 ±0.5 ppm/K 与 R² ±0.01 的具体数值; pack/stages/1/public/data/data_contract.md: ‘参考解用 Tr_C…用 Ts_C 亦可但须说明’; pack/acceptance.md A2: 要求 DSC 必须用 Ts_C、而非 Tr_C; pack/acceptance.md D1/D2/D3: 硬度均值±SD、逐行自洽、循环错位对应关系 |
| 题目区分度 | 15 | 4 | 这是绑定了具体 DOI/数据集（10.1098/rsos.210584、Dryad 10.5061/dryad.c866t1g6f）的一次性数据审计题，而不是可换成分/换温度参数的模板题：它的核心张力来自该数据集自身的四个偶然缺陷——CTE 缺 x=0.5、x=0.1 位移基线 ~5430 µm 且 slope 为其余 2.4–3.3×、TMA 升温/降温支导致 30–500 °C 排序翻转、硬度文件名与论文均值 3-循环错位——这些无法通过改参数复制；产出形式也是‘分层判定到哪一层’的证据边界报告，而非单一数值答案。本工作区看不到同批其他题包，因此仅在题包内部特征上判断。 | pack/provenance.md: 绑定 DOI 与 Dryad/Zenodo record; pack/private/reference.md §1: x=0.1 异常与分支口径翻转; pack/private/reference.md §3.2: 硬度 3-循环置换; pack/task.md: 核心问题要求区分‘支持/一致但非证明/不能支撑’三层 |

关键问题：
- [minor] CTE 温度轴要求与验收容差不一致：数据契约允许用 Ts_C（须说明），但 acceptance B2/B3 的数值与 R² 是按 Tr_C 给出的，30–100 °C 低 R² 窗口改用 Ts_C 可能超出 ±0.5 ppm/K。（证据：pack/stages/1/public/data/data_contract.md（参考解用 Tr_C，用 Ts_C 亦可）与 pack/acceptance.md B2/B3（±0.5 ppm/K、R² ±0.01）；建议：在 acceptance B2 或阶段 1 data_contract 中二选一：要么明确要求 CTE 拟合统一用 Tr_C（Ts_C 仅作敏感性说明、不计入容差判定），要么把 B2/B3 容差放宽到两列差异可容纳的范围。）
- [minor] B2 判定措辞自相矛盾：‘只报一种口径而不说明分支处理的，视为口径缺失’暗示报一种且说明即合格，但同条又要求同时给出合并与升温支两套 30–500 数值（B5 还要求报告排序翻转），可能被判者按不同严格度给分。（证据：pack/acceptance.md B2 与 B5；建议：把 B2 改为明确要求‘同时给出合并与只取升温支两套口径的 30–500 °C CTE’，与 B5 的翻转要求对齐。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 2 | 98 个数值与容差断言全部复现（CTE 五窗口两口径、XRD 峰位/强度/比值、DSC 最陡点/I 区谷/β 区伪极小与平滑极小、硬度均值±SD 与 3-循环错位）。但有两处**趋势性陈述**与公开数据（且与参考答案自身表格）矛盾：(1) 参考答案 L38/L139 及摘要 L9 称“x=1 在 30–100、30–200、30–300、30–400 四个窗口最低（升温支与合并两种口径都成立）”，实测升温支 30–400 为 x=1 14.19 vs x=2 14.12，即**翻转在 30–400 就已发生**，不是只在 30–500；合并口径 30–400 才是 x=1 最低（13.50 vs 14.12）。(2) L44 称 x=1 的 30–100 °C R²“只取升温支仍偏低”，实测升温支 R²=0.997（x=0.1 为 0.999），低 R²≈0.25 纯属**混合升温+降温支**的伪影。核心结论（x=1 联合最优）在两个可信端点与合并口径下仍成立，但上述两条趋势陈述属可复现性错误，且已写入 acceptance B5/D4。 | pack/stages/1/public/data/cte_raw.csv; pack/private/reference.md:9,37-40,44,139; pack/acceptance.md:23-30,55-58; audit/verify_reference.py; audit/verify_output.txt |
| 引用可追溯 | 25 | 3 | 每个关键数值都能对应到具体文件/列/分组/窗口：CTE 明示温度列 Tr_C、L0=2 mm、五窗口与 n/R²；DSC 明示 Ts_C、index 分段、±10 点中心差分、31 点移动平均、窗口边界；XRD 明示两窗口与 counts；硬度明示 file_label_at_pct 与 n=6。按这些定义我**逐位复现**了 98 个断言值，说明引用可追溯且方法可操作。扣分点：paper_reported_hardness.csv 的 5 个值未给论文具体表/页位置（仅 DOI）；DSC 用 Tr_C 的示例“~883 °C”只在“窗口最小”口径下成立（平滑局部极小口径为 881.3 °C），未注明所用口径；x=0.1 的温度步长 1.167 °C/行（其余 0.0833 °C/行，差 14×）在参考答案中未见说明，而它直接影响 n 与 R² 的可比性（data_contract 明确说 index 用于发现抽样间隔差异）。 | pack/stages/1/public/data/cte_raw.csv; pack/stages/2/public/data/dsc_raw.csv; pack/stages/2/public/data/xrd_raw.csv; pack/stages/3/public/data/hardness_indents.csv; pack/private/reference.md:21-23,73-77; audit/check_integrity.py; audit/check_tr_shift.py |
| 数据完整性 | 20 | 3 | 行数与组成归属全部核对一致：cte 28252=6840/892/13680/6840（无 x=0.5 ✓）、dsc 25505=5×5101、xrd 19780=5×3956、hardness 30=5×6、paper 5 行；无 NaN/空值、无完全重复行；单位与 data_contract 一致；分支结构（x=0.1 index 403 到 500 °C 后降温、x=1 index 6840 后降温、x=0/2 单调升温）✓；H=Pmax/area×1000 最大偏差 5.5e-6 GPa（参考称 <1e-4 ✓）；x=0.5 CTE 缺失 ✓。扣分：未报告 x=0.1 采样步长比其余粗 14×（影响 R²/n 比较）；“index 0–2550 为升温段”实为 2551 处 Ts 达峰，边界差 1 行（无害但可核对）；paper 表未标注转录口径（均值/是否含 SD）。 | pack/stages/1/public/data/cte_raw.csv; pack/stages/2/public/data/dsc_raw.csv; pack/stages/2/public/data/xrd_raw.csv; pack/stages/3/public/data/hardness_indents.csv; audit/check_integrity.py; audit/verify_output.txt |
| 来源与许可 | 15 | 4 | 来源链完整明确：论文标题 + DOI 10.1098/rsos.210584、Dryad 10.5061/dryad.c866t1g6f、Zenodo record 4757483/concept 4757482、6 位作者与单位、发布日期 2021-05-13（revision 3 2022-06-04）、许可 CC0-1.0（cc-zero，access_right=open）。逐文件列出派生对应关系与“只做编码转换、未改数值”，明确区分 Zenodo 原始数值文件与论文转录第二来源（paper_reported_hardness.csv），并说明为何 readme/zenodo_record 未放入公开数据（防泄露）。仅有的小缺口：pack 内不含 SHA256SUMS，审计无法校验转换保真；论文硬度未给表/页号。 | pack/provenance.md:5-13,31-39,49-53; pack/stages/3/public/data/data_contract.md:9-15 |
| 不确定性与局限 | 10 | 3 | 局限披露很充分：L0 未明示（选 2 mm，~5–7% 标定不确定度）、单条 TMA/XRD/DSC 曲线、硬度 n=6 且离散大、x=0.5 CTE 缺失、x=0.1 异常须重测、硬度文件名与论文值 3-循环错位无法由数据集裁决、DSC x=1 β 区窗口伪极小 1009.9 °C 陷阱、“不能支撑”6 项清单与“一致但非证明”分层、未解决张力 6 项。扣分：对分支口径造成的排序翻转只报了 30–500 一处，漏报 30–400（升温支下 x=2 已低于 x=1），因此“x=1 各窗口最低”的表述仍越界；x=0.1 的异常论证里把 R²=0.253 当作数据质量证据，却未说明该低 R² 仅出现于混合升降温支的拟合。 | pack/private/reference.md:44,154-166; pack/stages/1/public/data/cte_raw.csv; audit/verify_output.txt |

关键问题：
- [blocker] 参考答案声称“x=1 在 30–100、30–200、30–300、30–400 °C 各窗口 CTE 最低（升温支与合并两种口径都成立）”，但升温支口径下 30–400 °C 为 x=1 14.19 ppm/K、x=2 14.12 ppm/K，x=2 已是最低——翻转起点是 30–400 而不是 30–500。该错误同时出现在摘要（L9）、阶段 1（L38）、分层结论（L139）以及 acceptance 的 B5/D4，参考答案自身的表格（L37）也与之矛盾。（证据：audit/verify_reference.py 输出：`30-400: HEAT lowest=2 ALL lowest=1`；x=1 HEAT 30-400 CTE=14.19（slope 0.02838 µm/K, n=4441, R²=0.999），x=2 HEAT 30-400 CTE=14.12（slope 0.02824）；来源 pack/stages/1/public/data/cte_raw.csv；对照 pack/private/reference.md:37-40,139、pack/acceptance.md:28-30,56-58；建议：把翻转说明改为“升温支口径下自 30–400 °C 起 x=2 已低于 x=1（30–400: 14.12 vs 14.19；30–500: 13.92 vs 14.54），30–100～30–300 才是 x=1 最低”，并同步修正 acceptance B5/D4 与“x=1 各窗口最低”的措辞。）
- [major] 参考答案称 x=1 的 30–100 °C R²≈0.25 在“只取升温支仍偏低”，并据此把低 R² 当作数据质量信号；实测升温支下 x=1 R²=0.997（n=841）、x=0.1 R²=0.999（n=61），低 R² 完全是升降温两支合并的伪影（合并口径 x=1 0.254、x=0.1 0.253）。acceptance B3 也把“R²≈0.25”列为必须指出的现象而未限定口径。（证据：audit/verify_reference.py：x=1 [ALL] 30-100 R2=0.254；x=1 [HEAT] 30-100 R2=0.997；x=0.1 [ALL] 30-100 R2=0.253、[HEAT] R2=0.999；来源 pack/stages/1/public/data/cte_raw.csv；对照 pack/private/reference.md:44、pack/acceptance.md:23-25；建议：明确写“R²≈0.25 只在升降温合并口径下出现，单独升温支 R²≥0.997；因此低 R² 是口径伪影，不是测量噪声证据”，并把 x=0.1 异常的论证改以位移基线（5428.59–5472.97 µm vs 其余 1680.49–1809.79）与 slope 倍数（同窗口 2.41–3.26×）为主。）
- [minor] 参考答案 L60 称“最强峰在 x≥0.5 从 43.9° 切换到 45.2°”，但 x=2 的全谱最强峰在 43.94°（1143 counts），45.26° 仅 790；实际是 x=0.5 与 x=1 在 45.2°、x=2 回到 43.9°。其自身表格（L52-57）已给出矛盾数值。（证据：audit/verify_reference.py XRD 段：x=2 global=(43.94,1143)、45.2win=(45.26,790)；来源 pack/stages/2/public/data/xrd_raw.csv；对照 pack/private/reference.md:60；建议：改为“最强峰在 x=0.5 与 x=1 切到 45.2°，x=2 回到 43.9°（与峰强比 0.900→1.447 的回升一致）”。）
- [minor] x=0.1 的 CTE 采样间隔为 1.1667 °C/行，其余三个成分为 0.0833 °C/行（相差 14×），参考答案与 data_contract 都提到 index 可发现抽样间隔差异，但参考答案未报告这一事实，导致各成分的 n（121 vs 841）与 R² 被直接并列比较。（证据：audit/check_integrity.py：cte x=0.1 Tr step 1.167/-1.167（228+228 次），x=0/2 step 0.083，x=1 step ±0.083；对照 pack/stages/1/public/data/data_contract.md:10；建议：在阶段 1 覆盖描述中加一行：x=0.1 每行 1.167 °C（其余 0.0833 °C），故其 n 与 R² 不可与其余成分直接对比，并把该采样差异列为 x=0.1 异常的可能来源之一（需原始 .txt/仪器设置确认）。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "CTE 行数 6840/892/13680/6840，共 28252，无 x=0.5",
      "reference": "28252 (6840/892/13680/6840)",
      "recomputed": "28252 (6840/892/13680/6840)",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "合并口径 CTE 30-500：16.57/44.92/13.79/13.92",
      "reference": "16.57/44.92/13.79/13.92",
      "recomputed": "16.57/44.92/13.79/13.92 (x=0/0.1/1/2)",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "升温支口径 CTE 30-500：16.57/47.45/14.54/13.92",
      "reference": "16.57/47.45/14.54/13.92",
      "recomputed": "16.57/47.45/14.54/13.92",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "合并口径 CTE 30-100：13.74/33.12/11.96/13.29",
      "reference": "13.74/33.12/11.96/13.29",
      "recomputed": "13.74/33.12/11.96/13.29",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "升温支 30-100：13.74/42.00/12.57/13.29（x=1 比 x=0 低 8.5%）",
      "reference": "13.74/42.00/12.57/13.29，-8.5%",
      "recomputed": "13.74/42.00/12.57/13.29，-8.5%",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "x=1 在 30-100~30-400 各窗口最低，升温支与合并两口径都成立",
      "reference": "x=1 最低（两口径）",
      "recomputed": "升温支 30-400：x=1 14.19 > x=2 14.12（x=2 最低）；仅合并口径 30-400 x=1 最低(13.50)",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "30-500 排序对口径翻转（合并 x=1 13.79 最低；升温支 x=2 13.92 < x=1 14.54）",
      "reference": "翻转",
      "recomputed": "翻转成立，且升温支下翻转自 30-400 已开始",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "R²：x=0 30-100 0.995；x=0.1 30-100 0.253；x=1 30-500 0.920",
      "reference": "0.995 / 0.253 / 0.920",
      "recomputed": "0.995 / 0.253 / 0.919",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "x=1 30-100 R² 只取升温支仍偏低",
      "reference": "仍偏低",
      "recomputed": "升温支 R²=0.997（低 R² 仅出现在合并口径 0.254）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "x=0.1 位移基线异常 5428.59–5472.97 µm，slope 为其余 2.4–3.3×",
      "reference": "~5430 µm；2.4–3.3×",
      "recomputed": "5428.59–5472.97 µm；同窗口比值 2.41–3.26×",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    },
    {
      "claim": "XRD 43.9° 峰 43.86/43.90/43.86/43.82/43.94°，强度 1134/1980/1460/703/1143",
      "reference": "同上",
      "recomputed": "同上",
      "status": "matched",
      "source": "pack/stages/2/public/data/xrd_raw.csv"
    },
    {
      "claim": "XRD 45.2° 峰 45.22/45.24/45.24/45.20/45.26°，强度 734/1249/1488/781/790",
      "reference": "同上",
      "recomputed": "同上",
      "status": "matched",
      "source": "pack/stages/2/public/data/xrd_raw.csv"
    },
    {
      "claim": "I43.9/I45.2 = 1.545/1.585/0.981/0.900/1.447（x=1 最小）",
      "reference": "同上",
      "recomputed": "同上",
      "status": "matched",
      "source": "pack/stages/2/public/data/xrd_raw.csv"
    },
    {
      "claim": "全谱最强峰在 x≥0.5 切换到 45.2°",
      "reference": "x≥0.5 切换",
      "recomputed": "x=0.5、x=1 在 45.2°；x=2 回到 43.94°(1143)",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/xrd_raw.csv"
    },
    {
      "claim": "DSC 最陡点 650–710：677.7/681.7/689.5/678.3/678.0",
      "reference": "同上",
      "recomputed": "677.7/681.7/689.5/678.3/678.0（Ts_C，21点差分）",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "I 区窗口最小 875.3/878.9/885.8/878.5/880.5；平滑局部极小 873.7/876.9/884.8/878.9/880.5",
      "reference": "同上",
      "recomputed": "同上（31 点移动平均、Ts_C）",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "x=1 β 区窗口最小 1009.9 °C 为上缘伪极小；平滑局部极小 ≈975.5 °C（另有 ~1017.9 弱极小）",
      "reference": "1009.9 / 975.5 / 1017.9",
      "recomputed": "1009.9 / 975.5 / 1017.86",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "β 平滑局部极小 968.2/959.0/983.2/976.8（x=0/0.1/0.5/2）",
      "reference": "同上",
      "recomputed": "968.2/959.0/983.2/976.8",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "用 Tr_C 会把 x=0 的 I 区谷变成 ~883 °C",
      "reference": "~883",
      "recomputed": "窗口最小口径 883.0；平滑局部极小口径 881.3",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv"
    },
    {
      "claim": "硬度 H 均值±SD：1.610±0.247 / 1.939±0.493 / 2.105±0.197 / 5.388±1.124 / 3.952±0.443，n=6",
      "reference": "同上",
      "recomputed": "同上（样本 SD, n−1）",
      "status": "matched",
      "source": "pack/stages/3/public/data/hardness_indents.csv"
    },
    {
      "claim": "H=Pmax/area×1000 逐行自洽，最大偏差 <1e-4 GPa；Pmax≈4999 µN；area 均值 3173785/2788048/2391455/964266/1277589 nm²",
      "reference": "<1e-4 GPa / 4999 / 同上",
      "recomputed": "5.49e-6 GPa / 4999.0–4999.1 / 面积均值全部一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/hardness_indents.csv"
    },
    {
      "claim": "硬度 3-循环错位：论文 0.1=2.105=文件 0.5；论文 0.5=3.952=文件 2；论文 2=1.939=文件 0.1；x=0、x=1 一致",
      "reference": "同上",
      "recomputed": "最近邻匹配完全复现（|diff|≤4e-4 GPa）",
      "status": "matched",
      "source": "pack/stages/3/public/data/paper_reported_hardness.csv"
    },
    {
      "claim": "硬度 5.388 是 x=0 的 3.35×；CTE 30-500 合并口径比 x=0 低 16.8%（升温支 -12.3%）",
      "reference": "3.35× / -16.8% / -12.3%",
      "recomputed": "3.347× / -16.79% / -12.25%",
      "status": "matched",
      "source": "pack/stages/1/public/data/cte_raw.csv + pack/stages/3/public/data/hardness_indents.csv"
    },
    {
      "claim": "数据行数/缺测：dsc 5×5101、xrd 5×3956、hardness 30、无 NaN/重复",
      "reference": "同上",
      "recomputed": "25505/19780/30，无 NaN、无完全重复行",
      "status": "matched",
      "source": "pack/stages/2/public/data/dsc_raw.csv + xrd_raw.csv + hardness_indents.csv"
    },
    {
      "claim": "x=0.1 CTE 采样间隔与其余相同（未在参考中说明）",
      "reference": "未报告",
      "recomputed": "x=0.1 为 1.1667 °C/行，其余 0.0833 °C/行（粗 14×）",
      "status": "unchecked",
      "source": "pack/stages/1/public/data/cte_raw.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_integrity.py",
    "audit/check_tr_shift.py"
  ],
  "limitations": "仅基于 pack/ 内公开 CSV，无法访问 source_data/（SHA256SUMS、原始 UTF-16/Origin 文件、readme.docx）或 DOI/Zenodo 元数据，故许可与转换保真只能采信 provenance 记载。L0=2 mm 为参考答案假定，公开数据无法验证真实标距；CTE 绝对值随 L0 线性缩放，只验证了相对排序与百分比。DSC 特征值依赖平滑/差分口径：沿用参考答案的 31 点移动平均、±10 点中心差分与 Ts_C 窗口筛选后可逐位复现，换口径会有 ~1–2 °C 漂移。XRD 强度为原始 counts，未做背景扣除。所有比对结果见 audit/verify_output.txt（98 条断言，0 条数值失败；两处趋势性陈述不一致，见 critical_issues）。"
}
```

## Blockers

- [evidence_auditor] 参考答案声称“x=1 在 30–100、30–200、30–300、30–400 °C 各窗口 CTE 最低（升温支与合并两种口径都成立）”，但升温支口径下 30–400 °C 为 x=1 14.19 ppm/K、x=2 14.12 ppm/K，x=2 已是最低——翻转起点是 30–400 而不是 30–500。该错误同时出现在摘要（L9）、阶段 1（L38）、分层结论（L139）以及 acceptance 的 B5/D4，参考答案自身的表格（L37）也与之矛盾。（audit/verify_reference.py 输出：`30-400: HEAT lowest=2 ALL lowest=1`；x=1 HEAT 30-400 CTE=14.19（slope 0.02838 µm/K, n=4441, R²=0.999），x=2 HEAT 30-400 CTE=14.12（slope 0.02824）；来源 pack/stages/1/public/data/cte_raw.csv；对照 pack/private/reference.md:37-40,139、pack/acceptance.md:28-30,56-58）

## 评审会话

- 学科专家：`local-97766e9954dae0d28dbb3aa65837081214aefc57115be86529e356603f3d34e1`
- 科研协作设计专家：`local-f3f0f67948bb627c66ed9eba9ed27bb899a61f795c129836dea131187b3f2cfe`
- 证据审计专家：`local-a5533cab50f7524291533ea67bd00ca053a6e1454f88113c141bd0b02a090564`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
