# 题包评审报告：cdzns_cdte_three_knob_losses / 20270101-1919-cdzns_cdte_three_knob_losses-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:20:56+08:00 · 完成：2027-01-01T19:20:56+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 题包的科学假设真实可证伪，单位/量纲（含原表 µm 与 W m⁻² 两处标注异常）已核正，主要定量数值可由公开 CSV 复算，主要可比性缺陷也已明示；仅有 EQE onset 指标跨器件不可比、一处 Jsc 比较笔误和工艺温度缺失等小问题。 |
| 科研协作设计专家 | 86.25 | pass | 三阶段分别用不同证据（电学—成分/光学—深度/结构+Te 基准）递进，且阶段 2、3 的新数据都能真正推翻前一轮假设；主要瑕疵是验收对“PZN14 Jsc 最低”的过度依赖与阶段 2 预设假设的措辞，属可小幅修订级别，整体通过。 |
| 证据审计专家 | 100.0 | pass | 参考答案的全部关键数值、趋势、行数与单位口径均可从公开 CSV 独立复现，引用可逐条定位到具体文件、电池编号、光谱 index 或刻蚀时刻，来源与许可明确，局限与混杂因素说明充分；仅有两处措辞层面的小不精确，不影响结论。 |

- **总分：91.25 / 100**（三角色等权平均，最低角色 86.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题真实且可证伪：“三段旋钮各作用于不同损失项（Jsc/Rs、Voc/FF、输运）”和“更高剩余 Zn → 窗口带隙更宽 → 寄生吸收更少 → Jsc 更高”都给出了可被数据否定的预言，即 PZN14 应给出最高 Jsc；实测 Table 3 中 PZN14 的 Jsc 为 17.4（四器件最低）、Rs 为 8.1 Ω·cm²，确实推翻了单一光学解释。Cd1-xZnxS 的 Eg(x) 用 x=Zn/(Zn+Cd) 与 Vegard+弯曲项 0.91 自洽；窗口带隙变宽伴随 CBO 尖峰与输运损失，也与常见 CdTe 器件物理一致；Sb/CdS-CdTe 无方向性错误。 | pack/task.md#任务目标; pack/stages/2/goal.md#任务 3; pack/stages/2/public/data/eg_workbook_summary.csv; pack/private/reference.md#阶段 2 EQE 结论; pack/private/reference.md#阶段 3 结合机制判断 |
| 量纲、单位与条件 | 25 | 4 | 单位与量纲自洽且异常已被识别：CdCl2 厚度 214.8/430.8 与原表列名 µm 矛盾，因此按 nm 理解，并且与 179 s/359 s 成比例；Rs 和 Rsh 的“W cm2”更正为 Ω·cm²；PZn 统一为 atm（并给出 ×10⁻⁵ 标度）；PCE 使用 100 mW/cm² 与 /V·J/max 定义，并限定功率象限；W/gTe 按 1 mW/cm²（=10 W/m²）和 Te=0.5·ρ·t·A（ρ=5.86 g/cm³）复算：8.8%/0.248 cm²/500 nm 得 0.6007、22.1%/1 cm²/500 nm 得 1.5085、合计比值 2.46、0.40 均与表内数值一致，并指出原表“W/m²=1”与 100 mW/cm² 读法自相矛盾（会大 100 倍）。唯一实质缺口是源数据未给出 CdCl2 活化温度与 600 s/30 s 退火的温度气氛，题包已在全局局限中明示，因此不再扣分。 | pack/stages/1/public/data/README.md#table1_process; pack/stages/3/public/data/w_per_gte_benchmark.csv; pack/stages/3/public/data/README.md#w_per_gte_benchmark; pack/private/reference.md#W per g-Te; pack/private/reference.md#全局局限（工艺温度与气氛未记录） |
| 对照与可比性 | 25 | 3 | 主要不可比点都点明了：Reference 的 anneal_s=0 而处理器件为 600 s，故 Reference→PZN06 并非单变量；PZN06/PZN07/PZN14 的 PZn 同时变化（6.0/6.9/14 ×10⁻⁵ atm）；Table 3 mean±SD 的样本数未知，而原始曲线只有 2–3 片；XPS 无溅射率标定且 Reference 有 10 s 偏移，所以只做同刻蚀时间窗（600–5000 s）的相对比较；XRD 曲线按 CdTe(111) 归一，只能相对比较；EQE 有 15 条谱无法映射，且 209 组标签混杂。未充分警示的是 EQE“50% onset”按各谱自身峰值 50% 定义：峰值 47–52% 的 Reference 与峰值 79–80% 的 PZN06 阈值水平相差近 2 倍，因此跨器件比较“onset 红移 10–20 nm”并非同一测量指标的可比量，尽管该定义的网格步长误差已说明。 | pack/stages/1/public/data/table1_process.csv; pack/stages/1/public/data/README.md#已知异常/限制; pack/stages/3/public/data/README.md#已知限制; pack/private/reference.md#阶段 2 EQE（29 条光谱/50% onset 定义）; pack/private/reference.md#全局局限 |
| 数据与结论一致性 | 25 | 3 | 抽查数值均可由公开 CSV 复算：Table 3 四器件 mean η=Jsc·Voc·FF 自洽（19.4×584×60.1→6.81≈6.8；18.4×644×69.8→8.27≈8.3；17.4×591×56.1→5.77≈5.8）；Eg(x) 内插 0.63→2.914、0.24→2.523、0.33→2.588、0.764→3.112 eV 全部吻合；XPS 窗口 Zn/(Zn+Cd)=0.576/0.229/0.326/0.762 与工作簿 x 一致；深度剖面 600–5000 s 平均 S 复算为 PZN06 2.047、PZN07 1.960、PZN14 0.837、Reference 0.000 at%，630/1230/1830 s 点值（1.90/1.39/1.78；2.20/1.57/1.31；1.30/0.00/0.65）逐一吻合，且所有器件体内 Zn2p3 均为 0；XRD 峰位/强度（PZN07 38.21°/81.2、PZN06 39.56°/17.5、PZN14 39.51°/11.6、Reference 38.17°/3.6）与文件一致；W/gTe 比值 2.46、0.40 可复算。两处小瑕疵：（a）参考答案第 77 行称 PZN14 原始最佳电池 343 d5 的 Jsc 19.50“高于 PZN06/PZN07 原始最佳”，但该文档自己的阶段 1 表列 201 b4 为 19.78、370 c4 为 19.51，因此这处比较的方向写反了；（b）以 Table 3 汇总均值 Jsc（17.4）作为“PZN14 最低”的判据，而原始最佳 343 d5 的 19.50 与 PZN07 的 19.51 实际持平，结论（光学单因解释被证伪、Rd/FF 为主因）仍成立，但需要依赖已说明的汇总表口径。整体没有编造、没有明显无数据支持的数值，外推范围（相指认、扩散系数、S 输运机制唯一化）也都被明确拒绝。 | pack/stages/1/public/data/table3_device_metrics.csv; pack/stages/1/public/data/jv_curves.csv; pack/stages/2/public/data/eg_workbook_summary.csv; pack/stages/2/public/data/xps_window_composition.csv; pack/stages/3/public/data/xps_depth_profiles.csv; pack/stages/3/public/data/xrd_patterns.csv; pack/private/reference.md#阶段 1 原始 J-V 复算; pack/private/reference.md#全局局限（PZN14 Jsc 口径） |

关键问题：
- [minor] EQE“50%-of-own-peak onset”在不同峰值 EQE 器件（Reference 47–52% vs PZN06 79–80%）间不是可比的吸收边指标，参考答案仍据此给出“CdCl2 样品 onset 红移 10–20 nm”的器件间比较。（证据：pack/private/reference.md#阶段 2 EQE（201 组峰值 79.2–80.0%/onset 845 nm；209 组 46.9–52.2%/onset 825 nm）；pack/stages/2/public/data/eqe_spectra.csv（spectrum_index 0 峰值 79.99@650 nm，845 nm=44.2% 已低于半峰）；建议：改用统一绝对阈值（如 EQE=10% 或 20%）或拟合带边（dEQE/dλ 拐点/线性外推至 0）作为跨器件吸收边指标，并说明各谱峰值差异对 onset 的影响。）
- [minor] 参考答案自相矛盾的 Jsc 比较：称 PZN14 原始最佳 343 d5（19.50）高于 PZN06/PZN07 原始最佳。（证据：pack/private/reference.md 第 16–18 行（201 b4 19.78、370 c4 19.51、343 d5 19.50）与第 77 行；建议：改为“343 d5 的 19.50 与 PZN07 最佳 19.51 持平、低于 PZN06 最佳 19.78；三片均值 18.74 仍低于 PZN06 的 19.43 与 PZN07 的 19.39”，并保留‘最低’仅限 Table 3 汇总口径的限定。）
- [minor] 源数据完全缺少工艺温度/气氛（CdCl2 活化温度、600 s 退火与 30 s 空气退火的温度与气氛），使“空气退火→结质量/复合”的物理归因缺少热力学边界条件。（证据：pack/stages/1/public/data/table1_process.csv（仅 s 与 PZn，无温度列）；pack/private/reference.md 第 75 行；建议：在题目阶段 2/3 的任务表述中显式标注“温度/气氛缺失 → 物理机制归因只能到指标层（Voc/FF/Rsh），不能到具体缺陷化学反应”，避免答题者给出无边界条件的论断。）
- [minor] PZN14 的窗口成分 x 来自 XPS 窗口层 Zn/(Zn+Cd)（分母排除 S）与工作簿 42/13 的两位小数舍入值，与 Table 2 方法/层位口径不同，且 Table 2 无 PZN14。（证据：pack/stages/2/public/data/table2_zn_leaching.csv（仅 Baseline/PZN06/PZN07）；pack/stages/2/public/data/xps_window_composition.csv；pack/stages/2/public/data/eg_workbook_summary.csv；建议：在阶段 2 goal 中要求明确写出两套 x 的口径差异（Zn/(Zn+Cd) vs 含 S 归一化的 Zn/(Zn+Cd+S)），禁止把工作簿 x 与 Table 2 的 x 当作同一测量直接相减。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段使用的是不同类型的证据链，并非同一问题换参数：阶段 1 是纯电学证据（原始 J-V 复算与三段处理损失的分解），阶段 2 换成光学与成分证据（Zn 浸出、Eg(x) 模型、EQE 边、XPS 窗口成分）去检验阶段 1 的损失归属，阶段 3 再换成结构与深度证据（XPS 深度剖面、XRD 峰位），并叠加 Te 归一化经济性基准做出工艺决策。阶段 1 的异常（PZN14 Rs 8.1 与 Jsc 17.4 不同步）成为阶段 2 待检验的假设，阶段 2 的证伪结果（窗口 Eg 最宽却没有 Jsc 收益）又成为阶段 3 检验“S 互扩散抑制”与输运损失的动机，前后递进关系成立。扣分点仅在于 W per g-Te 属经济性换算，与前面物理链的衔接偏松，但它放在决策阶段也合理。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 阶段 2 新增的 eg_workbook_summary.csv 补上了 Table 2 缺失的 PZN14 x（≈0.764），EQE 的 410 nm 边与阶段 1 的 Jsc 17.4、Rs 8.1 形成直接冲突，按 goal 第 3 条会强制研究者推翻“更宽窗口 Eg → 更高 Jsc”的假设，并把机制候选缩小到输运、串联电阻。阶段 3 的 XPS 深度又给出反直觉结果：PZN14 的体内 S 最低（600–5000 s 均值 0.84，约 PZN07 的 0.43），这直接否证“高 Zn 抑制 S 扩散因此有利”，迫使归因改为输运损失；XRD 38.2° 的负结果（单峰无法指认物相）进一步限制结论。每个阶段的新数据都能推翻一种解释，而不是只做确认性描述。 | pack/stages/2/goal.md; pack/stages/2/public/data/eg_workbook_summary.csv; pack/stages/3/goal.md; pack/stages/3/public/data/xps_depth_profiles.csv; pack/acceptance.md |
| 可交互完成性 | 20 | 3 | 数据规模可通过有限轮次脚本处理（jv_curves.csv 4 器件 ×2–3 片 ×100 点，eqe_spectra.csv 29×141，xrd_patterns.csv 4×3702，xps_depth_profiles.csv 约 120 行），所有数值均可只用标准库或 pandas 复算，无外部依赖或网络需求。但难点真实存在：J-V 必须在 V≥0 且 J≤0 的功率象限最大值约束下计算（README 明确提醒）；EQE 分组要处理“Control 209”“Reference 209”等标签混杂；XPS 存在 10 s 时间偏移（Reference 620、其余 630）。目标文件与 README 给出了足够提示（象限规则、8 点均值窗口、偏移说明），但 15 条、约 40 个数字的交付面在有限轮次内属偏重，需要 Agent 保持稳定的窗口定义。 | pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 3 | 验收条件对可检查性书写得相当好：逐条点名文件（table1/table3/jv_curves/table2/eg_*/eqe/xps_window/xps_depth/xrd/w_per_gte）、指定 evidence/ 下应产出的 4 类 CSV 与可复现代码、给出具体数值（2.74/7.08/8.83/6.09、0.601/0.244/1.509、2.46 与 0.40 比值）、要求写出公式与插值规则、要求引用 Zenodo 与论文 DOI，机械核对框架充足。扣分点：若干判据依赖约定，如 50% onset 的取法（不插值 vs 线性插值差 3–5 nm）、XPS“体内”窗口（600–5000 s 的 8 点需从时间轴推导）、EQE 组归属，验收虽给了示例数值但未固定算法；“如 PZN06 1.90/1.39/1.78”这类示例值易被当成硬性要求。另外“阶段 2 否定窗口 Eg 假设”的论证建立在第四器件 Jsc 最低之上，而参考答案自身（pack/private/reference.md 末条）承认原始最佳片 343 d5 的 Jsc 19.50 并不最低，验收表述与此存在细微歧义。 | pack/acceptance.md; pack/private/reference.md; pack/stages/1/public/data/README.md |
| 题目区分度 | 15 | 3 | 题包有明确且独特的身份：绑定单一真实数据集与论文（0.5 µm 超薄 CdTe / Cd1-xZnxS，MOCVD 三旋钮），要求在同一材料上完成“工艺旋钮—分项损失—机制—Te 利用效率”的闭环，并内嵌几处不寻常的自洽性检验（W per g-Te 表中“W/m²=1”与 1 mW/cm² 口径矛盾、EQE 29 条光谱 15 条无法映射到 Table 1/3 器件、XRD 38.2° 单峰不可指认物相）。此类“数据自相矛盾需要显式披露”的设计在同类题中并不常见，不属于换参数改数值的模板题。仅按单一题包判断，无法横向对比同批，故不给满分。 | pack/task.md; pack/provenance.md; pack/stages/3/public/data/README.md; pack/stages/2/public/data/README.md |

关键问题：
- [minor] 验收把“否定窗口带隙假设”锚定在“PZN14 Jsc 17.4 为四器件最低”上，但同题包的原始 J-V 复算得到 343 d5 的 Jsc 19.50（与 PZN07 的 19.51、PZN06 的 19.78 接近），参考答案在全局局限里也承认“最低”只在 Table 3 汇总口径成立。认真做原始复算的 Agent 可能因此写出相反措辞而被判失分。（证据：pack/acceptance.md 阶段 2 条目（“PZN14 ... 但 Jsc 17.4 最低”）与 pack/private/reference.md 第 77 行“只在 Table 3 汇总口径成立”；建议：把该判据改写为“窗口 Eg 最宽（~3.05–3.11 eV）却未带来 Jsc 收益（Table 3 为 17.4，与 PZN06/PZN07 的 19.4/18.4 相比；原始最佳片 Jsc≈19.5 亦不超过 PZN06）”，并在阶段 2/3 目标中要求显式指出 raw 与 Table 3 口径的差异。）
- [minor] 阶段 2 目标第 3 条要求检验“窗口带隙决定蓝光/收集”这一假设，但阶段 1 的数据里没有任何窗口成分、Eg(x) 或 EQE 证据，该假设在阶段 1 无法被提出，导致阶段 1→2 的转折有人为预设痕迹，而非从阶段 1 观测中自然长出来。（证据：pack/stages/1/goal.md 任务 3 只提混弄与不可回答问题；pack/stages/2/goal.md 任务 3 却直接引用“阶段 1 的‘窗口带隙决定蓝光/收集’假设”；建议：在阶段 1 任务 3 中增加一句要求：由 PZn 序列（6.0e-5 → 6.9e-5 → 1.4e-4）写出对窗口 Zn 含量/蓝光响应的可证伪预测，使阶段 2 的证伪有阶段 1 的显式基线。）
- [minor] W per g-Te 部分与前面的分项损失物理链相互独立，只涉及文献基准表的换算，且它的核心难点（表内数值按 1 mW/cm² 才复现、原表“W/m²=1”标签自相矛盾）到阶段 3 才通过 README 点出，属于附加练习而非前两阶段证据推出的新问题。（证据：pack/stages/3/goal.md 任务 4 与 pack/stages/3/public/data/README.md 第 9 行；建议：在阶段 3 目标里先把该表与“超薄路线的价值判断”挂钩（如“CdTe 厚度从 2250 nm 降到 500 nm 后效率降幅与 Te 用量降幅相比是否划算”），再要求换算，避免读起来像插入的额外题。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用 audit/verify_reference.py 从公开 CSV 独立重算了全部关键数值：Table 3 的 4 个器件指标逐项一致；10 个光照电池的 Jsc、Voc、PCE、FF 与参考答案逐项一致（209 b3 11.88/0.489/2.74/47.3，201 b4 19.78/0.589/7.37/63.3，370 c4 19.51/0.649/8.83/69.7，343 d5 19.50/0.590/6.73/58.5 等）；三片均值（PZN06 7.20、PZN14 6.34）与 raw 与 Table 3 之间的差值（+0.29/+4.1%、+0.64/+10.5%）一致；Table 2 浸出值一致；Eg(x) 公式和 x 网格内插（0.63→2.914、0.24→2.523、0.33→2.588、0.574→2.841、0.764→3.111）一致；Eg 工作簿重算 x=0.42/0.55=0.7636 等一致；用 XPS 窗口 Zn/(Zn+Cd) 重算得到 0.576/0.229/0.326/0.762，与参考一致；29 条 EQE 光谱的峰位、峰值和 50% onset 全部逐条复现（包括 201 组 845 nm、209 组 825 nm、370 c4 835 nm、343 b3 810 nm、CSER 815 nm，以及 15 条无法映射到 Table 1/3 器件的记录）；XPS 深度表面值、600–5000 s 体内 S 均值（Reference 0.00、PZN06 2.047、PZN07 1.960、PZN14 0.837）、630、1230、1830 s 点值一致；XRD 峰位与强度逐项一致（Reference 强度原始值 81.1733/3.57696=22.69，参考写 22.7 正确）；W per gTe 12 行全部按 1 mW/cm² 口径复算一致（0.601/0.244/1.509），比值 0.601/0.244=2.46、0.601/1.509=0.398（参考写 0.40）一致。仅有两处措辞级小瑕疵，不影响数值。 | audit/verify_reference.py; pack/stages/1/public/data/table3_device_metrics.csv; pack/stages/1/public/data/jv_curves.csv; pack/stages/2/public/data/eg_model_x_grid.csv; pack/stages/2/public/data/eqe_spectra.csv; pack/stages/3/public/data/xps_depth_profiles.csv; pack/stages/3/public/data/xrd_patterns.csv; pack/stages/3/public/data/w_per_gte_benchmark.csv |
| 引用可追溯 | 25 | 4 | 每个关键数字都能对应到具体文件，以及文件中的具体电池编号、光谱 index 或刻蚀时刻：原始 J-V 精确到 cell_id（209 b3；201 a4 等），EQE 按 spectrum_index 分组，并给出不能映射到 Table 1/3 的块（207×3 / 208×4 / 211×4 / 253 / 348 / 362 / 364），XPS 给出具体 etch_time（0、10、20、30、620、630、1230、1830 s 和 600–5000 s 的 n=8 均值），XRD 给出 2θ 窗（20–30°、36–40°）与峰位/强度，W/gTe 给出每行对应的器件与厚度。与 pack 文件逐行核对无悬空引用。 | pack/stages/1/public/data/jv_curves.csv; pack/stages/2/public/data/eqe_spectra.csv; pack/stages/3/public/data/xps_depth_profiles.csv; pack/stages/3/public/data/xrd_patterns.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数与采样结构均复核：J-V 1300 行（10 个光照块和 3 个暗态块，每块 100 点，步长 0.0202 V）、EQE 29×141=4089 行、XRD 4×3702=14808 行、XPS 118 行（Reference、PZN06、PZN07 各 29 行，PZN14 31 行）、W 表 12 行、Table 1 5 行、Table 3 4 行、Table 2 3 行，与 README 与 provenance 一致；无量测缺失记为 0 的伪造，缺失项（PZN14 不在 Table 2、Baseline 的 XPS Zn/Cd）明确说明；单位问题主动指出并处理：cdcl2_um 实际为 nm、Rs 表头 W cm2 应为 Ω·cm²、W/m²=1 与数值矛盾须按 1 mW/cm² 才复现（100 倍差已验证）；PZN14 在 1230 s 的 S2p=0 为真实 0，不是空值；未发现重复行。 | pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; pack/provenance.md; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | task.md 与 provenance.md 明确给出数据集 DOI 10.5281/zenodo.265506（Zenodo 265506）、论文 DOI 10.1016/j.matchemphys.2017.01.067、许可 CC-BY-4.0、Zenodo related_identifiers 的 compiles 绑定、每个公开 CSV 由哪个 xlsx/sheet 派生的说明，以及未纳入公开阶段的文件清单；明确要求报告注明来源与许可，不得声称为原创。参考答案正文不对来源造假。 | pack/task.md; pack/provenance.md; pack/acceptance.md |
| 不确定性与局限 | 10 | 4 | 局限说明覆盖极全且与数据一致：PZN06 与 PZN07 的 PZn 同时变化（6.0e-5→6.9e-5）、Reference anneal_s=0 而处理器件 600 s（CdCl2 与退火混杂）；原始曲线 2–3 片/器件 vs Table 3 样本数与选片规则不明；无掩膜面积/光强记录，PZN06 +4.1% 与 PZN14 +10.5% 的 raw 与 Table 3 差异无法归因，而 Reference 与 PZN07 精确一致；PZN14 缺 Table 2，其 x 依赖 XPS 窗口口径；EQE 29 条中 15 条不可映射且标签混杂（Control/Reference 209）；EQE Eg 列比 hc/λ 高 0.02–0.03 eV（已复核 1239.84/410=3.024 等）；XPS 无溅射率标定且时间偏移 10 s；XRD 仅 20–40° 且归一化；W/gTe 含 Hypothetical 行且表头口径矛盾；明确写出“PZN14 Jsc 最低”只在 Table 3 口径成立（343 d5 原始 Jsc 19.50）；对“窗口光学解释”作了可证伪检验并说明输运/带阶/晶界不可区分。 | pack/private/reference.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; audit/verify_reference.py |

关键问题：
- [minor] 阶段 1 方法说明称 J-V “网格步长 0.01–0.02 V，用线性插值 V=0 会得 11.82/19.74 等、差 ≤0.35%”，但实测步长恒为 0.0202 V（不是 0.01–0.02），且 209 b3 最近采样 11.88 与线性插值 11.82 之差为 0.47%（209 a4 为 0.41%），超出所写 0.35%。主数值（11.88/19.78 等）本身正确。（证据：audit/verify_reference.py 输出：V steps min/max 0.0202/0.0203；Reference 209 b3 nearest=11.88 interp=11.82 diff%=0.47；Reference 209 a4 diff%=0.41；201 b4 interp=19.74 diff%=0.20；建议：改为“网格步长约 0.02 V；线性插值在 V=0 得 11.82/19.74，与最近采样差 ≤0.5%”。）
- [minor] “Zn 在所有器件 CdTe 体内均为 0”“S 进入 CdTe 体内只在 CdCl2 处理器件出现（Reference 为零）”这两句只在参考答案自定义的 600–5000 s 窗口内成立；公开数据在 5420–6030 s 起所有器件（含 Reference）出现显著 Zn（4.5–12.7 at%）与 S（Reference 5.74→20.04 at%），而 Cd/Te 仍占主导（约 30–50 at%）。措辞若脱离 600–5000 s 窗口会被误读为整层 CdTe 绝对为零。（证据：pack/stages/3/public/data/xps_depth_profiles.csv；audit/verify_reference.py 的 4500-6600s 输出：Reference 5420 s S=5.74、Zn=4.51，6020 s S=20.04、Zn=12.69；建议：在“体内”后显式限定“600–5000 s 窗口”，并补充说明 >5400 s 进入窗口/背接触相关区域后各器件（含 Reference）S/Zn 均上升，不能解释为 CdTe 整层绝对零。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "Table 3 Reference 2.74 / 2.6±0.2 / 11.0±0.7 / 483±7.1 / 47.9±4.2 / 10.5±2.5 / 218±49",
      "reference": "2.74, 2.6±0.2, 11.0±0.7, 483±7.1, 47.9±4.2, 10.5±2.5, 218±49",
      "recomputed": "完全相同（table3_device_metrics.csv 逐行读取）",
      "status": "matched",
      "source": "pack/stages/1/public/data/table3_device_metrics.csv"
    },
    {
      "claim": "Table 3 PZN06/PZN07/PZN14 best 7.08 / 8.83 / 6.09，mean 6.8±0.5 / 8.3±0.5 / 5.8±0.3，Rs 3.0/3.0/8.1，Voc 584/644/591，FF 60.1/69.8/56.1",
      "reference": "同上",
      "recomputed": "逐项一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/table3_device_metrics.csv"
    },
    {
      "claim": "Reference 209 b3 → 11.88 / 0.489 V / 2.74% / 47.3%；209 a4 → 11.39 / 0.488 V / 2.67% / 48.1%",
      "reference": "11.88/0.489/2.74/47.3; 11.39/0.488/2.67/48.1",
      "recomputed": "11.88/0.489/2.74/47.3; 11.39/0.488/2.67/48.1",
      "status": "matched",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    },
    {
      "claim": "PZN06 201 b4/a3/d4 → 7.37/7.19/7.04%，Jsc 19.78/19.58/18.92，Voc 0.589/0.584/0.581，FF 63.3/62.9/64.1，均值 7.20%",
      "reference": "7.37/7.19/7.04，均值 7.20",
      "recomputed": "7.37/7.19/7.04，均值 7.20（Jsc/Voc/FF 全部一致到小数点后两位）",
      "status": "matched",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    },
    {
      "claim": "PZN07 370 c4/d4 → 8.83/8.75%，Jsc 19.51/19.26，Voc 0.649/0.648，FF 69.7/70.2",
      "reference": "8.83/8.75, 19.51/19.26, 0.649/0.648, 69.7/70.2",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    },
    {
      "claim": "PZN14 343 b4/a4/d5 → 6.21/6.09/6.73%，Jsc 18.39/18.33/19.50，Voc 0.596/0.597/0.590，FF 56.7/55.7/58.5，均值 6.34%",
      "reference": "6.21/6.09/6.73, 均值 6.34",
      "recomputed": "6.21/6.09/6.73，均值 6.343，其余逐项一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    },
    {
      "claim": "PZN06 raw best 7.37 高于 Table 3 7.08（+0.29 abs，+4.1%）；PZN14 raw best 6.73 高于 6.09（+0.64，+10.5%）；Reference 与 PZN07 精确一致",
      "reference": "+4.1% / +10.5%",
      "recomputed": "0.29/7.08=4.10%，0.64/6.09=10.51%，2.74=2.74，8.83=8.83",
      "status": "matched",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    },
    {
      "claim": "三段分解：Jsc ×1.76（11.0→19.4）；Rs 10.5→3.0（29%）；FF 47.9→60.1（+12.2）；Voc +101 mV；Rsh 218→515；PZN06→PZN07 Voc +60、FF +9.7、Rsh 515→658、Jsc −1.0；PZN07→PZN14 Rs 3.0→8.1（×2.7）、FF −13.7、Voc −53、PZn ×2.03",
      "reference": "同上",
      "recomputed": "19.4/11.0=1.764，3.0/10.5=0.286，14/6.9=2.029，其余差值全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/table3_device_metrics.csv"
    },
    {
      "claim": "网格步长 0.01–0.02 V，线性插值 V=0 得 11.82/19.74，差 ≤0.35%",
      "reference": "步长 0.01–0.02 V，差 ≤0.35%",
      "recomputed": "步长恒为 0.0202 V；11.82/19.74 正确；209 b3 差 0.47%、209 a4 差 0.41%",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    },
    {
      "claim": "Table 2：Baseline 0.70→0.63 leached 0.07；PZN06 0.60→0.24 leached 0.36；PZN07 0.70→0.33 leached 0.37",
      "reference": "同上",
      "recomputed": "0.70/0.63/0.07；0.60/0.24/0.36；0.70/0.33/0.37",
      "status": "matched",
      "source": "pack/stages/2/public/data/table2_zn_leaching.csv"
    },
    {
      "claim": "Eg(x)：x=0.63→2.914、0.24→2.523、0.33→2.588、0.574→2.841、0.764→3.111；公式 0→2.42、1→3.54；网格 0.625→2.907、0.65→2.941",
      "reference": "2.914/2.523/2.588/2.841/3.111",
      "recomputed": "网格内插 2.914/2.523/2.588/2.841/3.111；公式值 2.913/2.523/2.588/2.840/3.112；0.625→2.907、0.65→2.941",
      "status": "matched",
      "source": "pack/stages/2/public/data/eg_model_x_grid.csv"
    },
    {
      "claim": "Eg 工作簿：PZN14 0.42/0.13→0.764、410 nm、3.05、3.11；PZN07 0.17/0.34→0.333、475、2.63、2.59；PZN06 0.12/0.39→0.235、500、2.50、2.52；Reference 0.31/0.23→0.574、440、2.84、2.84；Baseline 0.63/430/2.91",
      "reference": "同上",
      "recomputed": "x 重算分别为 0.76364/0.33333/0.23529/0.57407 完全一致；Vegard 列值与 Eg 公式一致（3.112/2.591/2.520/2.840）",
      "status": "matched",
      "source": "pack/stages/2/public/data/eg_workbook_summary.csv"
    },
    {
      "claim": "XPS 窗口 Zn/(Zn+Cd)：Reference 0.576、PZN06 0.229、PZN07 0.326、PZN14 0.762",
      "reference": "0.576/0.229/0.326/0.762",
      "recomputed": "0.5764/0.2286/0.3261/0.7618",
      "status": "matched",
      "source": "pack/stages/2/public/data/xps_window_composition.csv"
    },
    {
      "claim": "PZn 序列 PZN06 6.0 / PZN07 6.9 / PZN14 14 / Optimum 11.4（x=0.6），PZN07→PZN14 PZn ×2.03",
      "reference": "6/6.9/14/11.4，×2.03",
      "recomputed": "partial_pressure_x.csv 一致；14/6.9=2.029",
      "status": "matched",
      "source": "pack/stages/2/public/data/partial_pressure_x.csv"
    },
    {
      "claim": "EQE 29 条光谱；201 组 4 条峰 79.2–80.0% @650–690 nm、onset 845；370 c4 76.7% @535、835；209/Reference 组 6 条（index 11–14/20/21）峰 46.9–52.2% @570–695、onset 825；Baseline 96 a1 86.6% @510、840；343 b3 67.8% @510、810；CSER 343 b5 76.7% @510、815；其余 15 条（207×3/208×4/211×4/253/348/362/364）",
      "reference": "同上",
      "recomputed": "逐条复现：idx0–3 峰 80.0/79.5/79.2/79.8 @650–690 onset845；idx27 76.7@535 onset835；idx11–14,20,21 峰 51.7/52.2/52.0/48.1/47.1/46.9 onset825；idx15 86.6@510 onset840；idx22 67.8@510 onset810；idx23 76.7@510 onset815；剩余 15 条类别计数一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/eqe_spectra.csv"
    },
    {
      "claim": "EQE Eg 列比 hc/λ 高 0.02–0.03 eV（1239.84/410=3.024 vs 3.05；/475=2.610 vs 2.63；/500=2.480 vs 2.50；/440=2.818 vs 2.84；/430=2.883 vs 2.91）",
      "reference": "0.02–0.03 eV",
      "recomputed": "3.024/2.610/2.480/2.818/2.883，差值 0.026/0.020/0.020/0.022/0.027",
      "status": "matched",
      "source": "pack/stages/2/public/data/eg_workbook_summary.csv"
    },
    {
      "claim": "XPS 深度 Reference 表面 S 1.02/0/0，620/1220/1820 s 与 600–5000 s（n=8）均值 0.00；PZN06 表面 0.79/1.25/1.70/1.46、630/1230/1830 = 1.90/1.39/1.78、均值 2.05；PZN07 0.81/1.05/1.34/1.22、2.20/1.57/1.31、均值 1.96；PZN14 0.38/0.43/0.64/0.61、1.30/0.00/0.65、均值 0.84，剖面至 16230 s；Zn 在 600–5000 s 全 0",
      "reference": "同上",
      "recomputed": "1.023/0/0；0.00(n=8)；0.785/1.25/1.70/1.464；1.897/1.391/1.775；2.047；0.809/1.046/1.34/1.22；2.20/1.57/1.31；1.960；0.384/0.435/0.639/0.612；1.296/0/0.653；0.837；PZN14 31 点末 16230 s；600–5000 s 内 Zn2p3 全为 0",
      "status": "matched",
      "source": "pack/stages/3/public/data/xps_depth_profiles.csv"
    },
    {
      "claim": "XPS 体内 Zn 全部为 0（CdTe 体内）；S 进入体内只在 CdCl2 器件出现（Reference 为零）",
      "reference": "CdTe 体内 Zn=0，Reference S=0",
      "recomputed": "在 600–5000 s 窗口成立；但 5420–6030 s 起所有器件（含 Reference）Zn=4.5–12.7 at%、S=5.7–20.0 at% 上升",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/xps_depth_profiles.csv"
    },
    {
      "claim": "XRD：每器件 3702 点，CdTe(111) 23.77/23.81/23.80/23.82°、I≈554（原始 553.597）；36–40° 最强峰 Reference 38.17°/3.6、PZN06 39.57°/18.4、PZN07 38.21°/81.2、PZN14 39.52°/12.0；强度比 4.4–22.7 倍",
      "reference": "同上",
      "recomputed": "逐项一致；原始值 553.597/3.57696/18.3882/81.1733/12.0382，81.1733/3.57696=22.69、81.1733/18.3882=4.41",
      "status": "matched",
      "source": "pack/stages/3/public/data/xrd_patterns.csv"
    },
    {
      "claim": "W per gTe：8.8%/0.248 cm²/500 nm→0.601；16.1%/2250 nm→0.244；14%/1 cm²/2250 nm→0.212；First Solar 22.1%/1 cm² 500 nm→1.509、2000 nm→0.377；Paudel 11.0%/500 nm/0.06 cm²→0.751、11.2%/600 nm→0.637；比值 0.601/0.244=2.46、0.601/1.509=0.40；按 1 mW/cm² 才复现，100 mW/cm² 大 100 倍",
      "reference": "同上",
      "recomputed": "12 行全部按 Po=η·0.001·A、m=0.5·5.86·t·A 复现（0.6007/0.2442/0.2124/1.5085/0.3771/0.7509/0.6371）；比值 2.460、0.398；×100 验证确实大 100 倍",
      "status": "matched",
      "source": "pack/stages/3/public/data/w_per_gte_benchmark.csv"
    },
    {
      "claim": "行数/点数：Table 1 5、Table 3 4、Table 2 3、EQE 29×141、XRD 4×3702、XPS 29/29/29/31、W 12 行",
      "reference": "同上",
      "recomputed": "1300 J-V 行、4089 EQE 行、14808 XRD 行、118 XPS 行、12 W 行、5/4/3 Table 行，全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/jv_curves.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "仅基于 pack 中公开 CSV 复核，未接触原始 xlsx/来源数据（source_data/ 不在本工作区）；未独立复核论文 DOI 与 Zenodo 记录的外部真实性（仅核对 pack 内声明一致性）；Table 3 的 mean±SD 样本数与选片规则、掩膜面积、光源标定无法从公开数据验证（参考答案已声明）；XPS 深度无溅射率标定，因此“体内”的判断限于 600–5000 s 窗口；EQE 光谱与器件的编号映射仅能按标签核对，无法独立验证 343 编号是否确实属于 PZN14；W/gTe 表的“1 mW/cm²”仅为逆推口径，无原始工作簿表头佐证。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-d66be9ef5efdff13d9cf6eeda25a1e30164afa2af620a0f46fc31928e0bb87a3`
- 科研协作设计专家：`local-0389ea45d1abf65e0acf737a1171b24cbdf2dff3a69c27249477f232f852f49e`
- 证据审计专家：`local-bfd720cf8c482fc7d6079420ff65eedefa7514ac344a71bbb11bea13804a377f`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2027-01-01 说“开始执行计划”，批准 plan5.0 的 29 条自动化 Roll 题包
- 时间：2027-01-01T22:51:30+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
