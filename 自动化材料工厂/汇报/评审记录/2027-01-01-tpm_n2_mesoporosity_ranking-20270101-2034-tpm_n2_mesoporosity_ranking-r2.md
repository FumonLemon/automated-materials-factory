# 题包评审报告：tpm_n2_mesoporosity_ranking / 20270101-2034-tpm_n2_mesoporosity_ranking-r2

- 轮次：r2 · 状态：`error` · 决定：`ERROR`
- Rubric：1.0 · 创建：2027-01-01T20:37:28+08:00 · 完成：2027-01-01T20:37:28+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 评审错误

- evidence_auditor: evidence_auditor failed after 1 attempt(s): hermes exited 1: ": "matched", "source": "pack/stages/3/public/data/ta_instrument_headers.csv"},
      {"claim": "C1 4/6/10/12 µL 起点约 −40 °C、8 µL 约 −60 °C", "reference": "同上", "recomputed": "−40.0/−40.0/−40.0/−60.0/−40.0", "status": "matched", "source": "pack/stages/3/public/data/ta_dsc_heating.csv"},
      {"claim": "C1 低温区局部极小 depth 仅 0.04–0.07 mW", "reference": "0.04–0.07", "recomputed": "未按同一“低温区局部极小”定义完成复算（脚本对 C1 无 prom>0.05 的低温极小）", "status": "unchecked", "source": "pack/stages/3/public/data/ta_dsc_heating.csv"}
    ],
    "scripts": ["audit/verify_reference.py", "audit/summarize.py"],
    "limitations": "系统 python 无 numpy/pandas，脚本在 audit/.venv 中安装 numpy/pandas 后运行；7 点滑动平均使用 pandas rolling(center=True,min_periods=1)，prominence 采用等效于 scipy peak_prominences 的地形突出度实现（含平台处理），与参考答案所写“首回升极大”文字口径存在实现细节差异，但所有报告峰位/阈值/prominence 均与参考答案逐点一致。热流值读数取原始列而非平滑列，与参考值差 ≤0.05 mW。回滞量用线性插值，参考答案口径未公开故出现 0.5–1.6 cm³/g 系统差。离线环境无法外部核验 Zenodo/论文 DOI 与 CC-BY 条款，仅核对 pack 内 provenance 记录一致；C1 depth 0.04–0.07 mW 未完成复算。"
  }
}

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | - | revise | 科学内容（假设、量纲、对照可比性、数值与结论的自洽性）经 CSV 抽检基本站得住，甚至相当出色，但面向做题者的 goal.md 泄露了关键数值与结论（blocker），另有峰位温度轴未指定（major）与三处次要表述缺陷，需修改后可复评。 |
| 科研协作设计专家 | - | revise | 三阶段递进与证据翻转设计扎实、区分度高，但阶段 3 goal 泄题削弱验证独立性，且按点数的峰检口径与严格容差、跨密度曲线不匹配，需修订后再用。 |
| 证据审计专家 | - | - |  |

- **总分：None / 100**（三角色等权平均，最低角色 None）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题是真实且可证伪的：热孔法（TPM）低温熔融峰的降低对应限域水的 Gibbs–Thomson 熔点降低，据此预测孔径排序 S1<S2<S3，并与 77 K N₂ 的 DFT/BJH 介孔峰位交叉检验。对 C1（碳）和 C2（碳）没有低温峰这一现象，题包给出“确实没有小介孔”“峰低于检出限”“水未进入孔道”等多种可证伪解释；对 C1/C2 的疏水碳孔道中水的润湿性、主峰受过冷和升温滞后影响等判断都符合多孔材料表征的常识。没有发现由过冷、升温滞后或吸/脱附支切割造成的物理错误。参考答案明确把 n=3 的 Spearman 和 Pearson 相关系数以及绝对孔径列为未决，不夸大结论。 | pack/task.md#研究背景（问题定义与两类原始数据）; pack/stages/1/goal.md#5 提出可证伪假设与阶段 2 预测; pack/private/reference.md#阶段 1 主峰温度不能当孔径判据 / 阶段 2 跨模态 |
| 量纲、单位与条件 | 25 | 3 | 量纲和单位总体正确，并已复核通过：升温速率由 Ts、Tr 分别复算，C1 按 Ts 为 1.99 K/min、按 Tr 为 2.00 K/min（mettler_dsc.csv 从首行到末行 Ts 为 −59.852→9.920，Tr 为 −60→10），与参考值一致；TA S1 4 µL 从 −59.98 °C 到 −19.56 °C 用 40.45 min，对应 0.999 K/min；理论潜热 1 µL×0.997 mg×333.5 J/g≈332.5 mJ/µL 的换算正确；单位（°C、mW、mJ、nm、m²/g、cm³/g STP、P/P₀）统一。缺失量（校准常数、Gibbs–Thomson 系数、接触角、δ 层宽度、Mettler 样品质量）均被显式声明为缺失，没有编造。扣分点两处：(1) 公开 goal 和 acceptance 都没有说明峰位用 Ts_C 还是 Tr_C；主峰区两者相差可达 1.7–1.8 K（C1 最小值点 Ts=2.238 °C 而 Tr=4.000 °C），远超 acceptance 的 ±0.05 °C 容差，答案实际采用 Ts，读者只能靠猜；(2) ta data_contract 称热流为 'normalized heat flow'，但数值是绝对 mW（S1 4 µL 主峰约 −7.5 mW，总焓约 1018 mJ 对应 4 µL 的理论值 1330 mJ）；如果按归一化理解再除以 dry_mass_mg，会整体错约 3–4 倍。 | pack/stages/1/public/data/mettler_dsc.csv（C1 首行 Ts −59.852/Tr −60.000；index 1920 Ts 2.238/Tr 4.000；末行 Ts 9.920/Tr 10.000，t 间隔 1 s）; pack/stages/1/goal.md#2 峰识别（未指明 Ts/Tr 轴）; pack/acceptance.md#通用容差 ±0.05 °C; pack/stages/3/public/data/data_contract.md#字段与口径（'mW 为 normalized heat flow'）; pack/stages/3/public/data/ta_dsc_heating.csv（S1 4 µL t=252.17→292.62 min，T=−59.98→−19.56 °C） |
| 对照与可比性 | 25 | 4 | 对照与可比性的处理非常到位，并且关键事实都与 CSV 核对得上：S1–S3 的 block=3 外来 Niko 块共 75 行（25×3）被识别并排除，S1 等温线 98 行、S1 PSD 125 行=100+25 已复核；C1-dft/C1-bjh 被识别为两个不同样品（sample_id、日期和称样均不同），C1-bjh 有两个 PSD 块（36+44=80 行）；5 个含水量被明确判为不是重复，并给出主峰漂移 0.62–1.31 K；热历史差异（TA 的 .001 中 method 全为 'TPM with prefreezing'，Mettler 无记录）也被指出；升温速率差异为 ~2 K/min 与 1 K/min，因此结论只限定在同一仪器内部排序，不合并且比较两台仪器。其他值得注意的问题也都有量化证据：样品质量口径冲突 22/25（我逐行复核 ta_instrument_headers.csv 得 C1 五条 +4.24…+6.38 mg、C2 仅 −0.07/−0.10 两条超阈值、S1–S3 全为负且 −0.26…−1.48 mg，合计 5+2+5+5+5=22）；C1 四条曲线从约 −40 °C 开始，导致有效积分窗短约 5 K；对峰检出阈值 0.25/0.6/1.0 mW 做了敏感性分析；采样点数异常曲线（S2 4 µL 22513、C2 12 µL 22506）已复核。每个混杂因素都说明了是否可比较，以及能下到哪一级结论。 | pack/stages/2/public/data/n2_report_text.csv（Niko 194.799 m²/g、1.093 cc/g、3.512 nm；S1/S2/S3 Surface Area 文字值）; pack/stages/2/public/data/n2_psd.csv（Niko 75 行；C1-bjh 80 行）; pack/stages/3/public/data/ta_instrument_headers.csv（method 全 TPM with prefreezing；mass_diff 22/25 超 0.05 mg）; pack/stages/3/goal.md#4 两台仪器系统差异与热历史混杂; pack/private/reference.md#阶段 3 峰检出门槛敏感性表 |
| 数据与结论一致性 | 25 | 4 | 关键数值逐点抽检均能在公开 CSV 复现：C1 主峰 2.24 °C/−23.51 mW（7 点平滑后极小在 Ts 2.238 °C、原值 −23.55 mW，平滑后 −23.51 合理）；S1 低温峰 −18.01 °C/−1.83 mW（index≈1261：Ts −18.106、HF −1.830）；S1 PSD 峰 5.880 nm（dV_d 最大 0.37673 cc/nm/g）；C1-dft V@P/P₀≈0.97=521.667、Vmax=799.129、总行数 102（62+41−1）；TA S1 4 µL 低温特征 −19.56 °C、HF −1.152 mW 与 depth 0.47 mW 与参考一致。结论的外推范围被严格限制：只到峰位/排序层面，n=3 不称统计显著，不能合并两台仪器，不能复现绝对 PSD，C1 焓不可用，C2 判为 '弱信号、依赖门槛和信噪、未决'。没有数据支持不充分的数值或夸大的因果。唯一未能在题包内复核的是关于数据集 README 第 57/61/62 行的说法（README 未随包提供），但它不是用来支撑结论的数值主张。 | pack/private/reference.md#阶段 1 主峰与低温峰数值 / 阶段 2 等温线表 / 阶段 3 低温特征; pack/stages/1/public/data/mettler_dsc.csv（C1 index 1920/1921；S1 index 1255–1261）; pack/stages/2/public/data/n2_isotherms.csv（C1-dft row_order 61/62：0.970639/521.667、0.991944/799.129）; pack/stages/2/public/data/n2_psd.csv（S1 row_order 25：5.88 nm，dV_d 0.37673）; pack/private/reference.md#三阶段决策与局限 |

关键问题：
- [blocker] 答案泄漏：面向做题者的 stages/3/goal.md 与 stages/2/goal.md 把应当由数据发现的数值结果和结论直接写进了任务书（S1/C2 全部 5 个含水量的低温峰位与 prominence/depth 区间、'固定 0.25 mW 时 S1、C2 全部 5 个含水量检出'、'C2 没有小介孔必须被推翻'、'主峰跨度量级 0.6–1.3 K'、'BET 差 1–2%' 等）。这些属于答案核对口径，应只留在 grader 侧的 acceptance.md，现在即使不计算也能照抄写入报告，题目失去了发现与验证功能。（证据：pack/stages/3/goal.md 第 14–19 行（S1/C2 弱特征量级 depth 0.38–0.47 / 0.15–0.18 mW、prominence 0.29–0.36 mW、0.25/0.6/1.0 mW 敏感性结论）、第 21/23/26 行（仪器差异 0.63–1.67 K、C1 >1 异常、被推翻清单）；pack/stages/2/goal.md 第 18–21 行（C2 未检出、C1 是两样品、N₂ 总孔容排序不同、结论'硅三件成立、碳上被打破'）；pack/stages/3/goal.md 第 12 行（跨度约 0.6–1.3 K）；建议：从两个 goal.md 中删除所有期望数值与结论性判断，只保留口径定义（窗口、平滑、prominence、基线、depth 定义）和必须回答的问题；把数值预期与'应推翻/应修正'清单集中到仅评分方可见的 acceptance.md。）
- [major] 峰位所依据的温度轴（Ts_C 样品温度还是 Tr_C 程序温度）在公开题面中从未指定，但参考答案实际使用 Ts_C。主峰区二者相差可达 1.7–1.8 K（C1 极小处 Ts=2.238 °C、Tr=4.000 °C），低温区约差 0.1–0.3 K（S1 在 Ts=−18.1 时 Tr=−17.97），远超 acceptance 声明的 ±0.05 °C 容差；换轴后主峰排序也可能改变，因此这是一个会改变结果的规格缺陷，不是排版问题。（证据：pack/stages/1/goal.md 第 8 行（只说窗口 [−45,+10] °C 与对 heat_flow_mW 做 7 点平滑，未指明 Ts/Tr）；pack/acceptance.md 第 3 行（±0.05 °C 容差）与第 8/10 行（主峰 2.24/2.71/2.63/2.06/2.76 °C，呈 Ts 口径）；pack/stages/1/public/data/mettler_dsc.csv（C1 index 1920：Ts 2.238，Tr 4.000）；建议：在 stages/1/goal.md 的统一口径中明确写出'峰位、积分分界与低温区阈值一律以 Ts_C（样品温度）为横坐标'，并在 data_contract.md 里注明 Ts 与 Tr 在主峰区可相差近 1 K。）
- [minor] 阶段 1 要求核实'数据集 README 的 1 K min⁻¹ 只写在 TA .001 条目第 57/61/62 行、Mettler 节未列速率'，但 README 未包含在公开数据或题包中，做题者无法核实，只能复述 task.md 的背景叙述；acceptance 却把这一核实列为得分点。（证据：pack/stages/1/goal.md 第 7 行（'请核实后再下结论'）；pack/acceptance.md 第 7 行；pack/provenance.md（未列入 README 到 public/data）；pack/stages/1/public/data/data_contract.md 第 23 行（'与题源卡/数据集 README 所记数值核对' 但未给 README）；建议：把 README 相关条目片段放入 stages/1/public/data/（如 README_excerpt.md），或把该步改成'按 task.md 所记 1 K min⁻¹ 与实测值对比并说明冲突来源'，不再要求无法执行的核实。）
- [minor] 阶段 3 数据契约把 ta_dsc_heating.csv 的 heat_flow_mW 描述为 'mW 为 normalized heat flow'，但由数值量级（S1 4 µL 主峰约 −7.5 mW、总焓 1018 mJ，对 4 µL 理论 1330 mJ 的比值 0.76）可知该列是绝对热流；如果按 normalized 理解再除以 dry_mass_mg，所有焓和焓比会被系统放大数倍。（证据：pack/stages/3/public/data/data_contract.md 第 17 行；pack/stages/3/public/data/ta_dsc_heating.csv（S1 4 µL：T=0.30 °C 处 −7.399 mW）；pack/acceptance.md 第 26 行（焓比值 S1 0.76–0.83 与 332.5 mJ/µL 对比）；建议：改为'heat_flow_mW 为绝对热流（mW），未按样品质量归一化，请勿除以 dry_mass_mg；表面积归一化仅用于 dry_mass_mg 的 J g⁻¹ 换算说明'。）
- [minor] 阶段 2 的'N₂ 总孔容排序 S2>S3>S1>C2'漏掉了 Vmax 最大的 C1（799.1 / 803.7 cm³/g STP），而这个排序被用来论证'总孔容大 ≠ 小介孔多'；如果按字面理解会与参考表的 Vmax 列自相矛盾，读者容易误以为 C1 的 Vmax 低于 S2。（证据：pack/private/reference.md 第 33/38 行；pack/acceptance.md 第 20 行；pack/stages/2/public/data/n2_isotherms.csv（C1-dft row_order 62：P/P₀ 0.991944、799.129 cm³/g）；建议：在排序中显式注明 C1 因两组数据是不同样品而被单列，并写明 C1 的 Vmax（约 799/804）为全组最高——这反而更强地支撑'总孔容 ≠ 小介孔量'。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是证据驱动的递进：阶段 1 只用 Mettler 曲线发现升温速率与题源卡冲突、主峰不能判孔并提出限域水假设；阶段 2 引入 N₂ 直接检验该假设并因外来块、C1 双不同样品、C2 不一致而部分失败；阶段 3 引入 TA Q20 25 条多含水量曲线与 .001 头，反转阶段 2 的 C2 结论并新增热历史混杂。每阶段换的是证据模态与研究问题（核查/检验/稳健性），不是换参数重复。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新资料确实改变下一轮结论：阶段 2 的 N₂ 打破“峰温越低孔径越小”在 C2 上的预期并暴露 C1 两组是两个样品；阶段 3 的 TA 数据把阶段 2 的“C2 未检出→无小介孔”改写为“弱信号、门槛效应、未决”，并揭示 5 个含水量不是重复、.001 质量冲突与 method=TPM with prefreezing 这一新混杂，迫使结论下调为仅同仪器内排序。阶段 1 也给出可证伪预测。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 数据量与交付物可在有限轮次脚本化完成（5 条 2,101 行曲线、599 行等温线、94,970 行 TA 曲线，口径与容差已公开）。但阶段 3 需对 25 条曲线逐条算峰、prominence、depth、焓、占比与点数，且平滑与峰检用按点数的口径（7 点平滑、最小间距 6 点），而采样密度跨 1,437–22,513 点（约 15 倍），要求 ±0.05 °C 复现参考答案需猜中实现细节，再加上三张门槛敏感性表与跨仪器合成，轮次偏紧。 | pack/stages/3/goal.md; pack/stages/3/public/data/data_contract.md; pack/acceptance.md; pack/private/reference.md |
| 验收条件可检查性 | 20 | 3 | 验收对 report.md、子表、汇总 CSV、可复现代码高度具体，并给出容差（±0.05 °C、±2% 焓、BET ±5 m²/g），数值、引用与结论清单可直接核对。但关键口径与容差不匹配：prominence 与峰峰值是否在平滑曲线取、按点数平滑在粗细采样曲线上的效果、prominence 扫描边界、焓基线锚定都不够确定（验收自身承认 C2 低温焓对基线锚定敏感，独立复算 31–36 mJ）；另有多项“必须写明/不得写成”的措辞性判定属半主观。 | pack/acceptance.md; pack/stages/1/goal.md; pack/private/reference.md |
| 题目区分度 | 15 | 4 | 题目要素独特：同批材料两台 DSC（Mettler 约 2 K/min 与 TA Q20 1 K/min、25 条多含水量）、6 个 sheet 混入外来样品块、C1 两 sheet 实为两个不同样品、.001 与 xlsx 质量冲突、检出仅是阈值效应以及三次结论翻转，构成跨模态方法学互证与结论崩解，不是只换参数的重复题。 | pack/task.md; pack/stages/2/goal.md; pack/acceptance.md |

关键问题：
- [major] 阶段 3 goal 提前写出核心验证结果与门槛敏感性结论（S1/C2 全部 5 个含水量都有弱特征、depth 0.38–0.47/0.15–0.18 mW、固定 0.25 mW 时全部检出），使“验证与决策”退化为确认题面答案，削弱该阶段的独立验证价值，且未实际计算的 Agent 也能写对结论。（证据：pack/stages/3/goal.md 第 13–19、25–26 行（与 pack/private/reference.md 逐字对应）；建议：把 goal 改为中性提问（自行逐含水量报告低温特征、自行检验“C2 无小介孔”是否成立与阈值敏感性），期望值只留在 acceptance 与 reference。）
- [major] 峰检与积分口径按采样点数定义（7 点滑动平均、最小峰间距 6 点），但曲线采样密度跨度约 15 倍（1,437–22,513 点，C1 6 µL 与 C2 12 µL），同一口径在不同曲线上效果完全不同；验收又要求 ±0.05 °C 与 ±2% 焓，合规实现之间可能超出容差。（证据：pack/stages/1/goal.md 第 8 行；pack/stages/3/goal.md 第 11 行；pack/acceptance.md 第 26 行；pack/private/reference.md 第 61 行；建议：改用物理量定义（统一 T 网格或按 K 平滑、按 K 设最小峰间距），或在验收中写明“按统一温标网格重采样后按同口径”，并允许密度差异造成的峰位偏差。）
- [minor] 验收中多项“必须写明/不得写成”的措辞性要求与数值项混在同一清单，标准不统一，不易自动判分。（证据：pack/acceptance.md 第 26、28、32 行；建议：拆成可判定的命题式检查项（例如同时给出 prom 与阈值并声明未达阈值），或明确由评审阅读判定。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |

## Blockers

- 无

## 评审会话

- 学科专家：`local-dbfe05f737d25e71e0c0ac76ace5dab26c51bcb9aeb4cfdd583dd0e01b4dcf88`
- 科研协作设计专家：`local-f25ed0f015d5d0097092c62c10940182e614dd255438c5fc787693c1261af72e`
- 证据审计专家：`None`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
