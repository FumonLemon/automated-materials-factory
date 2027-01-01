# 题包评审报告：mat_vitrimer_can_2026_tg_ea_decoupling / 20270101-2028-mat_vitrimer_can_2026_tg_ea_decoupling-r1

- 轮次：r1 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:29:16+08:00 · 完成：2027-01-01T20:29:16+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包科学逻辑成立且数值可复算：抽检 DMA Tg/模量、shipped Arrhenius 拟合、拉伸统计与 TGA Td5 均与公开 CSV 一致，结论未过度外推；仅余 shipped 时间单位未注明、DSC 升温速率缺失、阶段 2 换算表述与几处小数值/表述瑕疵，属 minor。 |
| 科研协作设计专家 | 95.0 | pass | 三阶段递进清晰，每轮新数据都真正改变结论方向，数值验收具体、可复算，任务依托真实数据冲突，区分度足够；只有若干小的表述和一致性瑕疵。 |
| 证据审计专家 | 95.0 | pass | 所有关键数值、拟合参数、行数与排序结论都由独立代码从公开 CSV 精确复现，引用与许可信息完整，局限说明充分；唯一问题是 TGA 残炭的“800 °C”标签与实际取曲线末点值的规则不符（数值差 ≤0.16 个百分点，结论不变）。 |

- **总分：94.58 / 100**（三角色等权平均，最低角色 93.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且有明确物理含义：vitrimer 在 T>Tg 的松弛速率常被归因于网络刚性/Tg，本任务把该默认假设转成可证伪陈述（同温下 Tg 最高者是否最慢、Ea 最高者是否最慢）。领域知识无硬错误：tan δ 峰值定义 Tα 但高于 DSC 台阶中点、Arrhenius 拟合仅适用于 T>Tg 橡胶区、Ea 与 ln A 在 4 点拟合中强相关、VU 网络靠转氨交换松弛而无法由现有数据直接测得交换速率，这些都处理正确。唯一逻辑张力在于用不同 T−Tg 的同温比较去否证『Tg 决定速率』，但题包在各阶段与最终判决中都将『同温=同 T−Tg』降级为假设，未把混杂当作证实。 | pack/task.md#研究背景（把『网络越刚性→松弛越慢』转成可证伪陈述）; pack/stages/1/goal.md#必须完成的工作 5（要求指出反例并说明否证了什么陈述）; pack/private/reference.md#阶段 1 参考答案（同温比较混杂 T−Tg，明确声明阶段 1 不做归一化）; pack/private/reference.md#最终判决（把同温等价同 T−Tg、机理归因降级为假设） |
| 量纲、单位与条件 | 25 | 3 | 绝大多数单位与条件完整正确：Tg °C、E′ Pa→MPa、时间 s、1000/T 单位 K⁻¹、R=8.314462618 J/mol/K、Ea kJ/mol、Td5 °C、残炭 %、拉伸 MPa/GPa，DMA 条件（1 Hz, 3 °C/min, 0.01% 应变）、TGA 条件（N₂, 10 °C/min, 25–800 °C）、松弛温度窗都写明；shipped 拟合的 slope=12.86 K→Ea=106.9 kJ/mol 量纲换算正确（已按 csv 复算）。扣分点有三：一是 stage 2 goal 中公式写成『Ea[kJ/mol] = R·slope/1000×1000』与『(Ea/R)·(1000/T)·(1/1000)』，形式量纲混乱（数值恰巧对，因为 1000 因子抵消）；二是 arrhenius_shipped.csv 的 README 只写『ln_t，时间的原始单位见源表，未换算』，未把时间单位落到 s，而阶段 2 的核心交付『140 °C 预测 t 与实测 t₁/e 对照』正依赖该单位，只能靠数量级反推；三是 DSC 曲线 README 只说明为单次 0→200 °C 升温段，未给升温速率，而 DSC Tg 中点与速率相关。另 DMA 列 README 自述可能是复合剪切模量列却按 E′ 报告，命名与量纲有残余歧义（已披露）。 | pack/stages/2/goal.md#必须完成的工作 1（Ea = R·slope/1000×1000 表述）; pack/stages/2/public/data/README.md#arrhenius_shipped.csv（ln_t 时间单位未换算/未注明）; pack/stages/3/public/data/README.md#dsc_curves.csv（只写 0→200 °C 升温段，无升温速率）; pack/stages/1/public/data/README.md#dma_sweeps.csv（复合剪切模量列按原列名照录）; pack/stages/1/public/data/dma_sweeps.csv（P1T,50.2 °C,1.71663e+09 Pa → 1716.6 MPa，与参考表一致） |
| 对照与可比性 | 25 | 4 | 对照与可比性处理得相当细致：所有松弛数据带 T−Tg 列并声明阶段 1 不归一化；原始/回收态成对比较（DSC、TGA、拉伸）；X1T recycled DSC 明确缺失且不插补；每条松弛曲线无重复、拉伸 n=4/5 < ReadMe 要求的 ≥6、X1T 原始组强度 SD=10.2 MPa 以至于回收组提升被降级，都在局限中写明；shipped 与 own 两条路线差异被独立量化，未混用；DSC vs DMA 对照给出方向性解释（速率/定义差异使 tan δ 峰值高于中点）。小瑕疵：跨样品 Ea 比较所用的温度窗/T−Tg 窗本身不同（P3T 测于 +35～+65 °C，X1T 测于 +10～+40 °C），这一可比性混杂未在阶段 2 局限里正面列出，只以『Ea 绝对值不宜作机理定论』概括。 | pack/stages/1/goal.md#提示与边界（同温比较不代表同 T−Tg，不做归一化）; pack/private/reference.md#阶段 1 参考答案（16 行松弛表含 T−Tg，P3T +34.9 vs X1T +9.8）; pack/stages/3/goal.md#边界（X1T recycled 不得插补；拉伸 n=4/5 < 6）; pack/private/reference.md#阶段 3 参考答案（拉伸均值±SD 逐组列出，X1T 原始 SD 10.2 MPa 导致判断降级） |
| 数据与结论一致性 | 25 | 4 | 抽检结果全部对得上公开 CSV：P1T DMA tan δ 峰值 1.24383 @116.19 °C（参考 116.2/1.24）、E′@50 °C 1.71663e9 Pa=1716.6 MPa、E′@166.17 °C 4.47e6 Pa=4.5 MPa；P1T shipped 四点 OLS 手算 slope=12.86 K → Ea=106.9 kJ/mol，R²≈0.991；拉伸表四组 n/均值/SD 手算全部复现（P1T 原始 E 3.19±0.07 GPa、强度 44.5±4.3 MPa、X1T 原始强度 35.2±10.2 MPa、X1T 回收 53.1±4.7 MPa）；P1T original TGA 5% 失重点按权重/导数外推约 281 °C（参考 280.7），P1T recycled 约 246 °C（参考 245.6），残炭量级与导数列自洽。结论未外推过头：机理归因、4 点拟合的 Ea–ln A 相关性、无 FTIR/NMR、向 8 配方推广的缺口（X1J/X3J 无 DMA）都作为假设或缺口列出。仅发现参考内部小笔误（最终判决写『shipped Ea P3T 40.3』，表中为 40.4）与一处证据偏薄：用 X1T(97.6 s) 快于 P1T(102.5 s) 作反例，差距仅 5% 且两曲线无重复，应注明属噪声量级；强反例（P3T 289 s）不受影响。 | pack/stages/2/public/data/arrhenius_shipped.csv（P1T 四点，手算复现 106.9 kJ/mol / R²=0.991）; pack/stages/3/public/data/tensile_specimens.csv（P1T/X1T 全部 18 行，均值 SD 可复现）; pack/stages/1/public/data/dma_sweeps.csv#213-215（P1T tan δ 峰值 116.19 °C / 1.24383）; pack/private/reference.md#最终判决（40.3 与表中 40.4 不一致；X1T vs P1T 5% 差距未标注噪声） |

关键问题：
- [minor] stage 2 goal.md 中 Arrhenius 换算表述量纲混乱（『Ea[kJ/mol] = R·slope/1000×1000』、『(Ea/R)·(1000/T)·(1/1000)』），虽因 1000/T 约定数值恰好正确，但会误导拟合脚本实现。（证据：pack/stages/2/goal.md#必须完成的工作 1；pack/private/reference.md#阶段 2 公式（Ea[kJ/mol]=R·slope）；建议：改为 slope=12.86 K 时 Ea=1000·R·slope J/mol=R·slope kJ/mol，并统一写成 ln t = ln A + (Ea/R)(1/T)，x=1000/T 时 slope=Ea/(1000R)。）
- [minor] arrhenius_shipped.csv 的 README 未把 ln_t 还原为可读单位（仅称『时间的原始单位见源表，未换算』），导致阶段 2 要求的『140 °C 预测 t 与实测 t₁/e 对照』只能靠数量级反推单位为秒。（证据：pack/stages/2/public/data/README.md#arrhenius_shipped.csv；pack/stages/2/goal.md#必须完成的工作 3；建议：在 README 中注明源表时间为 s（exp(ln_t) 给出 285.9 s 量级），或明确标注『单位推断为 s，需以源表核对』。）
- [minor] 阶段 3 DSC 公开说明缺少升温速率，而 DSC Tg 中点依赖扫描速率；源文件又只含单次升温段（ReadMe 描述为 heat-cool-heat），使 Tg 绝对值的条件不完整。（证据：pack/stages/3/public/data/README.md#dsc_curves.csv（仅注明 0→200 °C，无 °C/min）；建议：在 README 中补记源数据或 ReadMe 记载的升温速率，并明确所给曲线段对应第几次扫描；若源数据确实未载，则在数据条件处标为未知并在局限中列出。）
- [minor] 跨样品 Ea 比较的温度窗与 T−Tg 窗不同（P3T 测于 T−Tg≈+35～+65 °C，X1T 仅 +10～+40 °C），在 vitrimer 中 Arrhenius 斜率随距 Tg 距离可变化，该可比性混杂未在阶段 2 局限中正面列出。（证据：pack/private/reference.md#阶段 1 参考答案（T−Tg 列：P3T 34.9–64.9、X1T 9.8–39.8）；pack/stages/2/goal.md#边界（只提 4 点与 Ea/lnA 相关）；建议：在阶段 2 局限中补一条：各配方 Arrhenius 拟合区间对应的 T−Tg 范围不同，Ea 的跨配方排序可能受区间位置影响，不能视为本征活化能排序。）
- [minor] X1T 140 °C（97.6 s）与 P1T 140 °C（102.5 s）仅差 5%，两者均为单条、无重复曲线，被用作『X1T 最快』反例证据偏薄；参考最终判决另有 40.3/40.4 的数值笔误。（证据：pack/private/reference.md#阶段 1 参考答案（X1T 97.6 vs P1T 102.5）；pack/private/reference.md#最终判决（40.3 与表中 40.4 不一致）；建议：将 X1T 快于 P1T 标为『差异在无重复测量的噪声量级，不足以单独作为反例』，反例只保留 P3T（289.0 s，间距约 3 倍）；并把 40.3 更正为 40.4。）
- [minor] DMA 模量列在公共 README 中自述可能是复合剪切模量而按 E′ 列名照录，题面却统一按 E′（MPa）报告并与拉伸 E 并列；玻璃态下 E≈3G，命名歧义会使模量绝对值的物理含义不清（低温橡胶平台量级与结论不受影响）。（证据：pack/stages/1/public/data/README.md#dma_sweeps.csv（『DMA 报告的是复合剪切模量的模量列，按原文件列名照录』）；pack/stages/1/goal.md#必须完成的工作 2；建议：在 goal/验收中统一称『storage modulus (DMA 报告列，原始注释可能为剪切模量)』并在报告中固定注明，避免与拉伸 E 直接混用比较。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段分别完成现象否证、动力学参数拆解和独立验证决策。阶段 1 以 DMA 与 16 条原始松弛曲线提出“单一结构因子（Tg）能否同时解释 Tg 与松弛速率”；阶段 2 引入作者 Arrhenius 表后，比较两条拟合路线并量化 prefactor 补偿，从“现象存在反例”推进到“参数层面解释”；阶段 3 用 DSC 独立复核 Tg 排序，并用回收态数据检验“回收不改变网络化学”的隐含前提，最后汇总形式为“被否证/成立/降级为假设/推广缺口”的判决。三个阶段不是同一问题换参数重复，措辞也明确由现象到机制到边界。阶段 3 的拉伸、TGA 回收态部分与 Tg–Ea 主线略偏，但仍服务于检验前两阶段结论所依赖的前提，故仍给 4 分。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/3/goal.md 第 8 行“验证隐含前提：把‘回收/热压不改变网络化学’当作可忽略的前提是否成立” |
| 新证据能改变下一步 | 25 | 4 | 阶段 2 的新增数据推动假设方向反转：作者 Arrhenius 表与原曲线 1/e 交点不一致（P1T 130 °C 表值约 286 s 对实测 221.5 s），会促使研究者追问作者生成这些表时用了什么处理规则，并比较 shipped 与 own 两条路线，结果 P3T/X3T 的 Ea 排序翻转，同时 prefactor 相差约 20 ln 单位，直接推翻“Ea 高等于松弛慢”。阶段 3 的新 DSC 数据确认 P1T < X1T 的 Tg 排序，但 X1T recycled 的 DSC 缺测会促使研究者追问缺失如何处理，也促使研究者拒绝插补；回收态 TGA 显示 P1T 的 Td5 从 280.7 °C 降到 245.6 °C，说明“回收只打乱动态键”不成立，因此最终结论必须降级。两处新证据都带有“会改变下一步结论”的冲突。 | pack/stages/2/goal.md 第 22 行; pack/private/reference.md 第 76 行; pack/stages/3/goal.md 第 8、22 行; pack/private/reference.md 第 117 行; pack/stages/2/public/data/arrhenius_shipped.csv |
| 可交互完成性 | 20 | 4 | 数据量小且为纯 CSV，例如松弛 38,953 行、DSC 约 5900 行、TGA 4×4620 行，用脚本可在一次会话内完成。方法规定足够明确：tan δ 峰值定义 Tg、线性插值求 G/G₀ 穿越 1/e、ln t 对 1000/T 做最小二乘且接受区间已给、DSC 两段基线中点法、Td5 线性插值。三个阶段交付物格式、精度和代码复现要求也写清了。值得注意的是，DSC 基线取拟合直线还是取区间均值没有写明，拉伸 n 偏小属于数据本身限制，但都在 ±1 °C 或明确写法的容差内可处理。 | pack/stages/1/goal.md 第 15-19 行; pack/stages/2/goal.md 第 18-20 行; pack/stages/3/goal.md 第 20-23 行; pack/stages/3/public/data/README.md 第 15 行 |
| 验收条件可检查性 | 20 | 3 | 验收条目大多能逐项核对：具体交付路径（submission/turn{1,2,3}_report.md）、表格字段、数值与容差（Ea ±0.5、ln A ±0.1、R² ±0.001、时间 ±1 s、DSC ±1 °C、Td5 ±1 °C、残炭 ±0.1%）、必须出现的反例和排序、禁止编造 X1T recycled DSC，以及要求代码可从公开 CSV 复算。扣分点：部分条目难以客观核对，例如“未使用阶段 2/3 数据”“向 8 配方推广的缺口清单”“降级为假设 ≥2 条”只能看文字判断；DMA Tg 容差 ±0.1 °C 只有在题目明确采用网格点峰值时成立，但 goal 只要求“给出所用网格点”，验收条中没有写明不容许插值平滑，容易误判等价方法。 | pack/acceptance.md 第 4-8 行; pack/acceptance.md 第 11-18 行; pack/acceptance.md 第 21-26 行; pack/acceptance.md 第 29-31 行; pack/stages/1/goal.md 第 15 行 |
| 题目区分度 | 15 | 4 | 题目依托具体真实数据集（Zenodo 21096098，生物基 vinylogous urethane vitrimer），核心设计带有数据自带的矛盾：作者随数据集发布的处理表与原始曲线 1/e 路线系统不一致，并且 P3T 低 Ea、高 prefactor 的最慢松弛构成对常见“刚性=慢”默认假设的自然否证；阶段 3 再用回收态 DSC、拉伸、TGA 冲击隐含前提。这属于依赖该数据特异冲突的题，不是换配方或换温度区间的参数重复题。 | pack/task.md 第 3-5、11 行; pack/provenance.md 第 5-12、23-32 行; pack/private/reference.md 第 75-79 行 |

关键问题：
- [minor] 私有参考答案内部数值小不一致：P3T 的 shipped Ea 在表与验收条件中为 40.4 kJ/mol，但在最终判决处写成 40.3。（证据：pack/private/reference.md 第 58 行与第 123 行；pack/acceptance.md 第 12 行；建议：统一为 40.4 kJ/mol。）
- [minor] 阶段 2 目标中的拟合公式写法冗余且容易误读，换算式在一行里出现两次 /1000 和 ×1000。（证据：pack/stages/2/goal.md 第 18 行“ln t = ln A + (Ea/R)·(1000/T)·(1/1000)…Ea[kJ/mol] = R·slope/1000×1000”；建议：改为与参考一致的表述：对 ln t = icpt + slope·(1000/T) 拟合，Ea[kJ/mol] = R·slope（slope 以 K 计）。）
- [minor] 阶段 1 的 DMA Tg 验收容差 ±0.1 °C 只有在取网格点最大值，而不插值或平滑时才成立，题面没有把这层要求写死。（证据：pack/acceptance.md 第 4 行；pack/stages/1/goal.md 第 15 行；建议：在 acceptance 或阶段 1 goal 中明确“Tg 取 tan δ 最大值所在网格点温度，不插值、不平滑”，或放宽为 ±0.3 °C。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用独立脚本重算了参考答案中所有关键数值，结果全部一致。DMA 的 6 个配方 Tg、tan δ 峰值、E′(50 °C) 与 E′(Tg+50 °C) 均精确复现（例如 P1T 为 116.19 °C、1.244、1716.6 MPa、4.5 MPa）。16 条松弛曲线的 t₁/ₑ 与 t₁/₂（例如 P1T 130 °C 为 221.5 s 与 120.6 s，P3T 140 °C 为 289.0 s 与 151.3 s）以及 T−Tg 均逐条匹配。shipped 路线与 own 路线的 slope、Ea、ln A、R²、140 °C 预测 t、两路线 Ea 差、prefactor 差 20.21（倍率 6.005×10⁸）与 13.68（8.72×10⁵）、P1T 130 °C 表值 285.9 s，全部复现。DSC 中点 114.42、110.51、123.65，拉伸 4 组均值±SD，TGA Td5 280.7、245.6、275.9、268.4，均精确匹配。TGA 残炭值 11.59、14.09、12.77、11.82 可用曲线末点规则复现（对应温度 797.0、813.3、812.9、809.1 °C），与参考答案一致。 | audit/verify_reference.py; audit/probe_tga.py; audit/probe_integrity.py; pack/stages/1/public/data/dma_sweeps.csv; pack/stages/1/public/data/stress_relaxation.csv; pack/stages/2/public/data/arrhenius_shipped.csv; pack/stages/3/public/data/dsc_curves.csv; pack/stages/3/public/data/tensile_specimens.csv; pack/stages/3/public/data/tga_curves.csv |
| 引用可追溯 | 25 | 4 | 每个关键数值都绑定到具体的 sample×temperature 或 sample×state 条件行，且公开 CSV 按中文名与条件可以唯一定位（例如“P3T 140 °C 289.0 s”直接对应 stress_relaxation.csv 中 P3T 140 的曲线）。引用路径与 provenance 表逐一对应公开文件名。参考答案提到的内部脚本 evidence/architect_verify.py 不在公开包内，只作为私有复算脚本被引用，不影响公开数据上的可追溯性。 | pack/private/reference.md; pack/provenance.md; pack/stages/2/public/data/arrhenius_shipped.csv |
| 数据完整性 | 20 | 3 | 各行数与 README 声明完全一致（DMA 843、松弛 38953、Arrhenius 16、DSC 5902=1971+1971+1960、拉伸 18=4+4+5+5、TGA 18481=4621+4620+4620+4620）；重复值检查结果为 0；时间列均为单调且无重复；X1T recycled DSC 确实缺失，参考答案未插补；拉伸 n<6 与 X1T 原始 SD=10.2 MPa 已如实指出。唯一瑕疵是：参考答案与验收都把残炭标为“800 °C 残炭”，实际数值取的是各曲线末行（797.0–813.3 °C）；若严格在 800 °C 取值，P1T recycled 为 14.16、X1T original 为 12.88、X1T recycled 为 11.98，与参考答案相差 0.07、0.11、0.16 个百分点，其中两个超出验收的 ±0.1% 容差（结论方向不变）。 | audit/probe_integrity.py; audit/probe_tga.py; pack/stages/3/public/data/tga_curves.csv; pack/stages/3/public/data/README.md |
| 来源与许可 | 15 | 4 | provenance 与各阶段 README 明确给出 Zenodo record 21096098、DOI 10.5281/zenodo.21096098、论文 DOI 10.1021/acspolymersau.6c00063、版本 1.0（2026-07-01）、作者列表以及 CC-BY-4.0 许可和署名/派生说明；派生规则（列拆宽、去空行、不插值）与源文件映射表齐全；未放入公开区的 FTIR/NMR/ReadMe/SHA256SUMS 已列出，并说明缺失原因。 | pack/provenance.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md |
| 不确定性与局限 | 10 | 4 | 参考答案主动列出多个边界：同温比较混杂 T−Tg（X1T 仅 +9.8 °C，P3T +34.9 °C）；每配方仅 4 个温度点、Ea 与 ln A 强相关；作者 shipped 表的处理规则未记录，且与 1/e 路线不同源；X1T recycled DSC 缺失未插补；拉伸 n<6、X1T 原始离散大；FTIR/NMR 未解析；没有重复松弛曲线。机理归因、“回收前后网络相同”、向 8 配方推广均明确降级为假设，并给出所需补充证据。 | pack/private/reference.md; pack/acceptance.md |

关键问题：
- [minor] “800 °C 残炭”标注与实际复算规则不一致：参考答案的残炭值（P1T original 11.59、P1T recycled 14.09、X1T original 12.77、X1T recycled 11.82）是各 TGA 曲线最后一个数据点的值，对应温度分别为 797.01、813.27、812.88、809.12 °C，并非 800 °C。P1T original 曲线终止于 797.01 °C，在 800 °C 无法取值。（证据：audit/probe_tga.py 输出：P1T original last (797.01, 11.5899)；P1T recycled last (813.27, 14.091)；X1T original last (812.88, 12.7675)；X1T recycled last (809.12, 11.8188)。在 800 °C 附近首点则为 14.1579/12.8759/11.9807，与参考答案相差 0.07 (P1T recycled) 等；与验收 ±0.1% 容差相比，X1T 两组差 0.11 与 0.16 个百分点。；建议：把定义改为“曲线终值残炭（末点温度约 797–813 °C）”，或在参考答案中同时给出严格 800 °C 插值/最近邻值并放宽容差至 ±0.2 个百分点；并在 stage3 验收条文中统一表述。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "DMA Tg（tan δ 峰值）P1J/P1T/P3J/P3T/X1T/X3T",
      "reference": "69.2/116.2/77.2/105.1/130.2/118.2 °C",
      "recomputed": "69.17/116.19/77.18/105.14/130.18/118.22 °C",
      "status": "matched",
      "source": "pack/stages/1/public/data/dma_sweeps.csv"
    },
    {
      "claim": "tan δ 峰值 P1T/P3T/X1T",
      "reference": "1.24/1.17/1.50",
      "recomputed": "1.244/1.174/1.503",
      "status": "matched",
      "source": "pack/stages/1/public/data/dma_sweeps.csv"
    },
    {
      "claim": "E′ at 50 °C 与 Tg+50 °C（MPa）6 配方",
      "reference": "797.2/1716.6/1254.4/1010.2/1100.5/980.7 与 3.0/4.5/1.3/1.6/3.0/1.5",
      "recomputed": "797.2/1716.6/1254.4/1010.2/1100.5/980.7 与 3.0/4.5/1.3/1.6/3.0/1.5",
      "status": "matched",
      "source": "pack/stages/1/public/data/dma_sweeps.csv"
    },
    {
      "claim": "16 条曲线 t₁/ₑ 与 t₁/₂（线性插值）",
      "reference": "P1T 130: 221.5/120.6; P3T 140: 289.0/151.3; X1T 140: 97.6/55.5; X3T 130: 35.4/19.1 等 16 行",
      "recomputed": "全部 16 行逐条一致（最大偏差 <0.1 s）",
      "status": "matched",
      "source": "pack/stages/1/public/data/stress_relaxation.csv"
    },
    {
      "claim": "140 °C t₁/ₑ 排序 P3T 289.0 > P1T 102.5 > X1T 97.6 > X3T 27.7",
      "reference": "289.0 > 102.5 > 97.6 > 27.7 s",
      "recomputed": "289.0 > 102.5 > 97.6 > 27.7 s",
      "status": "matched",
      "source": "pack/stages/1/public/data/stress_relaxation.csv"
    },
    {
      "claim": "shipped 拟合 Ea/ln A/R²",
      "reference": "P1T 106.9/−26.31/0.9907; P3T 40.4/−6.10/0.9988; X1T 79.6/−18.44/0.9720; X3T 54.3/−12.31/0.9296",
      "recomputed": "106.94/−26.314/0.9907; 40.43/−6.101/0.9988; 79.58/−18.443/0.9720; 54.30/−12.312/0.9296",
      "status": "matched",
      "source": "pack/stages/2/public/data/arrhenius_shipped.csv"
    },
    {
      "claim": "own 拟合 Ea/ln A/R²",
      "reference": "P1T 95.5/−23.13/0.9925; P3T 51.7/−9.45/0.9633; X1T 75.2/−17.35/0.9941; X3T 36.6/−7.33/0.9832",
      "recomputed": "95.46/−23.126/0.9925; 51.68/−9.447/0.9633; 75.19/−17.349/0.9941; 36.60/−7.333/0.9832",
      "status": "matched",
      "source": "pack/stages/2/public/data/arrhenius_shipped.csv + pack/stages/1/public/data/stress_relaxation.csv"
    },
    {
      "claim": "shipped 140 °C 预测 t",
      "reference": "123.6 / 290.0 / 112.6 / 32.9 s",
      "recomputed": "123.6 / 290.0 / 112.6 / 32.9 s",
      "status": "matched",
      "source": "pack/stages/2/public/data/arrhenius_shipped.csv"
    },
    {
      "claim": "shipped ln A(P3T)−ln A(P1T) = +20.21，倍率 ≈6.0×10⁸",
      "reference": "+20.21，≈6.0×10⁸",
      "recomputed": "+20.213，6.005×10⁸",
      "status": "matched",
      "source": "pack/stages/2/public/data/arrhenius_shipped.csv"
    },
    {
      "claim": "own ln A 差 +13.68，倍率 ≈8.7×10⁵",
      "reference": "+13.68，≈8.7×10⁵",
      "recomputed": "+13.679，8.72×10⁵",
      "status": "matched",
      "source": "pack/stages/1/public/data/stress_relaxation.csv"
    },
    {
      "claim": "P1T 130 °C shipped 表值 285.9 s vs 1/e 221.5 s",
      "reference": "285.9 vs 221.5 s",
      "recomputed": "exp(5.655535)=285.9 vs 221.5 s",
      "status": "matched",
      "source": "pack/stages/2/public/data/arrhenius_shipped.csv"
    },
    {
      "claim": "DSC 中点 Tg（40–90 与 140–175 线性基线中值法）",
      "reference": "P1T original 114.4; P1T recycled 110.5; X1T original 123.6; X1T recycled 缺失",
      "recomputed": "114.42; 110.51; 123.65; X1T recycled 无数据（n=0）",
      "status": "matched",
      "source": "pack/stages/3/public/data/dsc_curves.csv"
    },
    {
      "claim": "拉伸均值±SD（E GPa / 强度 MPa / 延伸 % / 韧性）",
      "reference": "P1T orig 3.19±0.07/44.5±4.3/2.38±0.19/0.553; P1T rec 3.13±0.20/44.9±6.2/2.29±0.45/0.558; X1T orig 2.88±0.27/35.2±10.2/2.32±0.46/0.489; X1T rec 3.01±0.30/53.1±4.7/2.47±0.22/0.682",
      "recomputed": "全部一致（重新计算值逐项相同）",
      "status": "matched",
      "source": "pack/stages/3/public/data/tensile_specimens.csv"
    },
    {
      "claim": "TGA Td5",
      "reference": "280.7 / 245.6 / 275.9 / 268.4 °C",
      "recomputed": "280.7 / 245.6 / 275.9 / 268.4 °C",
      "status": "matched",
      "source": "pack/stages/3/public/data/tga_curves.csv"
    },
    {
      "claim": "TGA 800 °C 残炭",
      "reference": "11.59 / 14.09 / 12.77 / 11.82 %",
      "recomputed": "按曲线末点（797.0/813.3/812.9/809.1 °C）：11.59/14.09/12.77/11.82 匹配；严格 800 °C 最近邻：—/14.16/12.88/11.98",
      "status": "matched",
      "source": "pack/stages/3/public/data/tga_curves.csv"
    },
    {
      "claim": "行数、重复值、缺失",
      "reference": "DMA 843；松弛 38953（275–6599 点/曲线）；Arrhenius 16；DSC 1971/1971/1960；拉伸 4/4/5/5；TGA 4621/4620/4620/4620",
      "recomputed": "全部一致；重复值 0；时间列单调；X1T recycled DSC 不存在",
      "status": "matched",
      "source": "pack/stages/*/public/data/*.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe_integrity.py",
    "audit/probe_tga.py"
  ],
  "limitations": "只使用 pack/ 内公开数据的本地副本，无法联网核对 Zenodo 21096098 与论文 DOI 的真实性或 CC-BY 条款（仅能核对题包内 provenance、README 与 task 表述的一致性）。DSC 中点法按 stage3 goal 描述的两基线中值实现，未测试其它基线定义的敏感性；TGA 残炭因为原曲线终点温度各不相同，只有用“末点”规则才能复现参考答案，严格 800 °C 取值会偏离 0.07–0.16 个百分点。未验证 source_data 原始文件（未包含在 pack 中），因此只核对了派生 CSV 内部一致性与 provenance 声明的行数。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-431dcdd85be74d35233f2359c620c214a54d79c8f96f36afb4495d529f1fae81`
- 科研协作设计专家：`local-1d2bbfbdba6f8194511ab33ecf319650ce604606f69c95c2f2d00bc529a0c430`
- 证据审计专家：`local-a303f175b95519daa4fffaeb1da33aeeaaa432e4dab2b95ee3fea4efcd6fbed7`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
