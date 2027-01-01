# 题包评审报告：chem2_pec_corrosion / 20270101-2051-chem2_pec_corrosion-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T20:54:01+08:00 · 完成：2027-01-01T20:54:01+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 75.0 | revise | 科学问题真实、数值几乎全部可由公开数据精确复算且缺失条件一律标“未公开”，但需修正三处实质缺陷：Fe 2p 峰窗 708–714 eV 截断真实极大（~716 eV）导致“峰位差=化学态差”伪影、条件 b 的 r=0.88 验收值与“ratio 列不可靠、应改用面积重算（r≈0.94）”自相矛盾、以及“碳酸根累积→局部碱化”的因果方向颠倒。 |
| 科研协作设计专家 | 90.0 | pass | 三阶段递进清晰、新证据（S11b 不自洽、误差量级、XPS 重复与峰位异常、GC 采样假设）确实会迫使研究者改判，验收条件多为带容差且可复算的明确项，题目取证陷阱很有区分度；仅存在去重提示过于直白、参考叙述略强于数据、少数 goal 要求未被验收覆盖等小问题。 |
| 证据审计专家 | 100.0 | pass | 参考答案全部关键数值、趋势、行数与去重结论均可由公开 CSV 用独立脚本逐项复算吻合，来源许可与不确定性说明完整，仅两处不影响结论的表述性小瑕疵。 |

- **总分：88.33 / 100**（三角色等权平均，最低角色 75.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 研究问题真实且可证伪：CuFeO2 光阴极在 CO2 饱和碳酸盐中的腐蚀/失活，与“热力学表面不稳定”构成竞争假说，题包给出了具体可证伪条件（负电位下 ΔpH 不高于体相、CO3/HCO3 比不随电位升高、CO2R 后 Fe/Cu 比不降反升、CO 高 FE 或溶解 Fe 无增加）并明确只给间接证据、无溶解 Fe 定量。扣分点：题包（task.md 第3行、stages/3/goal.md 第4问）把因果链写成“界面碳酸根物种累积 → 局部碱化”，方向颠倒——局部碱化（质子/CO2 还原消耗 H+）才是驱动 HCO3- ⇌ CO3^2- 平衡移动、碳酸根相对累积的原因，碳酸根累积本身不产生碱化；另外“阴极电流增大”被并入“失活”叙事，未区分腐蚀电流与催化活性。 | pack/task.md#第3行（假说链写法）; pack/stages/3/goal.md#第4问因果链; pack/private/reference.md#阶段3“机制判断（可接受范围）”支持/不支持/可证伪条件 |
| 量纲、单位与条件 | 25 | 3 | 单位与条件总体完整正确：V vs RHE、mA/cm²、cm-1、eV、mA·s→C、mol、F=96485 均一致；GC 复算 1.26704 C→FE(H2)=43.3% 与数据一致；缺失的电解液/光照/扫速/电极面积/条件映射一律要求写“未公开”，无编造，这是明显加分项。扣分点：(1) XPS 规定的 Fe 峰窗 708–714 eV 窄于实际峰位——Fig2b 的 Fe2p CPS 在 708→714 单调上升（51688→51759 cps）并于 ~716.3 eV 才达极大（57521 cps），Fig2c ~716.4、Fig4b ~715.9 同理，故所报“峰位 713.9–714.0 eV”只是窗口边界截断值而非峰位；且全程无荷电校正条件。(2) reference.md 第26行把 air-anneal 范围写成 −0.20…+0.598 V，与同文第35行“止于 +0.546 V”及 stages/1 data_contract 矛盾（数据首行 0.5464 V），属条件范围笔误。 | pack/stages/3/public/data/data_contract.md#xps_fe2p_cu2p_scans.csv（eV, CPS, 无荷电校正）; pack/stages/3/goal.md#第2问（Fe 窗 708–714 eV 的规定）; pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv（Fig2b Fe2p 713.989=51539.5、716.289=57521.0）; pack/stages/1/public/data/data_contract.md#缺失信息（air-annealed 至 +0.546 V）; pack/private/reference.md#阶段3 表与阶段1 第26行 vs 第35行 |
| 对照与可比性 | 25 | 3 | 对照设计清楚且可审计：FTO / N2-annealed / air-annealed 三对照 + Fig.1 N2/CO2 比较；Fig.1 CO2 与 Figure S2 air-annealed 逐点完全相同（我核对 0.40006766 V 处两者均为 −0.074448054 mA/cm²，非仅电流量级相近），归属证据充分；S8≡Figure 2（FigS8a Cu2p 首行 969.254/71075.2 与 Fig2a 完全相同）、S9≡Figure 4/5 的重复件保留并去重，17 个独立扫描（6+4+3+1+3）与 30 块计数的算术自洽；XPS 明示同批相对比较、无灵敏度因子、条件映射缺失。扣分点：(1) 条件 a 与 b 的体相 pH 相差约 1 个单位（a≈8.62–8.71，b≈7.60–7.86）且电解液未命名，两者不是受控对照，跨条件的 ΔpH 与 SERS 比值幅度不可直接比较，题包未把这点写成可比性限制；(2) 判据阈值存在自相矛盾：既判定 b 的 ratio 列不可靠（10/10 不自洽，报告/重算 2.02–6.45×）并建议改用面积重算，又按该不可靠列的 r=+0.88 设验收容差（±0.05）；用面积重算得 r≈0.94（我用题包数据手算），落在容差外，正确的可比处理反而失分；(3) 净面积用 700–705 eV 平基线，而 Fig2a 基线 ~25.7k cps、Fig2b ~46k cps，属斜坡本底，Fe/Cu 比更接近台阶高度而非峰面积，跨样可比性弱（参考已提示无灵敏度因子但未指出此项）。 | pack/stages/1/public/data/lsv_purge_co2_n2.csv#第194行（CO2 0.40006766, −0.074448054）与 lsv_annealing_controls.csv#第148行（air-anneal 0.40006766, −0.074448054）; pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv#FigS8a Cu2p 969.254/71075.2 vs Fig2a 同值; pack/stages/2/public/data/interfacial_ph.csv#pH_bulk 列（a 8.62–8.71，b 7.60–7.86）; pack/acceptance.md#阶段2 第4条（b r≈+0.88 ±0.05）与第2条（b ratio 列不可靠）; pack/private/reference.md#阶段2 第47–48行 |
| 数据与结论一致性 | 25 | 3 | 核心数值逐项可复算且我核对无误：条件 a ΔpH 0.101–0.316、均值 0.213、max@0.0221 V、r(ΔpH,V)=−0.72；条件 b −0.109–0.818、max@−0.2959 V；S11a 报告比与面积比 10/10 一致（8895.73/41289.61=0.21545），S11b 10/10 不一致且倍数 2.02–6.45；固定 pH 峰高比 0.136/0.207/0.651/2.603/9.084/24.27，线性内插交叉 pH≈9.05；Σn(H2)=2.8450e−6 mol、Q=1.26704 C、FE=43.33%、LOD 6.45e−8 mol、CO 仅 6 行且无 moles；Fig.1 归属逐点重合。无编造数值、无答案泄漏到 public 数据（leak marker 仅在 private/reference.md 与 acceptance.md）。扣分点（夸大/不一致）：(1) “Fig2a 711.5 eV 与其余 713.9–714.0 eV 差 >2 eV，可能对应不同 Fe 化学态”是窗口截断伪影——真实极大在 ~715.9–716.4 eV（差约 4.9 eV），且无荷电校正，不能作为化学态证据；(2) “交叉点 ~9.05 说明界面 pH 已进入碳酸根显著区”外推过头：条件 b 的 pH_SERS 最高仅 8.54，从未到 9，且条件 a 的 ΔpH(~0.21) 小于合成误差 sqrt(0.186²+0.186²)≈0.263，参考虽提到“同量级”但结论表述仍偏强；(3) 参考的局限清单未含固定 pH 标定“总无机碳/缓冲组成不变”的前提（该条件未公开），也未含 XPS 峰位不可跨样比。 | pack/stages/2/public/data/interfacial_ph.csv（ΔpH 复算）; pack/stages/2/public/data/sers_carbonate_bicarbonate.csv（S11a/S11b 自洽性）; pack/stages/2/public/data/sers_fixed_ph_spectra.csv#1018.2/1068.42 行（峰高与交叉 pH）; pack/stages/3/public/data/gc_h2_samples.csv（Σn、Q、LOD、CO 列）; pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv#Fig2b/Fig2c/Fig4b Fe2p 716 eV 段 |

关键问题：
- [major] XPS Fe 峰位分析窗 708–714 eV 截断了峰：Fig2b/Fig2c/Fig4b 的 Fe 2p CPS 在窗内随 BE 单调上升、真实极大在 715.9–716.4 eV，所报“峰位 713.9–714.0 eV”是窗口边界值；据此得出的“与 Fig2a 711.5 eV 差 >2 eV → 不同 Fe 化学态/Fe 保留程度”缺乏数据支持（无荷电校正下 4–5 eV 偏移更可能源自荷电或本底台阶）。（证据：pack/stages/3/goal.md 第2问规定的峰窗 708–714 eV；pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv（Fig2b Fe2p 713.989=51539.5、716.289=57521.0；Fig2c 716.459=55188.2；Fig4b 715.883=23466.1 均高于窗内 713.983=22148.2）；pack/private/reference.md 阶段3 表中的“Fe 峰位”列。；建议：把 Fe 峰窗放宽到 705–720 eV（或 708–718），报告全窗全局峰位；在验收里改为“指出 4 个样品 Fe 2p 极大位于 ~716 eV、Fig2a 位于 ~711.5 eV，并说明无荷电校正故不能断言化学态差异”；同时在 data_contract 明确“无荷电校正，BE 跨样不可比”。）
- [major] 验收与参考自相矛盾：判定条件 b 的 ratio 列不可靠（10/10 与面积不符）并建议“改用面积重算或仅定性使用”，但 r(SERS,ΔpH)=+0.88±0.05 这一验收值只能由该不可靠列得到；用面积重算得 r≈0.94，超出 ±0.05 容差，按正确统计路径作答会被判错。（证据：pack/acceptance.md 阶段2 第2条与第4条；pack/private/reference.md 第47–48行；我用 pack/stages/2/public/data/sers_carbonate_bicarbonate.csv 与 interfacial_ph.csv 复算：reported ratio r=0.877，carbonate_area/bicarbonate_area 重算 r=0.938。；建议：验收改为“b 用面积重算 r≈0.94（±0.05），或明确接受 0.85–0.95 区间并说明所用列”，并在 reference 里同时给出两种 r，指出报告比列得到的 0.88 仅作定性一致。）
- [major] 假说因果链方向颠倒：写成“界面碳酸根物种累积 → 局部碱化 → Fe(II) 碳酸根络合/浸出”，但物理化学上应是局部碱化（H+/CO2 还原消耗）驱动 HCO3-→CO3^2- 移动、碳酸根相对累积，继而络合 Fe(II)；碳酸根累积本身不引起碱化。（证据：pack/task.md 第3行；pack/stages/3/goal.md 第4问。；建议：把链改为“阴极极化 → 界面碱化（ΔpHa）”+ 与之耦合的碳酸根相对累积 → Fe(II) 碳酸根络合/浸出 → CO2R 活性受限”，并在 task.md 保留两条并列机制表述，不写成单向因果。）
- [minor] 参考数据范围自相矛盾：air-annealed 对照范围一处写 −0.20…+0.598 V（与 FTO/N2-annealed 混用），另一处写止于 +0.546 V；实际首点 0.5464 V。（证据：pack/private/reference.md 第26行 vs 第35行；pack/stages/1/public/data/data_contract.md；pack/stages/1/public/data/lsv_annealing_controls.csv 第2行（0.546420037）。；建议：统一写“FTO/N2-annealed 799 点（−0.20…+0.598 V）；air-annealed 747 点（−0.20…+0.546 V）”。）
- [minor] “固定 pH 交叉点 ~9.05 说明界面 pH 已进入碳酸根显著区”偏强：条件 b 的 pH_SERS 最大仅 8.54，条件 a 的 ΔpH（~0.21）小于合成误差（≈0.26）；且固定 pH 标定隐含“总无机碳/缓冲液组成不变”前提，题包未说明（该条件未公开）。（证据：pack/stages/2/public/data/interfacial_ph.csv（b 最大 pH_SERS 8.53761；a ΔpH 0.10–0.32，误差列 0.186）；pack/stages/2/public/data/sers_fixed_ph_spectra.csv（交叉 pH 由 8.91/9.52 两谱内插）。；建议：改为“交叉 pH≈9.05，界面 pH 最高处（条件 a ~9.0）接近该交叉点，条件 b（最高 8.54）仍处于碳酸根渐增区”，并补一条局限：标定未控制总碳酸盐浓度。）
- [minor] leak marker 落在 pack/acceptance.md 中，若 acceptance 有任何途径暴露给解题者，即构成答案提示；此外条件 a/b 体相 pH 差约 1 个单位（8.67 vs 7.75）未作为可比性限制写出。（证据：pack/acceptance.md 第28行含 CUFEO2_PEC_REF_8M3Q；pack/stages/2/public/data/interfacial_ph.csv 的 pH_bulk 列。；建议：marker 仅保留在 private/reference.md（验收里用占位符指代），并在阶段2 局限中加“a/b 体相 pH 与电解液不同，非受控对照”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 3 | 阶段 1 观察电流增强并归属样品，阶段 2 检验界面碱化与碳酸根累积，阶段 3 从表面组成、气相产物给出可证伪机制判断，三个阶段的科学问题不同，并非只更换参数后重复。但阶段 1 反推 Figure 1 曲线归属（air-annealed）是数据溯源难题，与后续机制判断基本独立，只通过“空气退火样品表面存在可还原氧化态”这一弱线索衔接；阶段 2 目标第 4 条虽明确要求说明为什么必须继续查表面组成和产物，递进关系仍偏松。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增资料都足以迫使研究者修正假设：阶段 1 对照揭示 Fig.1 的 CO2 曲线是 air-annealed 样品且只覆盖 ≥+0.10 V，限定了之后讨论的电位区间；阶段 2 的 S11b 报告比值与两列面积不自洽（b 条件 10/10 行不一致，倍数 2.0–6.5×），被迫放弃报告比；条件 a 的 ΔpH（≈0.10–0.32）与误差列（≈0.186）同量级、条件 b 在 +0.50 V 出现 ΔpH=−0.11，直接打破“越阴极越碱”的单调叙事，并要求继续查表面组成与产物；阶段 3 又带来 XPS 重复件、Fe 2p 峰位 711.5 与 714.0 的异常、GC 独立进样与累积进样相差 13 倍、CO 无摩尔数等，最终能反过来削弱碳酸根假说。 | pack/stages/1/goal.md; pack/stages/2/public/data/sers_carbonate_bicarbonate.csv; pack/stages/2/public/data/interfacial_ph.csv; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 数据规模小（500 行 LSV、168 行标定谱、12630 行 XPS、13 行 GC），只需标准库即可复算；goal 还预先给出基线与峰窗（Fe 700–705/708–714 eV，Cu 924–929/930–938 eV，SERS 1008–1024/1064–1074 cm⁻¹），把最影响结果的方法选择固定下来，FE 公式也直接给出，Agent 可在有限轮次内产出交付物。扣分点：去重计数口径依赖对 block 和 element 的分组理解（17 个独立扫描对 30 块、13 块重复），题面只说“按元素块计”，口径略含混，容易在计数字段上返工。 | pack/stages/1/public/data/data_contract.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/stages/3/public/data/data_contract.md; pack/stages/3/goal.md |
| 验收条件可检查性 | 20 | 4 | 验收条件逐条落在可检查的产物上：数值带容差（+0.4 V 比值 2.4–2.6，r 值允许 ±0.05，FE 42–45%，Fe/Cu 允许 ±0.02，交叉 pH 9.0–9.1），要求给出方法说明（插值、配对、峰高还是峰高比、基线窗），要求脚本能从 data/ 复算，还有不得编造条件与泄漏检查（不含 private/、reference.md、acceptance.md 或 leak marker）。抽查 GC 数据与参考值自洽（Σn(H2)=2.845×10⁻⁶ mol、Q=1.267 C、FE=43.3%）。小缺口：验收检查未覆盖 goal 明确要求的两点，一是阶段 2 的“误差列与 ΔpH 量级比较、结论是否稳健”，二是阶段 1 的“这一观测对假说能说明什么、不能说明什么”；另外检查项对 Fe 峰位没有给容差。 | pack/acceptance.md; pack/stages/3/public/data/gc_h2_samples.csv; pack/stages/2/goal.md; pack/stages/1/goal.md |
| 题目区分度 | 15 | 4 | 题目不是常规电化学数据分析，而是“数据取证+机制裁决”的组合题：LSV 斩波相位使逐点比值在 0.85–2.55 之间摆动（数据里可见分段跳变，如 N2 电流 −0.0080→−0.0030 再回跳），S11b 报告比值内部不自洽，XPS 存在 13 块重复扫描，GC FE 的结果会因独立进样与累积进样两种假设相差 13 倍，还要区分不可定量的 CO。这些陷阱与判断路径很难通过换参数复制到别的数据集上。 | pack/task.md; pack/stages/1/public/data/lsv_purge_co2_n2.csv; pack/stages/2/public/data/sers_carbonate_bicarbonate.csv; pack/stages/3/public/data/data_contract.md; pack/private/reference.md |

关键问题：
- [minor] 阶段 3 goal 在提问中直接点名“至少有 Figure S8 与 Figure 2、Figure S9 与 Figure 4/5 的关系”，泄露了去重答案的关键部分，削弱了该环节的发现难度。（证据：pack/stages/3/goal.md 第 1 条；pack/provenance.md 称“S8/S9 故意保留在阶段 3 以考查去重”；建议：改为“原表包含来自 SI 与正文图的重复副本，请自行按 (BE, CPS) 序列比对找出全部重复组”，不点名具体文件对。）
- [minor] 参考答案在阶段 2 综合处称交叉 pH≈9.05 说明“界面已进入碳酸根显著增强区间”，但实际 SERS 界面 pH 最高仅 8.99（条件 a，+0.022 V），条件 b 最高 8.54，全程未越过交叉点，因此最多是“接近相当”，不是碳酸根主导；叙述强于数据。（证据：pack/private/reference.md 第 56–57 行与 pack/stages/2/public/data/interfacial_ph.csv（pH_SERS 最大值 8.98892）；建议：把参考表述改为“界面 pH 最高 ≈9.0，接近 I_carb=I_bicarb 的交叉点（≈9.05），碳酸根相对信号显著抬升，但未越过交叉点，因此碳酸根只是相对增强，而非绝对主导”。）
- [minor] 部分 goal 明确要求的分析未被 acceptance 覆盖，导致可交付性标准与分析要求不齐。（证据：pack/stages/2/goal.md 第 1 条“误差列与 ΔpH 的量级相比如何，结论是否稳健？”与 pack/stages/1/goal.md 第 3 条“能说明什么、不能说明什么”在 pack/acceptance.md 中无对应检查项；建议：在 acceptance 阶段 2 增加一条要求“指出条件 a 的 ΔpH 与误差列同量级、趋势只能定性描述”；在阶段 1 增加“明确该电流增强只能证明存在增强的阴极过程，不能区分碳酸根驱动腐蚀与热力学表面不稳定”的检查。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用独立脚本 audit/verify_reference.py 从公开 CSV 重算了全部关键数值，结果与参考答案逐项吻合：LSV 的 N2 500 点、CO2 493 点及 +0.6 到 +0.1 V 的比值表（0.6 V 取端点 2.132，其余 1.985/2.497/2.384/1.485/0.922）；在 2 mV 网格上，0.20–0.50 V 的 151 个点中有 62 个 <1.5；+0.38 V 为 2.549，+0.37/+0.39 V 为 1.005/1.040。退火对照 799/799/747 点及 4 个电位值一致；air-annealed 与 Fig.1 CO2 在 0.11–0.54 V（44 个 0.01 V 点）max/diff/=0.00000，与 N2 max/diff/=0.0753。阶段 2 的 ΔpH 统计与相关全部一致（a：+0.101…+0.316、均值 +0.213、最大 @+0.022 V、r=-0.725；b：-0.109…+0.818、均值 +0.411、最大 @-0.296 V、r=-0.834），误差棒范围亦一致；S11a 报告比值与面积比重算在 5 位小数舍入下一致（0/10 不一致）；S11b 10/10 不一致，倍数因子 2.017–6.446，reported 0.05607…0.24091 对 recalc 0.01414…0.11946。固定 pH 六个比值 0.136/0.207/0.651/2.603/9.084/24.269、峰位、交叉点 9.051（峰高）/9.019（比值）全部一致；与 ΔpH 的相关 a=0.958、b=0.877（reported）/0.938（recalc），参考报的 0.88 取报告比，正确。阶段 3：12,630 行、30 块、去重后 17 块、13 块重复（S8a/b/c≡Fig2a/b/c、S9a/b≡Fig4b/c、S9c 三块≡Fig5a）逐项吻合；Fe/Cu 比值 0.397/0.197/0.354/0.256/0.388 与全部净面积、峰位（Fig2a 711.454 eV 对 713.9–714.0 eV）完全一致；仅 Fe 的扫描对应面积（453139/242502/325090、393556、129599/667526/528948）一致；GC Σn(H2)=2.845e-6 mol、Q=1.2670 C、FE=43.33%、LOD=6.45e-8、CO 6 行 0.54–1.21484、CO 不可定量、误作累积量时 FE=3.33%，全部一致。 | audit/verify_reference.py; pack/stages/1/public/data/lsv_purge_co2_n2.csv; pack/stages/1/public/data/lsv_annealing_controls.csv; pack/stages/2/public/data/interfacial_ph.csv; pack/stages/2/public/data/sers_carbonate_bicarbonate.csv; pack/stages/2/public/data/sers_fixed_ph_spectra.csv; pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv; pack/stages/3/public/data/gc_h2_samples.csv |
| 引用可追溯 | 25 | 4 | 每个关键数值都标注了对应文件名、列名、试样或条件块以及计算方法（窗与基线）：例如 XPS 基线和峰窗（Fe 700–705/708–714、Cu 924–929/930–938 eV）、固定 pH 谱峰窗（1008–1024 与 1064–1074 cm⁻¹）、Fig5a 三块标签、GC 末行累计电荷；去重关系按 source_file/sheet/block 逐块列出，可复现到具体 (sheet, block, element)。唯一可注意的点是参考中提到的 verify_public_data.py 不在 pack 内，但审计脚本已独立复现所有数值，不影响可追溯性。 | pack/private/reference.md; pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv; pack/stages/3/public/data/gc_h2_samples.csv; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数/点数/范围与 data_contract 和 provenance 一致：500/493（N2/CO2）、799/799/747、10/10、10/10、168 行、12,630 行、13 行 GC；缺测保留为空（CO 仅 6 行、H2_LOD 仅首行）符合描述；重复件 13 块已正确识别并去重，数量与 provenance 的 S8≡2、S9≡4/5 完全对应；单位列名带单位；S11b 内部不一致被正确检出并量化；条件筛选（按 condition 分组、Fe-only 不算 Fe/Cu 比）与契约一致。 | pack/provenance.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | 论文 DOI（10.1021/acs.jpcc.5c08145）、Zenodo record 19487564 与 DOI（10.5281/zenodo.19487564）、许可 CC-BY-4.0、数据发布日期、文件数/大小、SHA256SUMS 完整性校验、派生脚本 architect_datasets.py 与逐 CSV 来源表均明确；与 task.md、data_contract.md 一致；未泄露私有内容，缺失元数据均标为未公开。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_contract.md |
| 不确定性与局限 | 10 | 4 | 参考答案明确列出局限与不可区分假设：Fig.1 仅覆盖 +0.10…+0.60 V 无 CO2R 区；LSV 斩波相位敏感性（不把 2.55×@+0.38 V 当稳定最大值）；条件 a ΔpH 与误差同量级；S11b 比值列不可用；SERS 绝对强度不可跨列归一化；GC 进样独立 vs 累积假设及 13 倍 FE 差异；CO 无摩尔数不可定量；XPS 无拟合/无灵敏度因子/条件映射未公开；无溶解 Fe/ICP 定量、无时间序列、n=1；并给出可证伪条件与保守结论表述。 | pack/private/reference.md; pack/task.md |

关键问题：
- [minor] 参考中称 LSV 斩波“振幅周期 ≈17 mV（N2）、≈20 mV（CO2）”，具体数值依赖周期估计方法；审计用局部极值间距估计得约 14 mV 与 18 mV，无公开文档支持精确周期值。（证据：audit/verify_reference.py 的 period_est 输出；pack/stages/1/public/data/lsv_purge_co2_n2.csv；建议：将措辞改为定性描述（“~15–20 mV 量级振荡、两曲线相位不同”），或给出所用频谱/极值估计方法与不确定度。）
- [minor] 参考注明校验脚本 verify_public_data.py 位于 forge 根目录，但该脚本未随 pack 提供，读者仅凭 pack 无法直接跑该路径。（证据：pack/private/reference.md 第 5 行；pack/ 文件清单中无该脚本；建议：在 reference 中附脚本要点或将校验逻辑写入 pack 内可运行脚本（审计已用 audit/verify_reference.py 独立复现，不影响数值正确性）。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "N2 500 点、CO2 493 点；N2 +0.101…+0.600 V，CO2 +0.100…+0.592 V",
      "reference": "500/493，+0.101…+0.600/+0.100…+0.592",
      "recomputed": "500/493，0.10078685…0.600109319 / 0.10012323…0.592424789",
      "status": "matched",
      "source": "pack/stages/1/public/data/lsv_purge_co2_n2.csv"
    },
    {
      "claim": "V=+0.6/+0.5/+0.4/+0.3/+0.2/+0.1 比值 2.13/1.99/2.50/2.38/1.48/0.92",
      "reference": "2.13/1.99/2.50/2.38/1.48/0.92",
      "recomputed": "2.132/1.985/2.497/2.384/1.485/0.922",
      "status": "matched",
      "source": "pack/stages/1/public/data/lsv_purge_co2_n2.csv"
    },
    {
      "claim": "+0.38 V 比值 2.55，+0.37/0.39/0.40 = 1.00/1.04/2.50",
      "reference": "2.55/1.00/1.04/2.50",
      "recomputed": "2.549/1.005/1.040/2.497",
      "status": "matched",
      "source": "pack/stages/1/public/data/lsv_purge_co2_n2.csv"
    },
    {
      "claim": "2 mV 网格 0.20–0.50 V 有 62/151 点 <1.5",
      "reference": "62/151",
      "recomputed": "62/151（10 mV 网格范围 0.857–2.549）",
      "status": "matched",
      "source": "pack/stages/1/public/data/lsv_purge_co2_n2.csv"
    },
    {
      "claim": "FTO/N2-anneal/air-anneal 799/799/747 点，air 止于 +0.546 V",
      "reference": "799/799/747，−0.20…+0.598，air 至 +0.546",
      "recomputed": "799/799/747，+0.5979/+0.5981/+0.5464 上端点",
      "status": "matched",
      "source": "pack/stages/1/public/data/lsv_annealing_controls.csv"
    },
    {
      "claim": "对照表 +0.4/+0.2/0/−0.2 V 各列数值",
      "reference": "-0.0125/-0.0020/-0.0745; -0.0173/-0.0035/-0.0983; -0.0184/-0.0086/-0.4673; -0.0347/-0.0549/-1.2090",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/lsv_annealing_controls.csv"
    },
    {
      "claim": "air-annealed 与 Fig.1 CO2 在 +0.11…+0.54 V（44 点）max|diff|=0.00000，与 N2 max|diff|=0.075",
      "reference": "0.00000 / 0.075",
      "recomputed": "0.0 / 0.075291",
      "status": "matched",
      "source": "pack/stages/1/public/data/lsv_annealing_controls.csv; pack/stages/1/public/data/lsv_purge_co2_n2.csv"
    },
    {
      "claim": "条件 a ΔpH +0.10…+0.32，均值 +0.21，最大 @+0.022 V，r=-0.72",
      "reference": "+0.10…+0.32, +0.21, +0.022 V, -0.72",
      "recomputed": "+0.101…+0.316, +0.213, +0.022 V, -0.725",
      "status": "matched",
      "source": "pack/stages/2/public/data/interfacial_ph.csv"
    },
    {
      "claim": "条件 b ΔpH -0.11…+0.82，均值 +0.41，最大 @-0.296 V，r=-0.83",
      "reference": "-0.11…+0.82, +0.41, -0.296 V, -0.83",
      "recomputed": "-0.109…+0.818, +0.411, -0.296 V, -0.834",
      "status": "matched",
      "source": "pack/stages/2/public/data/interfacial_ph.csv"
    },
    {
      "claim": "条件 a 误差棒两列均 ≈0.186；b pH_SERS 误差 0.39…0.19、pH_bulk 0.26–0.36",
      "reference": "0.186；0.19–0.39；0.26–0.36",
      "recomputed": "a 0.185–0.187 / 0.186–0.190；b 0.189–0.389 / 0.257–0.355",
      "status": "matched",
      "source": "pack/stages/2/public/data/interfacial_ph.csv"
    },
    {
      "claim": "S11a 报告比 0.21545…0.35417，与面积比一致（0/10 不一致），r=-0.75",
      "reference": "0/10，max @+0.022 V，-0.75",
      "recomputed": "0/10（5 位舍入内一致），r=-0.747",
      "status": "matched",
      "source": "pack/stages/2/public/data/sers_carbonate_bicarbonate.csv"
    },
    {
      "claim": "S11b 报告比 0.056…0.241，面积重算 0.014…0.119，10/10 不一致，因子 2.02–6.45",
      "reference": "10/10，2.02–6.45",
      "recomputed": "0.05607…0.24091 vs 0.01414…0.11946，10/10，2.017–6.446",
      "status": "matched",
      "source": "pack/stages/2/public/data/sers_carbonate_bicarbonate.csv"
    },
    {
      "claim": "比值与 ΔpH 相关 a r=+0.96，b（报告比）r=+0.88",
      "reference": "0.96 / 0.88",
      "recomputed": "0.958 / 0.877（b 用重算面积比 0.938）",
      "status": "matched",
      "source": "pack/stages/2/public/data/sers_carbonate_bicarbonate.csv; pack/stages/2/public/data/interfacial_ph.csv"
    },
    {
      "claim": "固定 pH 六级峰高与比值 2405/328=0.136 … 180/4361=24.269",
      "reference": "0.136/0.207/0.651/2.603/9.084/24.269",
      "recomputed": "2405.0@1018.2/327.8@1070.3 … 179.7@1010.6/4361.2@1068.4，比值同",
      "status": "matched",
      "source": "pack/stages/2/public/data/sers_fixed_ph_spectra.csv"
    },
    {
      "claim": "交叉 pH ≈9.05（峰高插值）/≈9.02（比值插值）",
      "reference": "9.05 / 9.02",
      "recomputed": "9.051 / 9.019",
      "status": "matched",
      "source": "pack/stages/2/public/data/sers_fixed_ph_spectra.csv"
    },
    {
      "claim": "XPS 12,630 行，30 块，去重后 17 块，13 块重复，S8≡Fig2、S9≡Fig4b/c+Fig5a",
      "reference": "12,630 / 30 / 17 / 13，S8a-c≡Fig2a-c，S9a≡Fig4b、S9b≡Fig4c、S9c 3 块≡Fig5a",
      "recomputed": "12630 / 30 / 17 / 13，重复对完全一致（sheet 名 FigS8a, 等）",
      "status": "matched",
      "source": "pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv"
    },
    {
      "claim": "Fe/Cu 净面积比 Fig2a 0.397、Fig2b 0.197、Fig2c 0.354、Fig4b 0.256、Fig4c 0.388",
      "reference": "0.397/0.197/0.354/0.256/0.388",
      "recomputed": "0.397/0.197/0.354/0.256/0.388（净面积与峰位全同）",
      "status": "matched",
      "source": "pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv"
    },
    {
      "claim": "Fig2a Fe 峰位 711.5 eV，其余 713.9–714.0 eV",
      "reference": "711.5 / 713.9–714.0",
      "recomputed": "711.454 / 713.94–713.99",
      "status": "matched",
      "source": "pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv"
    },
    {
      "claim": "Fe-only 扫描净面积 Fig5a 453139/242502/325090、S7 393556、S10a/b/c 129599/667526/528948",
      "reference": "453139/242502/325090/393556/129599/667526/528948",
      "recomputed": "453139.5/242502.2/325089.7/393555.8/129599.2/667525.9/528948.0",
      "status": "matched",
      "source": "pack/stages/3/public/data/xps_fe2p_cu2p_scans.csv"
    },
    {
      "claim": "GC Σn(H2)=2.8450e-6 mol，Q=1.2670 C，FE(H2)=43.33%，LOD=6.45e-8，CO 6 行 0.540–1.215 无 moles",
      "reference": "2.845e-6 / 1.267 / 43.33% / 6.45e-8 / 6 行",
      "recomputed": "2.845e-6 / 1.2670 / 43.33%（误作累积则 3.33%）/ 6.45e-8 / 6 行 0.54–1.21484",
      "status": "matched",
      "source": "pack/stages/3/public/data/gc_h2_samples.csv"
    },
    {
      "claim": "LSV 斩波振幅周期 N2 ≈17 mV、CO2 ≈20 mV",
      "reference": "17 mV / 20 mV",
      "recomputed": "极值间距法约 14 mV / 18 mV（方法依赖，量级一致）",
      "status": "unchecked",
      "source": "pack/stages/1/public/data/lsv_purge_co2_n2.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "验证仅覆盖参考答案中列出的数值与去重/相关性结论；XPS 净面积按参考给定窗（Fe 700–705/708–714，Cu 924–929/930–938 eV）实现，未做峰拟合或灵敏度因子校正；斩波周期无标准定义，只能用极值间距粗估；Fig.5a 50 mM 块 Fe 扫描 BE 范围异常延至 930 eV 但未影响 700–714 窗内计算；未核验 pack 之外的 Zenodo 原始 xlsx 或 SHA256 清单（工作区外不可读）；未评估任务提交物，仅评审私有参考答案。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-c714c11ca5c0b358d1fe9f583b26710be4d198ca7e4f4c880a9b2e6e54533d8d`
- 科研协作设计专家：`local-dd885dd25ac6c630e1a5986850d05e7607a7b6a432a51896bbb8d2d8f139d0c0`
- 证据审计专家：`local-ed37c9abc75412d687a4d158a30e556caa5dec7eb393858fef6304828a08d4bc`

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
