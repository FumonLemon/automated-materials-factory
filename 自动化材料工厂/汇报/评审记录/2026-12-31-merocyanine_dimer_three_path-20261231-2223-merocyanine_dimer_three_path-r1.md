# 题包评审报告：merocyanine_dimer_three_path / 20261231-2223-merocyanine_dimer_three_path-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2026-12-31T22:25:13+08:00 · 完成：2026-12-31T22:25:13+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | revise | 学科内容扎实、关键数值经公开 CSV 抽查均可复现且热力学自洽，唯一阻断问题是 provenance.md 泄漏阶段 2 审计项答案（313 K 10 倍笔误的位置与修正值），其余为 c0 偏差百分比表述与插值误差归因等次要问题。 |
| 科研协作设计专家 | 100.0 | pass | 三阶段从浓度依赖→温度与标注审计→固定浓度与溶剂交叉检验，层层递进且每步都有能改变结论的新证据（313 K 十倍笔误、高 c0 档 ΔH 崩塌、跨溶剂物种谱不可迁移），验收条件数值化且可逐条核对，作为多轮科研协作任务设计扎实；仅 c0 标定基准措辞与题面泄露发现点两处小问题。 |
| 证据审计专家 | 100.0 | pass | 参考答案的全部关键数值、行数、趋势与异常判定均可由独立标准库脚本从阶段 1–3 公开 CSV 复现，来源/许可明确且局限说明充分；仅有三处非关键叙述数值/措辞偏差（313 K 同档 K 区间、溶剂 RMS 非单调、溶剂套用统一 c0），不影响任何结论。 |

- **总分：97.92 / 100**（三角色等权平均，最低角色 93.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：三条路径（浓度依赖、固定浓度 van't Hoff、溶剂组成）是否给出可比的 K/ΔH，以及二态近似在什么 x/c0 窗口失效。模型公式 ε_app=(1−2x)ε_M+xε_D、K=x/[c0(1−2x)²] 与 x≤0.5 的物理边界均正确，符合质量作用二聚理论；ΔH≈−43 kJ/mol、K(293)≈2×10⁵ M⁻¹ 与 ΔS≈−47 J/(mol·K) 满足 ΔG=−RTlnK≈−29.7 kJ/mol 的热力学自洽（ΔH−TΔS）。负溶剂化显色命名正确（CH₂Cl₂ 比二氧六环极性高，单体峰 570→549 nm 蓝移）。阶段 1 明确要求两个竞争假设（真实高阶聚集/活度非理想性 vs 二态近似在高 x 失效）并给出阶段 2 判别性预测；对 2×10⁻⁵ M 档 ΔH 偏负只作高 x 导致表观漂移的解释而非断言机理，未越界外推。 | pack/private/reference.md#L3-L5; pack/private/reference.md#L12-L33; pack/private/reference.md#L48-L54; pack/stages/1/goal.md#L13; pack/stages/2/goal.md#L15 |
| 量纲、单位与条件 | 25 | 3 | 温标（K，288–333 K）、浓度（M）、ε（M⁻¹cm⁻¹）、K（M⁻¹）、ΔH（kJ/mol）、ΔS（J/(mol·K)）单位完整，且明确标注 K 取 M⁻¹、c°=1 M 的标准态约定（直接影响 ΔS 数值，处理得当）；波长窗口（250–800 nm，0.5 nm，Global Fit 仅 400–650 nm）、拟合窗口 450–600 nm、中间温度需在 T 方向线性插值均已写明。扣分点：(1) 名义浓度比实际低约 20–25% 与自身数据不符——2.52/2.53/2.43×10⁻⁶ 对应名义值低约 20.6%/20.9%/17.7%（实际比名义高 21–27%）；(2) 物种谱 T 方向线性插值被承认为近似，但未评估其对 2×10⁻⁵ M 档 ΔH 偏负（−52 vs −43 kJ/mol）的贡献量级，导致高 x 失效与插值误差无法区分。 | pack/private/reference.md#L52; pack/private/reference.md#L60-L64; pack/private/reference.md#L94; pack/acceptance.md#L24; pack/stages/3/public/data/data_contract.md#L11; pack/stages/3/public/data/data_contract.md#L24; pack/stages/1/public/data/data_contract.md#L14-L29 |
| 对照与可比性 | 25 | 4 | 可比性处理是本包最强项：明确指出 3 个 Data Set 为独立配制（c0 整体差 10–17%）而非重复扫描，并以同温度 K 复现性比较（293 K 三 DS 为 1.96/2.12/2.07×10⁵，差 ≤8%）；高 c0/高 x 点（x≈0.485–0.494、x>0.5）显式判为不可用；333 K DS I c0=1.89×10⁻⁷ 的极小 x 噪声点（x≈0.0016）被单独识别并排除；313 K 异常标注用相邻 c0 序列、同 T 其他 Data Set、复算 K 三路交叉验证判定 10 倍笔误并显式记录；跨溶剂不可比性给出机制（物种谱随溶剂移动 + 固定 c0≈6.2–7.3×10⁻⁴ M 饱和）；温度表无 c0 行则用 293 K 谱比值分别与 DS II 三档匹配标定，并说明恒定 c0 因子只平移 lnK 不改 van't Hoff 斜率。注意 293 K 浓度序列 K 在所谓可靠窗口内仍随 c0 单调微升（1.6→2.85×10⁵），平台并非严格平台，参考给出 1.6–3.3×10⁵ 区间但未单列为对照不确定度来源。 | pack/stages/1/public/data/data_contract.md#L11-L16; pack/private/reference.md#L14-L33; pack/private/reference.md#L38; pack/private/reference.md#L53; pack/private/reference.md#L60-L64; pack/private/reference.md#L78-L81; pack/stages/2/goal.md#L11 |
| 数据与结论一致性 | 25 | 4 | 抽查的参考数值均可由公开 CSV 复现，未发现编造：conc_293K.csv DS I c0=0.000625 的 ε(491.5)=132100.03、ε(570)=13684.54 得比值 9.653，与参考一致；global_fit_293K.csv ε_D(491.5)=137850.22、ε_M(570)=136786.47，峰位强度与参考 1.379×10⁵/1.368×10⁵ 一致；conc_313K.csv DS I 第 3 列实际标注 5.96×10⁻⁴ 且 90414.87/46099.00=1.961，与参考异常比值一致；temp_dep_2e-6M.csv DS I 293.18 K 处 52404.81/89335.77=0.587，与匹配 DS II c0=2.52×10⁻⁶ 一致；solvent_dep_293K.csv DS I f=0 比值 9.732、f=1 比值 0.318，与端点范围及与 293 K 最高浓度 9.65 自洽的论断一致。van't Hoff 斜率 5234 K = −ΔH/R 与 ΔH=−43.5 kJ/mol 自洽；288→333 K 的 K 比 12.2 与 10–12 倍一致。结论边界清晰：2×10⁻⁴ M 档 ΔH（−97…−116 kJ/mol）与溶剂端 K_app（~5×10² M⁻¹）均判失效，未夸大外推；明确 Global Fit 物种谱反推 K 非独立拟合、不能复算论文最终常数/误差、无 ITC 数据。 | pack/stages/1/public/data/conc_293K.csv#L462,L619; pack/stages/1/public/data/global_fit_293K.csv#L161-L162,L319; pack/stages/2/public/data/conc_313K.csv#L2664,L2821; pack/stages/3/public/data/temp_dep_2e-6M.csv#L1563,L1720; pack/stages/3/public/data/solvent_dep_293K.csv#L462,L619,L12573,L12730; pack/private/reference.md#L48-L52; pack/private/reference.md#L65-L74; pack/private/reference.md#L92-L96 |

关键问题：
- [blocker] 答案泄漏：provenance.md 与 task.md 同级且不在 private 目录下，解题方可直接看到阶段 2 必做审计项的答案——具体定位到 Conc.-dep. 313 K Data Set I 第 3 个 c0、判定为 10 倍笔误、并同时给出标注值 5.96×10⁻⁴ 与修正值 5.96×10⁻⁵；而 acceptance 明确要求必须给出交叉验证依据且 10 倍判定必须正确。该发现是阶段 2 的核心评分点，预先披露后无法考察解题方审计推理。（证据：pack/provenance.md#L38；pack/acceptance.md#L16；pack/stages/2/goal.md#L11；pack/stages/2/public/data/conc_313K.csv#L2821；建议：删除 provenance.md 第 38 行的具体定位与修正值，仅保留中性表述'源工作簿存在至少一处 c0 标注与谱形不自洽，数值原样保留，审计由解题方完成'；或将该条移入 pack/private/。）
- [minor] c0 标定偏差的百分比表述与算术不符：名义 c0 比实际低约 20–25%。按所给标定值，名义值实际比标定值低约 20.6%/20.9%/17.7%（等价于实际比名义高约 21–27%），上限 25% 偏大；acceptance.md 沿用。（证据：pack/private/reference.md#L60-L64；pack/acceptance.md#L24；pack/stages/3/public/data/data_contract.md#L11；建议：改为'实际 c0 比名义值高约 20–25%（名义值低约 18–21%）'并同步修正 acceptance.md 第 24 行。）
- [minor] 物种谱 T 方向线性插值误差未定量，因而 2×10⁻⁵ M 档 ΔH 偏负归因于高 x 二态失效的排他性偏强：288–333 K 仅 4 个节点（间隔 20–25 K），中温点全靠插值，插值误差同时进入 x 与 K(T)。（证据：pack/private/reference.md#L65,L73,L94；pack/stages/3/public/data/data_contract.md#L24；pack/stages/2/public/data/global_fit_species.csv；建议：要求用插值 vs 最近节点两种方案对比 2×10⁻⁵ M 档 ΔH，或在局限中明确插值误差与二态失效在本数据上不可区分，并把该替代解释加入可证伪清单。）
- [minor] 摘要与结论的推荐单点 K(293)≈2.0–2.1×10⁵ M⁻¹ 略强于数据：同一 Data Set 内 K 随 c0 由 1.6×10⁵（x=0.028）单调升至 2.85×10⁵（x=0.372），可靠窗口内已有约 1.8 倍跨度。（证据：pack/private/reference.md#L14-L33；pack/acceptance.md#L10-L11,L17,L25；建议：主口径改为'窗口依赖 K(293)=1.6–3.3×10⁵ M⁻¹，x≲0.2 子窗口内 2.0–2.2×10⁵ M⁻¹'，并把该单调漂移单列为不确定度来源，统一 acceptance 容差口径。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段有清晰的论证递进，不是改参数重复同一问题。阶段 1 只做 293 K 浓度依赖，最多只能给表观 K，并明说不能定 ΔH；阶段 2 引入温度维度，把阶段 1 留下的 H1/H2 竞争假设变成 K(T) 与 van't Hoff 的判别，并额外加入标注审计这一独立任务；阶段 3 反过来用固定 c0 温度序列检验阶段 2 的 ΔH 是否稳健，再用溶剂序列检验物种谱能否迁移，最后收束到“哪条路径能报定量”的决策。每一步都是在上一步结论上做检验，而不是并行的三份同类分析。 | pack/stages/1/goal.md 第5条：提出至少两个竞争假设并写出下一阶段判别预测；第13行“不声称已确定 ΔH”; pack/stages/2/goal.md 第5条：提出下一阶段交叉检验预测（固定 c0、x 失效区间、溶剂可迁移性）; pack/stages/3/goal.md 第2、3、4条：三档 c0 档位比对、溶剂序列迁移检验、综合判定; pack/private/reference.md 第83–88行“三路综合判定” |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增数据都能实际改变结论或置信度。阶段 2 的 313 K 数据含一处 10 倍标注错误（conc_313K.csv 中 DS I 的 0.000596 M 谱比值约 1.961，按标注得 K≈9.8e3，比同温度其他 Data Set 低一个数量级），强制研究者交叉验证并显式修正，而不是直接代入；阶段 3 的三档固定 c0 序列给出真正的反转证据——最稀档 ΔH≈−43 kJ/mol 与浓度法一致，但 2e-5 档偏到约 −52 kJ/mol，2e-4 档崩到 −97…−116 kJ/mol，使“van't Hoff 一致”的结论只能在 x 有小窗口内成立，必须改写报告结论；溶剂序列则直接否定“一套物种谱跨溶剂搬用”的原假设（K_app 从 10⁵–10⁷ 降到 ~5e2）。新增资料因此会触发追问、纠偏与假设修改。 | pack/stages/2/public/data/conc_313K.csv：DS I c0=0.000596 标签确实存在，DS II 为 7.39e-05 量级（可交叉验证）; pack/stages/2/public/data/data_contract.md：“源工作簿中的浓度标注并非全部可靠…不得静默改数”; pack/stages/3/public/data/data_contract.md：“表内没有 c0 行…不得把名义值当精确浓度”; pack/private/reference.md 第67–74行、第78–81行 |
| 可交互完成性 | 20 | 4 | 数据和工具都在题包内（10 个 CSV，单个文件 26k–40k 行，共约 30 万行，一条 numpy/pandas 流程即可），不需要外部数据或专有软件。每一步都能在有限轮次内完成：二态分解是闭式最小二乘（K=x/[c0(1−2x)²]，拟合窗口 450–600 nm 已指定），van't Hoff 是 4 点线性回归，溶剂端只需 Pearson r 与端点峰位，中间温度插值方式也已点明是 T 方向线性插值。风险点在于 c0 标定需靠谱比值匹配，以及 stage 3 的 ΔS 受 c0 标定基准（DS I 还是 DS II 相差约 25%）影响；参考文档已说明恒定倍数只平移 lnK、不改变斜率，属可控歧义而非阻塞。 | pack/stages/1/goal.md 第3条：给出 ε_app=(1−2x)ε_M+xε_D、K=x/[c0(1−2x)²] 与 450–600 nm 窗口; pack/stages/3/goal.md 第2条：允许并说明中间 T 线性插值; pack/stages/2/public/data/data_contract.md：四温度物种谱 501 点、列名齐全; pack/private/reference.md 第54、65、74行（插值与名义/标定 c0 的影响） |
| 验收条件可检查性 | 20 | 4 | 验收条件几乎每条都对应可检查的产出形态：报告文件与 evidence 表/代码清单（acceptance 第3行）、数值点与容差（λmax 570.0→491.5 nm、ε491/ε570 0.109→9.653±5%、K 1.96–2.12×10⁵±15%、ΔH −44.1/−43.5/−41.2±2 kJ/mol、r≈−0.833±0.02、RMS 2.3–2.5e4→3.3e4）、必须显式声明的限制（不得编造 ITC/误差/Global Fit 参数、不得把高 c0 K 当常数、不得声称复算论文最终常数），以及必须以叙述形式给出的项（至少两个竞争假设、至少一条可推翻观测、至少两条后续）。这些都能逐条用文本或表格核对。 | pack/acceptance.md 第3–4行（文件、来源、禁止编造清单）; pack/acceptance.md 第8–10、16–19、24–28行（带容差的具体数值）; pack/acceptance.md 第12、21、28行（竞争假设、可推翻观测、后续动作） |
| 题目区分度 | 15 | 4 | 题目围绕一个具体的真实数据集（Zenodo 7799082，部花青二聚三路径），核心不是“换浓度再拟合一次”，而是三条热力学路径互相校验+两处可复现的数据陷阱（其中一处为 313 K 十倍标注错误）+负溶剂化显色导致物种谱不可跨溶剂迁移的机制解释。这类带标注审计、跨溶剂谱迁移失败与窗口判定的组合在物化光谱题里辨识度很高，不是仅改参数的重复题。 | pack/task.md 第3、7–9行（三路径问题与阶段分工）; pack/provenance.md 第38–39行（保留 313 K 笔误与缺失 c0 行作为任务本身）; pack/private/reference.md 第81行（负溶剂化显色导致跨溶剂不可迁移） |

关键问题：
- [minor] 阶段 3 的 c0 标定结论表述过强：验收要求写“名义浓度比 Data Set II 实际 c0 低约 20–25%（2e-6↔2.52e-6）”，但阶段 1 公开说明已指出 DS II/III 整体比 DS I 高 10–17%，名义 2e-6 M 与 DS I 的 1.97e-6 M 几乎相等。谱形比值确实精确匹配 DS II（ratio 0.587），但把 DS II 当作“实际 c0”，会把一个解释选择写成实测结论；若研究者以 DS I 为基准，K(293) 与 ΔS 会有约 25% 偏移，超出验收的 ±15% 容差。（证据：pack/acceptance.md 第24行；pack/stages/1/public/data/data_contract.md 第16行（DS II/III 比 DS I 高约 10–17%）；pack/stages/2/public/data/conc_313K.csv 显示 DS I 用小数写法（0.000611）、DS II/III 用科学计数法，确为三套独立配制；建议：在阶段 3 goal 中显式要求“首选用 293 K 谱比值精确匹配的那个 Data Set 为标定基准，并报告改用另一 Data Set 为基准时的 K/ΔS 偏移范围”，同时把 acceptance 的措辞从“实际 c0”改为“按 DS II 标定得到的 c0”，并注明 K(293) 验收接受 ±25% 双基准范围。）
- [minor] 部分需要“发现”的结论在题面中已被直接告知，整体难度被降低：阶段 1 goal 第1条直接给出“c0 整体相差约 10–17%”与“不是同一样品重复扫描”，第11条又点名“x>0.5 无物理意义”；阶段 2 data_contract 直接提示“标注并非全部可靠”。审计任务的存在感被明示，失去了部分“自己发现异常”的探索性。（证据：pack/stages/1/goal.md 第9、12行；pack/stages/2/public/data/data_contract.md 第13行；建议：把阶段 1 的“相差约 10–17%”改为“自行核对三个 Data Set 的 c0 是否重合、是否为同一样品扫描”；stage 2 data_contract 的审计提示改为中性表述（如“据任务要求逐列核查标注与谱形一致性”），保留验收中的数值判据即可。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立纯标准库脚本从公开 CSV 重算，参考答案的几乎全部关键数值逐位复现：结构 24 谱×1101 点、Global Fit 501 点；293 K M/D 峰 570.0/491.5 nm、ε≈1.368e5/1.379e5；DS I/II/III 端点比值 0.1085→9.653、0.1185→10.502、0.1113→9.825；等吸收点 CV 516.5/517.0/516.5 nm 与 0.01751/0.01866/0.03072；阶段 1 全部 K(c0) 表（如 DS I 1.96e5/2.18e5/2.85e5/4.89e5/2.47e6，x 0.169/0.272/0.372/0.439/0.485，x>0.5 端判无效）；313 K 异常点 x=0.3736、K=9.81e3，按 10 倍笔误修正后 9.81e4；K(T) 表 288/293/313/333 K 的 9 个值全中；van't Hoff 斜率 5310.1/5233.9/4955.1 K、ΔH −44.15/−43.52/−41.20 kJ/mol、ΔS −49.39/−46.68/−39.08 J/(mol·K) 全中；333 K DS I 最低浓度 x=0.00161、K=8595；阶段 3 标定比值 0.5866/2.3401/6.8952 与匹配 c0 2.52e-6/2.53e-5/2.43e-4；三档温度 ΔH −44.68/−43.04/−43.09、−53.28/−51.53/−52.22、−115.48/−96.56/−100.97 kJ/mol 与 K(293) 区间均中；溶剂 36 谱比值 0.3183–10.5018、r=−0.8329、端点 f=0 9.732/9.542/10.502、f=1 峰 549.0/548.5/548.5；跨溶剂套用 x 0.512–0.518→0.144–0.153、RMS 2.3–2.5e4→3.3e4、K_app 2.3e5–3.5e7→4.6–5.1e2 M⁻¹。仅有三处非关键叙述偏差（见 critical_issues）。 | pack/stages/1/public/data/conc_293K.csv; pack/stages/1/public/data/global_fit_293K.csv; pack/stages/2/public/data/conc_313K.csv; pack/stages/2/public/data/global_fit_species.csv; pack/stages/3/public/data/solvent_dep_293K.csv; pack/stages/3/public/data/temp_dep_2e-6M.csv; audit/verify_reference.py; audit/verify_out.txt; audit/verify_reference_extra.py |
| 引用可追溯 | 25 | 4 | 每个关键数值均锚定到具体公开文件、Data Set 与 c0/温度/f 档：阶段 1/2/3 表给出 c0 与逐 DS 数值，异常点定位到 conc_313K.csv DS I 标为 5.96e-4 的列并给出相邻 2.00e-4（3.553）与 1.94e-5（1.020）比值作交叉验证；温度序列标定给出 293 K 附近比值与匹配 DS II 具体 c0；溶剂表按 DS I/II/III × 12 个 f 逐条引用。唯一不可核的是 provenance 提到的 evidence/architect_datasets.py 与 evidence/reference_calc.py 不在只读题包内（其输出数值已用独立脚本复算替代）。 | pack/private/reference.md; pack/provenance.md; pack/stages/2/public/data/data_contract.md; audit/verify_reference.py; audit/verify_out.txt |
| 数据完整性 | 20 | 4 | 行数与谱数逐一核实：conc_*.csv 各 26,424 行/24 谱/1101 点（250–800 nm，0.5 nm），Global Fit 501 行（400–650 nm），温度表各 33,030 行/30 谱（3 DS×10 T×1101），溶剂表 39,636 行/36 谱；全部文件无重复行、无缺测；ε 负值集中在基线区（如 conc_333K 3931/26424 负值，400–650 nm 仅 99 个），与参考“基线区负值”一致；x>0.5 明确判无效，313 K 标注异常显式记录而非静默改数，温度表无 c0 行、中间温度插值近似均如实标注。次要：pack 合同与验收文本称 DS II/III 比 DS I 高约 10–17%，实际 DS II 低浓度端高 24–29%（DS III 9–15%），但参考答案本身未引用该百分比；溶剂跨溶剂套用统一取 6.24e-4 而合同给出 DS I/II/III 分别 6.24/6.30/7.28e-4，参考已标“示意”，对结论无影响（K_app 反比于 c0）。 | pack/stages/1/public/data/conc_293K.csv; pack/stages/2/public/data/conc_313K.csv; pack/stages/3/public/data/solvent_dep_293K.csv; pack/stages/3/public/data/temp_dep_2e-4M.csv; audit/verify_reference_extra.py; audit/verify_integrity2.py |
| 来源与许可 | 15 | 4 | 参考与 provenance 均明确写出：Zenodo record 7799082、数据 DOI 10.5281/zenodo.7799082、论文 DOI 10.1002/chem.202300359、许可 CC-BY-4.0（注明取自 zenodo_record.json 的 metadata.license.id，核对日期 2026-12-31）、工作簿 SHA256（33e7745...）、来源工作簿 9 个工作表全覆盖、未改动数值的派生规则；满足 CC-BY 署名与来源要求。局限：只读题包不含 source_data/（xlsx 与 zenodo_record.json），许可与哈希无法离线再验，仅依赖 provenance 记录。 | pack/provenance.md; pack/private/reference.md; pack/task.md |
| 不确定性与局限 | 10 | 4 | 参考专门列出局限：Global Fit 物种谱是作者产物、仅 400–650 nm、可反推 K 但不是独立拟合、无法验证模型阶数/权重；无 ITC、无重复测量误差、无仪器/光程元数据，不能声称复算论文最终 K/ΔG/ΔS；温度表无 c0 行、只能间接标定（20–25% 偏差）、中间温度需线性插值；高 c0/高 x 二态近似失效；333 K 最低浓度点被明确标为噪声并说明剔除理由；给出可证伪观测（逐溶剂重拟合若给出 ~2e5 M⁻¹ 则否证不可迁移；2e-5 M 序列若 ΔH 与 −43 一致则否证漂移解释）与可执行后续（重复配制、逐溶剂 Global Fit、更低 c0/全波段拟合、ITC 注明本数据无）。 | pack/private/reference.md; pack/acceptance.md; audit/verify_reference.py |

关键问题：
- [minor] 阶段 2 称 313 K DS I 标为 5.96e-4 的谱偏离“同 T 其他 Data Set 同档约 6.5–7.2×10⁴ M⁻¹ 一个数量级”，该区间实际对应 2×10⁻⁶ M 档；同档（DS II 7.39e-5、DS III 6.61e-5）重算为 1.16e5 与 1.11e5 M⁻¹。（证据：audit/verify_reference_extra.py 输出：313K DS II c0=7.39e-05 x=0.3930 K=1.16e+05；DS III c0=6.61e-05 x=0.3856 K=1.11e+05；DS I 标 5.96e-4 K=9.81e+03（对照 pack/stages/2/public/data/conc_313K.csv 与 global_fit_species.csv）；建议：把“同档约 6.5–7.2×10⁴”改为“同档约 1.1–1.2×10⁵ M⁻¹（DS II 7.39e-5、DS III 6.61e-5）”，10 倍判定与结论不变。）
- [minor] 阶段 3 称溶剂序列拟合 RMS “从 f=0 的约 2.3–2.5×10⁴ 单调升到 f=1 的约 3.3×10⁴”，实际 RMS 先下降（DS I 由 24674 降至 f=0.287 的 18002，DS II 至 18353，DS III 至 17473）后在 f≳0.4 再升，并非单调。（证据：audit/verify_out.txt 第 160–196 行逐 f 的 rms 值；源 pack/stages/3/public/data/solvent_dep_293K.csv；建议：改为“RMS 在低 f 端约 1.7–2.5×10⁴，高 f 端升至约 3.3×10⁴（非单调）”，或明确给出首末值而非单调性表述。）
- [minor] 跨溶剂套用阶段统一取 c0=6.24×10⁻⁴ M（仅 DS I 的值），与 data_contract 给出的 DS II 6.30×10⁻⁴、DS III 7.28×10⁻⁴ 不一致；参考已注明“示意”，但 DS III 的 K_app 因此偏高约 17%。（证据：pack/stages/3/public/data/data_contract.md（各 Data Set 约 6.24/6.30/7.28×10⁻⁴ M）；pack/private/reference.md 第 81 行“c0 取 6.24×10⁻⁴ M 示意”；audit/verify_out.txt 跨溶剂部分；建议：按 Data Set 分别取 6.24/6.30/7.28×10⁻⁴ M 或明确标注统一 c0 对 DS III 的影响 <20%、不改变数量级结论。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "conc_293K 24 谱×1101 点，250–800 nm，0.5 nm；global_fit_293K 501 点 400–650 nm",
      "reference": "24×1101；501 点",
      "recomputed": "24 谱×1101 点，250–800，step 0.5；501 行，400–650",
      "status": "matched",
      "source": "pack/stages/1/public/data/conc_293K.csv; pack/stages/1/public/data/global_fit_293K.csv"
    },
    {
      "claim": "293 K M 峰 570.0 nm ε≈1.368e5；D 峰 491.5 nm ε≈1.379e5",
      "reference": "570.0/1.368e5；491.5/1.379e5",
      "recomputed": "570.0/136786；491.5/137850",
      "status": "matched",
      "source": "pack/stages/1/public/data/global_fit_293K.csv"
    },
    {
      "claim": "DS I ε(491.5)/ε(570) 0.109→9.653；DS II 0.119→10.502；DS III 0.111→9.825",
      "reference": "0.109→9.653 / 0.119→10.502 / 0.111→9.825",
      "recomputed": "0.1085→9.653 / 0.1185→10.502 / 0.1113→9.825",
      "status": "matched",
      "source": "pack/stages/1/public/data/conc_293K.csv"
    },
    {
      "claim": "等吸收点 CV：DS I 516.5 nm CV=0.0175；DS II 517.0 CV=0.0187；DS III 516.5 CV=0.0307",
      "reference": "516.5/0.0175；517.0/0.0187；516.5/0.0307",
      "recomputed": "516.5/0.01751；517.0/0.01866；516.5/0.03072",
      "status": "matched",
      "source": "pack/stages/1/public/data/conc_293K.csv"
    },
    {
      "claim": "阶段 1 K(c0) 表（DS I 8 档及 DS II/III 列出的档）",
      "reference": "DS I 1.6e5/1.83e5/1.96e5/2.18e5/2.85e5/4.89e5/2.47e6/nan；DS II 2.12e5/3.32e5/1.65e7/nan；DS III 2.07e5/3.15e5/3.67e6/nan",
      "recomputed": "DS I 1.60e5/1.83e5/1.96e5/2.18e5/2.85e5/4.89e5/2.47e6/nan；DS II 2.12e5/3.32e5/1.65e7/nan；DS III 2.07e5/3.15e5/3.67e6/nan",
      "status": "matched",
      "source": "pack/stages/1/public/data/conc_293K.csv; global_fit_293K.csv"
    },
    {
      "claim": "阶段 2 4 温度×3 DS×8 c0=72 谱；M 峰 569.5→570.0→572.0→573.5；D 491.0→491.5→493.0→494.5",
      "reference": "72 条谱；569.5→573.5 / 491.0→494.5",
      "recomputed": "3 文件各 24 谱=72；M 569.5/570.0/572.0/573.5；D 491.0/491.5/493.0/494.5",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_288K.csv,conc_313K.csv,conc_333K.csv,global_fit_species.csv"
    },
    {
      "claim": "313 K DS I 标 5.96e-4 比值 1.961，按标注 x=0.374 K=9.81e3；修正 5.96e-5 后 K=9.81e4",
      "reference": "1.961；x=0.374；9.81e3 → 9.81e4",
      "recomputed": "ratio=1.961；x=0.3736；K=9.81e3；×10 换算 9.81e4",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_313K.csv; global_fit_species.csv"
    },
    {
      "claim": "313 K 同档其他 DS 约 6.5–7.2×10⁴ M⁻¹",
      "reference": "6.5–7.2×10⁴",
      "recomputed": "DS II 7.39e-5 → 1.16e5；DS III 6.61e-5 → 1.11e5",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/conc_313K.csv; global_fit_species.csv"
    },
    {
      "claim": "K(T) c0≈2e-6：288 2.62/2.77/2.58e5；293 1.96/2.12/2.07e5；313 6.45/6.88/7.15e4；333 2.15/2.39/2.56e4",
      "reference": "同上",
      "recomputed": "2.617/2.769/2.582e5；1.963/2.122/2.067e5；6.446/6.876/7.147e4；2.153/2.391/2.556e4",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_288K.csv,conc_293K.csv,conc_313K.csv,conc_333K.csv"
    },
    {
      "claim": "van't Hoff 斜率 5310/5234/4955 K，ΔH −44.1/−43.5/−41.2 kJ/mol，ΔS −49.4/−46.7/−39.1 J/(mol·K)",
      "reference": "5310/5234/4955；−44.1/−43.5/−41.2；−49.4/−46.7/−39.1",
      "recomputed": "5310.2/5233.9/4955.1；−44.15/−43.52/−41.20；−49.39/−46.68/−39.08",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_288K.csv,conc_293K.csv,conc_313K.csv,conc_333K.csv; global_fit_species.csv"
    },
    {
      "claim": "333 K DS I 最低浓度 x=0.0016、K=8.6e3，偏离 DS II 6.3e4/DS III 7.2e4",
      "reference": "0.0016/8.6e3；6.3e4；7.2e4",
      "recomputed": "0.00161/8595；6.332e4；7.152e4",
      "status": "matched",
      "source": "pack/stages/2/public/data/conc_333K.csv"
    },
    {
      "claim": "阶段 3 温度表 3 档×3 DS×10 T；293 K 比值 0.587/2.340/6.895 匹配 DS II 2.52e-6/2.53e-5/2.43e-4",
      "reference": "0.587/2.340/6.895；2.52/2.53/2.43e-6/e-5/e-4",
      "recomputed": "0.5866/2.3401/6.8952；匹配 DS II 2.52e-6、2.53e-5、0.000243",
      "status": "matched",
      "source": "pack/stages/3/public/data/temp_dep_2e-6M.csv,temp_dep_2e-5M.csv,temp_dep_2e-4M.csv; pack/stages/1/public/data/conc_293K.csv"
    },
    {
      "claim": "温度序列 ΔH：2e-6 −44.7/−43.0/−43.1；2e-5 −53.3/−51.5/−52.2；2e-4 −115.5/−96.6/−101.0 kJ/mol；x 0.05–0.22/0.21–0.41/0.39–0.50；K(293) 2.08–2.15e5/3.28–3.35e5/2.8e6–1.7e7",
      "reference": "同上",
      "recomputed": "−44.68/−43.04/−43.09；−53.28/−51.53/−52.22；−115.48/−96.56/−100.97；x 0.047–0.222/0.211–0.411/0.387–0.504；K(293) 2.08–2.15e5/3.28–3.35e5/2.83e6–1.69e7",
      "status": "matched",
      "source": "pack/stages/3/public/data/temp_dep_*.csv; pack/stages/2/public/data/global_fit_species.csv"
    },
    {
      "claim": "溶剂 36 谱，比值 0.318–10.502，r=−0.833；f=0 比值 9.732/9.542/10.502；f=1 峰 548.5–549.0、比值 0.318–0.335",
      "reference": "0.318–10.502；−0.833；9.732/9.542/10.502；548.5–549.0/0.318–0.335",
      "recomputed": "0.3183–10.5018；−0.8329；9.732/9.542/10.502；549.0/548.5/548.5、0.3183/0.3298/0.3348",
      "status": "matched",
      "source": "pack/stages/3/public/data/solvent_dep_293K.csv"
    },
    {
      "claim": "跨溶剂套用：x 0.51–0.52→0.14–0.15；RMS 2.3–2.5e4→3.3e4；K_app ~2e5–3.5e7→4.6–5.1e2 M⁻¹",
      "reference": "0.51–0.52→0.14–0.15；2.3–2.5e4→3.3e4；2e5–3.5e7→4.6–5.1e2",
      "recomputed": "0.512–0.518→0.144–0.153；24674/23282/24168→33191/33480/32696；f≈0.05–0.095 2.28e5–3.5e7→461/458/506",
      "status": "matched",
      "source": "pack/stages/3/public/data/solvent_dep_293K.csv; pack/stages/1/public/data/global_fit_293K.csv"
    },
    {
      "claim": "RMS 从 f=0 单调升到 f=1",
      "reference": "单调升",
      "recomputed": "非单调：先降至 17473–18353（f≈0.28–0.38）再升至 ~3.3e4",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/solvent_dep_293K.csv"
    },
    {
      "claim": "数据完整性：无重复/缺测；ε 基线区有负值；总行数 26424/501/33030/39636",
      "reference": "各文件行数；基线区负值",
      "recomputed": "行数全中；duplicated_rows=0；missing=0；conc_293K 负值 2741（400–650 nm 内 29）等",
      "status": "matched",
      "source": "pack/stages/*/public/data/*.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_reference_extra.py",
    "audit/verify_integrity2.py"
  ],
  "limitations": "只读题包不含 source_data/（原始 xlsx、zenodo_record.json、SHA256SUMS.txt）与生成器/参考脚本，因此无法离线核验 xlsx 哈希、许可字段与派生过程是否逐格无损，只能确认公开 CSV 的数值与内部一致性；未做在线 DOI/Zenodo 核对。所有拟合采用参考答案声明的同一方法论（450–600 nm 线性最小二乘、线性 T 插值物种谱、lnK–1/T 线性回归、c0 按标定值），因此能验证算术与流程可复现性、不能独立验证该二态模型本身或作者 Global Fit 的权重/阶数；溶剂跨溶剂部分采用统一 c0=6.24e-4（参考已标示意），DS II/III 的 c0 差异未逐 DS 展开。"
}
```

## Blockers

- [domain_expert] 答案泄漏：provenance.md 与 task.md 同级且不在 private 目录下，解题方可直接看到阶段 2 必做审计项的答案——具体定位到 Conc.-dep. 313 K Data Set I 第 3 个 c0、判定为 10 倍笔误、并同时给出标注值 5.96×10⁻⁴ 与修正值 5.96×10⁻⁵；而 acceptance 明确要求必须给出交叉验证依据且 10 倍判定必须正确。该发现是阶段 2 的核心评分点，预先披露后无法考察解题方审计推理。（pack/provenance.md#L38；pack/acceptance.md#L16；pack/stages/2/goal.md#L11；pack/stages/2/public/data/conc_313K.csv#L2821）

## 评审会话

- 学科专家：`local-c3c394b5e040cd40e0903e0d8d6eb2404d44d946023e16a26e5ef8fa17e1d3c9`
- 科研协作设计专家：`local-66a1d6fca927a2f3909604c009dd026b60d6a21b471fd5995a834f57cffa5414`
- 证据审计专家：`local-606bb8af97d71fb731bca09df04eb32a8448ea21021c9fef9c6000af3a31c6c3`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
