# 题包评审报告：stress_paradigms_system_separation / 20270101-1918-stress_paradigms_system_separation-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:20:56+08:00 · 完成：2027-01-01T19:20:56+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 75.0 | revise | 题包数据与多数数值自洽、局限声明充分，但核心范式差异缺少直接检验，若干结论由未显著结果反推，POMS 分量表负值未说明，需修订后再放行。 |
| 科研协作设计专家 | 91.25 | pass | 三阶段递进自然，且每阶段新数据都能推翻或削弱上一轮结论（Math Confusion、CP 皮质醇 t4、AA 对照峰值最大、responder 与对照重合、个体相关弱），验收数值大多可复算；仅有 p≈0.040 被称为“边缘”和“30 次检验”两处措辞与计数小矛盾。 |
| 证据审计专家 | 100.0 | pass | 参考答案的数百个关键数值（行数、均值曲线、峰值 Δ、配对 t/p、恢复期、NB、跨系统相关、responder）均可由公开 CSV 独立复算且一致，来源/许可/局限陈述完整；仅发现 AA Control 基线 18.31→18.30 一处轻微取整错误及两处说明性计数/源文件断言的小瑕疵。 |

- **总分：88.75 / 100**（三角色等权平均，最低角色 75.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 研究问题真实且可证伪：三种范式在 HPA（唾液皮质醇）、自主神经（HR/AA）与主观 POMS 上的系统分离，且明确把机制、HRV、顺序/周期效应列为未检验；但把 Math 的 Confusion 升高直接解释为‘削弱弱反应假设’，未区分认知任务负荷与应激反应，且多个范式间比较没有直接统计检验。 | pack/task.md#研究背景; pack/stages/2/goal.md#4; pack/private/reference.md#阶段2系统分离判定 |
| 量纲、单位与条件 | 25 | 3 | HR（bpm）、RT（ms）、POMS（无量纲）单位清楚；皮质醇/AA 源表头无单位，题包明确禁止编造单位，处理诚实。但 SECPT 水温/时长、TSST 任务细节、时点钟表时间与实验顺序均缺失；POMS Tension/Confusion 存在大量负值，与标准 0–4 原始分不符，数据契约未说明是否为居中分或差值分。 | pack/stages/1/public/data/data_contract.md#cort_long.csv; pack/stages/3/public/data/data_contract.md#aa_long.csv; pack/stages/2/public/data/poms_long.csv#L2,L82; pack/provenance.md#未纳入公开数据的部分及原因 |
| 对照与可比性 | 25 | 3 | 同受试者交叉设计并设同日 Control；基线不平衡逐项报告，并用 Δ 与配对 Control 比较；样本交集（19 人×4 条件）处理正确。但各范式仅分别与 Control 比较，缺少 Trier–CP 或 condition×time 的直接检验；76 个跨系统观测来自 19 人重复测量却按独立样本计算 Pearson p；高基线条件的回归均值风险未讨论。 | pack/private/reference.md#个体层面跨系统相关; pack/stages/2/goal.md#3; pack/stages/1/goal.md#4 |
| 数据与结论一致性 | 25 | 3 | 主要均值与 p 值在公开 CSV 内自洽（基线、Δ、AA、NB、responder 数值相互吻合），并附大量局限。但结论层有外推：Trier HPA 恢复‘更持久’没有 Trier–CP 直接检验；AA 非显著即称‘不能作为标志’；相关弱即称‘单一维度被否定’；POMS p=0.040 被写成边缘；未校正 30+ 次检验仍把多项 p<0.05 列为‘数据支持’。 | pack/private/reference.md#阶段2恢复轨迹; pack/private/reference.md#综合决策; pack/acceptance.md#阶段2; pack/stages/3/public/data/nb_hit_long.csv |

关键问题：
- [major] 核心的范式差异/恢复持久性结论建立在‘一个对比显著、另一个不显著’之上，未做 Trier 与 CP 的直接检验，也无 condition×time 模型；‘TSST HPA 恢复更持久’与‘CP 自主神经为主’的统计支持不足。（证据：pack/private/reference.md#阶段2恢复轨迹（L53-L62）；pack/acceptance.md#阶段2（L19）；pack/stages/2/goal.md#3-4；建议：增加 Trier–CP 配对对比及 condition×time/混合模型；若不做，改为描述性表述并明确未检验范式间差异。）
- [major] 把未显著结果当结论：AA 相对对照均不显著即写‘不能作为标志’，跨系统相关弱即写‘单一应激反应维度被否定’；这与题包自己‘不得把未显著写成无效应’矛盾。（证据：pack/private/reference.md L73,L101,L123-L126；pack/acceptance.md L27,L29；建议：报告效应量与置信区间/等价检验，措辞改为‘本数据未提供支持/证据不足’，避免用‘不能/否定’。）
- [major] POMS 计分未说明：Tension/Confusion 出现 -4 至 -1（poms_long.csv L2、L82；分别有 108/134 个负值），标准 POMS 0–4 分量表不可能为负，提示源数据为居中分、差值分或特殊计分；题包未说明，参考答案还称之为‘原始分数’并比较绝对基线。（证据：pack/stages/2/public/data/poms_long.csv#L2,L82；pack/stages/2/public/data/data_contract.md#poms_long.csv；pack/private/reference.md L56；建议：核对源 POMS 列与计分说明；若为居中/变化分，明确标注并限制为差分解释，避免绝对水平结论。）
- [major] 跨系统相关把 19 人×4 条件的 76 个观测当独立样本，p 值（如 Cort–AA p=0.0014）未考虑个体内聚类；条件内相关 n=19 同样忽略重复测量。（证据：pack/private/reference.md#个体层面跨系统相关（L89-L101）；pack/stages/3/goal.md#3；建议：使用混合效应模型、个体内中心化或置换检验，报告聚类自由度或按人汇总。）
- [minor] 显著性标签不一致：按题包定义 0.05≤p<0.10 才是边缘，Tension t4 p≈0.040 却被称为‘边缘/弱显著’。（证据：pack/private/reference.md L56；pack/acceptance.md L21；pack/stages/1/goal.md#5；建议：改称 p<0.05 显著（注明未校正与多重比较限制），或统一调整边缘阈值说明。）
- [minor] 多重比较计数不一致且不完整：参考称 30=10 指标×3，但阶段 2 只有 9 指标×3=27，AA 在阶段 3；且未计恢复期、NB、相关与 responder 检验，TotalMood 又是其他分量表的线性组合，不宜当独立指标。（证据：pack/private/reference.md L63；pack/stages/2/goal.md#5；pack/stages/3/goal.md#2-4；建议：逐项列出检验族并用 FDR/Bonferroni 或明确为探索性分析；TotalMood 单独标注为派生综合分。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是真实递进：阶段 1 比较 HR 与皮质醇的群体峰值，并要求处理基线与缺失造成的不平衡；阶段 2 新增 POMS，论证重点从“峰值”转到“恢复轨迹”和“系统分离假设的修正”；阶段 3 新增 AA、NB 与个体 Δ 耦合及 responder，从群体均值转到“个体层面是否由同一反应维度驱动”和“规则能否分类”。每阶段新增指标和不同分析问题，并非同一问题换参数。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新证据能具体地纠正上一阶段的判断：阶段 1 确立“TSST 多系统、SECPT 以 HR 为主、MAT 弱反应”后，阶段 2 的 Confusion 在 Math 峰值 p≈0.0058、恢复期仍显著，使“Math 无反应”不能成立；CP 皮质醇 t4 p≈0.041 使“SECPT 恢复期完全不持续”不能成立；阶段 3 中 AA 对照自身峰值最大（+16.60）否定 AA 标志结论，Cort–AA 负相关与条件内 HR–Cort 均不显著否定“单一应激维度”，Trier 与 Control 联合 responder 同为 8/19 否定该规则。每阶段都存在被新数据推翻或削弱的旧结论，从而有理由追问和纠偏。 | pack/acceptance.md; pack/private/reference.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 可交互完成性 | 20 | 4 | 交付物只依赖数据清点、条件-时点均值、逐人峰值 Δ、配对 t 检验和 Pearson 相关，全部可由公开 CSV 加上常规统计库一轮脚本完成；缺失情况和处理方式均已明文规定（Cort 304 行、AA 368 行、RT 有 1 个缺失、NB Sens 差值列需自行构造、共同样本 n=76 与 19 名交集参与者），没有需要外部数据或高级建模的步骤。主要成本是数值量大（约 30+ 组 p 值），但可脚本化且数据量小，轮次内可控。 | pack/acceptance.md; pack/stages/3/public/data/data_contract.md; pack/stages/2/goal.md |
| 验收条件可检查性 | 20 | 3 | 验收基本可逐项核对：报告路径、evidence CSV、可复现代码、行数、基线均值、Δ、p 值、相关 r、responder 比例、需声明的局限与禁止编造内容都有具体标准，且指向固定数据可复算。扣分在两处措辞自相矛盾：阶段 2 规定“明确区分显著（p<0.05）、边缘（0.05≤p<0.10）”，却把 Tension t4 的 p≈0.040 写成“边缘/弱显著”，按验收条件自身阈值应属显著；另“30 次检验”与阶段 2 实际列为 9 项指标×3 对比=27 次再加一组恢复期检验不符。 | pack/acceptance.md; pack/private/reference.md; pack/stages/2/goal.md |
| 题目区分度 | 15 | 3 | 题目有辨识度：四个条件交叉设计、三种范式、7 个 POMS 子维度、3 个 block 的 NB 任务、AA、个体耦合与 responder 阈值判定，且存在 NB 无基线/应激标签、源 log10 列未公开等结构性问题，不是常见的单数据集描述统计题。但核心分析流程（逐人 Δ、与对照配对 t、相关、阈值计数）是通用模板，若同批其他心理生理题包沿用同一套流程，差异可能只剩数据集本身；本评审仅见本包，无法确认同批重复度。 | pack/task.md; pack/stages/1/goal.md; pack/stages/3/goal.md |

关键问题：
- [minor] 验收条件与参考答案对 POMS Tension 恢复期 t4（Trier vs Control 的 Δ 差 +1.67，p≈0.040）的表述不一致：验收条件把 p≈0.040 写作“边缘/弱显著”，但验收条件自身规定 p<0.05 应算显著，参考答案也因此不能明确回答“相对对照是否显著升高”，可能误导科研 Agent 的显著性分类。（证据：pack/acceptance.md 第 21 行；pack/private/reference.md 第 56 行；对比 pack/acceptance.md 第 14 行“明确区分显著（p<0.05）、边缘（0.05≤p<0.10）”；建议：改为“t4 名义上显著（p≈0.040），t3 不显著（p≈0.303），且未做多重校正，故仅弱支持 Trier 主观紧张持续”，并统一要求报告 p<0.05 与 0.05≤p<0.10 两类。）
- [minor] 阶段 2 宣称“本阶段共做约 10 项指标 × 3 个对比 = 30 次检验”，但阶段 1 只有 2 个指标、阶段 2 的 POMS 有 7 个子维度，合计 9 项 × 3 个对比 = 27 次；再加上阶段 2 要求的 HR、Cort、POMS 恢复期检验，实际检验次数明显超过 30 次；参考答案的阶段 2 多重比较清单还列了阶段 3 才公开的“AA Trier 0.073”，时间顺序错位。（证据：pack/stages/2/goal.md 第 18 行；pack/acceptance.md 第 24 行；pack/private/reference.md 第 63 行；建议：改为“阶段 1–2 累计 9 项指标 × 3 对比 = 27 次，再加恢复期检验约 30+ 次”，并把 AA 边缘值移到阶段 3 段。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 用独立 stdlib 脚本从公开 CSV 重算全部关键值：HR/Cort/POMS/AA 的均值曲线、基线、峰值 Δ、配对 t 与 p（N=24/19/23/76）、恢复期 t3/t4/t5 对比、NB hit/RT/dprime 的 t3−t1 对比、6 组跨系统 Pearson 相关及敏感性样本、responder 全部 28 个计数，均与参考答案在四舍五入精度内一致（如 HR Trier Δ 7.125 vs 7.13、vsCtrl 6.6071 p=0.0130；Cort Trier Δ 0.2353 p=0.0051；AA Trier −9.7757 p=0.0729；Cort–AA r=−0.3604 p=0.0014；NB RT CP p=0.0782）。唯一偏差是 AA Control 基线 18.31 vs 重算 18.3048（应 18.30，差 0.005），且该值同见于 acceptance.md，属轻微四舍五入/笔误。 | pack/stages/1/public/data/hr_long.csv; pack/stages/1/public/data/cort_long.csv; pack/stages/2/public/data/poms_long.csv; pack/stages/3/public/data/aa_long.csv; pack/stages/3/public/data/nb_hit_long.csv; pack/stages/3/public/data/nb_rt_long.csv; pack/stages/3/public/data/nb_sens_long.csv; audit/verify_reference.py; audit/verify_output.txt |
| 引用可追溯 | 25 | 4 | 每个关键数字都能定位到具体公开文件与维度：HR/Cort→hr_long.csv/cort_long.csv 的 participant×condition×timepoint 均值与 Δ；POMS→poms_long.csv 的 subscale×condition×timepoint；AA→aa_long.csv；NB→nb_*_long.csv 的 timepoint×block 均值；跨系统相关与 responder→共同 19 人交集（重算交集编号与参考答案完全一致）；缺失格定位（NB RT participant 18/Control/t3/b1）重算确认。引用均以文件名+字段/条件/时点表述，可追溯。 | audit/verify_reference.py; pack/stages/1/public/data/hr_long.csv; pack/stages/3/public/data/nb_rt_long.csv |
| 数据完整性 | 20 | 4 | 行数、参与者集合、缺失格、重复键独立复核全部与 provenance/data_contract 一致：HR 480 行 24 人（缺 3、25）无缺失无重复；Cort 304 行 19 人（缺 5、8、12、19、21）无缺失；POMS 2688 行 24 人×7 维度无重复；AA 368 行 23 人（缺 21，另 3/25 全表缺失）；NB 三表各 864 行、无重复，仅 RT 缺 1 格（18/Control/t3/b1）；公共行数/Cort×AA 交集 19 人与相关分析一致。条件标签 Trier/CP/Math/Control 与源映射说明一致，Δt 定义（基线后最大−时点1，含恢复期）与实现一致。 | pack/provenance.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance.md 与参考答案均明确论文 DOI 10.1371/journal.pone.0113618、Dryad 10.5061/dryad.64313（v1 2015-11-13）、Zenodo 4973029 DOI 10.5281/zenodo.4973029、许可证 CC0-1.0，并给出源文件 SHA-256、记录标题与 isCitedBy 绑定说明；data_contract 与 task.md 重复这些信息，重复使用与再分发依据充分。 | pack/provenance.md; pack/task.md; pack/private/reference.md |
| 不确定性与局限 | 10 | 4 | 参考答案系统区分显著/边缘/不显著（如 CP Cort p=0.074、AA Trier p=0.073、Math TotalMood p=0.057、Math Fatigue p=0.072、CP RT p=0.078 均标边缘），明确指出未做多重比较校正、peak 含恢复期非 ANOVA、样本小单中心、基线不平衡、无实验顺序/钟表时间/性别年龄/昼夜/进食、Cort 与 AA 单位未标注、源 log10 列与 NB 18 个差值列未公开且未编造、HR 非波形不能算 HRV、responder 阈值事后选择、相关≠因果，并列出“仍未被数据检验”的机制与后续验证方向。对“Trier 主观紧张持续”主动降级为仅 t4 弱支持，对 AA 结论明确否定标志用途。 | pack/private/reference.md; pack/task.md |

关键问题：
- [minor] AA 基线值：参考答案（及 acceptance.md）写 Control 基线 18.31，公开数据重算为 18.304783（23 人时点 1 均值），两位小数应为 18.30；同一值也出现在 AA 曲线首点。其余 AA 曲线值（29.16/25.20/22.08）重算一致。（证据：pack/stages/3/public/data/aa_long.csv；audit/verify_reference.py 输出 'AA Control t1: mean=18.304783'；建议：将参考答案与验收条件中的 18.31 改为 18.30（或统一说明取整规则）。）
- [minor] 参考答案称“30 次检验（10 指标 × 3 对比）”，但阶段 2 可用峰值指标为 HR、Cort + 7 个 POMS 共 9 个（×3=27），另恢复期对比与阶段 3 的 AA/NB/相关检验会使其总数超 30；该计数为说明性而非精确检验计数，无法从数据唯一复算。（证据：pack/private/reference.md 第 63 行；audit/verify_output.txt 中各阶段检验清单；建议：改为“本参考答案执行了数十次未校正检验（阶段 1–2 峰值 27 次，另加恢复期与阶段 3 检验）”，避免精确但不可复算的 30 计数。）
- [minor] 源文件特有断言（Cort 尾部空行、NB Sens 18 个全空差值列=432 格、POMS 表头末两列错位、NB 行序不同、10^Lg/raw 中位 0.995–0.999、源文件 SHA-256）无法在题包内验证，因为 source xlsx 不在 pack/ 中；这些内容与 provenance.md/data_contract.md 自洽，但不属可由公开 CSV 重算的范围。（证据：pack/provenance.md 第 26–32 行；pack/stages/3/public/data/data_contract.md 第 30 行；建议：在参考答案中将这类断言明确标注为“依据 provenance 记录、不可由公开 CSV 独立复核”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "HR 480 行=24×4×5，参与者 1–24、26（缺 3、25），无缺失",
      "reference": "480 行/n=24",
      "recomputed": "480 行/n=24/缺 3,25/缺失 0/重复 0",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "Cort 304 行=19×4×4，缺 5、8、12、19、21，无缺失",
      "reference": "304 行/n=19",
      "recomputed": "304 行/n=19/缺 5,8,12,19,21/缺失 0",
      "status": "matched",
      "source": "pack/stages/1/public/data/cort_long.csv"
    },
    {
      "claim": "HR 均值曲线 Trier 76.90, 83.93, 74.88, 72.59, 71.77；CP 75.60, 82.68, 70.26, 69.44, 69.16；Math 73.48, 76.06, 72.66, 73.41, 74.25；Control 79.86, 80.20, 74.19, 73.41, 72.08",
      "reference": "as listed",
      "recomputed": "76.9000,83.9292,74.8796,72.5879,71.7733；75.5954,82.6758,70.2558,69.4400,69.1558；73.4833,76.0625,72.6567,73.4096,74.2508；79.8554,80.2029,74.1875,73.4133,72.0825",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "Cort 均值曲线 Trier 0.222/0.353/0.380/0.352；CP 0.268/0.315/0.343/0.352；Math 0.334/0.268/0.283/0.246；Control 0.250/0.218/0.226/0.219",
      "reference": "as listed",
      "recomputed": "0.2216/0.3532/0.3800/0.3516；0.2679/0.3153/0.3426/0.3516；0.3337/0.2679/0.2826/0.2458；0.2500/0.2179/0.2258/0.2189",
      "status": "matched",
      "source": "pack/stages/1/public/data/cort_long.csv"
    },
    {
      "claim": "HR 基线 Control 79.86 vs Math 73.48，差 6.37",
      "reference": "6.37 bpm",
      "recomputed": "6.3721 bpm",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "Cort 基线 Math 0.334 vs Trier 0.222，差 0.112",
      "reference": "0.112",
      "recomputed": "0.1121",
      "status": "matched",
      "source": "pack/stages/1/public/data/cort_long.csv"
    },
    {
      "claim": "HR 时点 2：Math 76.06 < Control 80.20，但相对基线 Math +2.58 vs Control +0.35",
      "reference": "76.06/80.20/+2.58/+0.35",
      "recomputed": "76.0625/80.2029/+2.5792/+0.3475",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "Cort 时点 2：Math 0.268 > Trier 0.222，但 Δ Math −0.066 vs Trier +0.131",
      "reference": "−0.066/+0.131",
      "recomputed": "−0.0658/+0.1316",
      "status": "matched",
      "source": "pack/stages/1/public/data/cort_long.csv"
    },
    {
      "claim": "HR 峰值 Δ：Trier +7.13, CP +7.13, Math +4.43, Control +0.52",
      "reference": "+7.13/+7.13/+4.43/+0.52",
      "recomputed": "7.1250/7.1258/4.4292/0.5179",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "HR vs Ctrl：Trier +6.61 t=2.69 p=0.0130；CP +6.61 t=4.02 p=0.00054；Math +3.91 t=1.43 p=0.167",
      "reference": "as listed",
      "recomputed": "+6.6071 t=2.693 p=0.0130；+6.6079 t=4.020 p=0.0005；+3.9113 t=1.428 p=0.1668",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "Cort 峰值 Δ：Trier +0.2353, CP +0.1305, Math −0.0163, Control +0.0032",
      "reference": "as listed",
      "recomputed": "0.2353/0.1305/−0.0163/0.0032",
      "status": "matched",
      "source": "pack/stages/1/public/data/cort_long.csv"
    },
    {
      "claim": "Cort vs Ctrl：Trier +0.2321 t=3.19 p=0.0051；CP +0.1274 t=1.90 p=0.0736；Math −0.0195 t=−0.40 p=0.695",
      "reference": "as listed",
      "recomputed": "+0.2321 t=3.185 p=0.0051；+0.1274 t=1.900 p=0.0736；−0.0195 t=−0.398 p=0.6952",
      "status": "matched",
      "source": "pack/stages/1/public/data/cort_long.csv"
    },
    {
      "claim": "POMS 2688 行=24×7×4×4，无缺失无重复",
      "reference": "2688 行",
      "recomputed": "2688 行/n=24/subscale=7/缺失 0/重复 0",
      "status": "matched",
      "source": "pack/stages/2/public/data/poms_long.csv"
    },
    {
      "claim": "POMS 基线：Tension 1.17/1.79/2.17/2.71；Depression 2.04/3.04/2.38/5.33；Vigor 15.33/14.21/12.96/11.17；Fatigue 3.33/3.58/4.75/6.67；Confusion 1.33/1.00/1.13/2.63（Math/Control 精确值 1.125/2.625 半进位）",
      "reference": "as listed",
      "recomputed": "Confusion Math=1.125000 Control=2.625000（半进位即 1.13/2.63，半偶舍入为 1.12/2.62）",
      "status": "matched",
      "source": "pack/stages/2/public/data/poms_long.csv"
    },
    {
      "claim": "Tension peak Δ Trier +6.54 (+3.88 p=0.0036)；CP +2.08 (−0.58 p=0.568)；Math +3.00 (+0.33 p=0.782)；Control +2.67",
      "reference": "as listed",
      "recomputed": "6.5417 (+3.8750 p=0.0036)；2.0833 (−0.5833 p=0.5681)；3.0000 (+0.3333 p=0.7821)；2.6667",
      "status": "matched",
      "source": "pack/stages/2/public/data/poms_long.csv"
    },
    {
      "claim": "Depression/ Anger/ Vigor/ Fatigue/ Confusion/ TotalMood 峰值 Δ 与 p 全部表值",
      "reference": "见参考答案表",
      "recomputed": "Trier 3.0833 p=0.0360；CP 2.4167 p=0.1090；Math 1.5000 p=0.1576；Anger p=0.2105/0.9731/0.6621；Vigor −2.7917 p=0.0287/−0.6250 p=0.5458/−1.7917 p=0.1721；Fatigue +1.5833 p=0.0321/+1.7917 p=0.1232/+1.2917 p=0.0720；Confusion +2.3750 p=0.0027/+1.9583 p=0.0405/+1.7917 p=0.0058；TotalMood +15.2083 p=0.0010/+7.7917 p=0.0839/+7.1250 p=0.0569",
      "status": "matched",
      "source": "pack/stages/2/public/data/poms_long.csv"
    },
    {
      "claim": "POMS 曲线 Tension Trier 1.17, 7.13, 3.79, 4.08；Control 2.71, 3.38, 4.13, 3.96（精确值 7.125/4.125，半进位）",
      "reference": "as listed",
      "recomputed": "1.1667,7.1250,3.7917,4.0833；2.7083,3.3750,4.1250,3.9583",
      "status": "matched",
      "source": "pack/stages/2/public/data/poms_long.csv"
    },
    {
      "claim": "Cort 恢复期 t3：Trier +0.183 p=0.0015；CP +0.099 p=0.153；Math −0.027 p=0.628；t4：+0.161 p=0.0060 / +0.115 p=0.041 / −0.057 p=0.196",
      "reference": "as listed",
      "recomputed": "t3 +0.1826 p=0.0015/+0.0989 p=0.1526/−0.0268 p=0.6277；t4 +0.1611 p=0.0060/+0.1147 p=0.0406/−0.0568 p=0.1961",
      "status": "matched",
      "source": "pack/stages/1/public/data/cort_long.csv"
    },
    {
      "claim": "HR 恢复期 t3/t4/t5 均不显著：Trier p=0.125/0.444/0.315；CP p=0.893/0.923/0.657；Math p=0.195/0.137/0.055",
      "reference": "as listed",
      "recomputed": "0.1254/0.4441/0.3150；0.8925/0.9233/0.6574；0.1949/0.1367/0.0552",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "Tension 恢复：t3 Trier +1.21 p=0.303；t4 +1.67 p=0.040",
      "reference": "as listed",
      "recomputed": "+1.2083 p=0.3030；+1.6667 p=0.0399",
      "status": "matched",
      "source": "pack/stages/2/public/data/poms_long.csv"
    },
    {
      "claim": "Confusion 恢复：t3 Trier +1.50 p=0.056、CP +2.00 p=0.038、Math +1.46 p=0.0031；t4 +1.63 p=0.037、+2.04 p=0.041、+1.54 p=0.0061",
      "reference": "as listed",
      "recomputed": "+1.5000 p=0.0558/+2.0000 p=0.0381/+1.4583 p=0.0031；+1.6250 p=0.0371/+2.0417 p=0.0406/+1.5417 p=0.0061",
      "status": "matched",
      "source": "pack/stages/2/public/data/poms_long.csv"
    },
    {
      "claim": "AA 368 行=23×4×4，缺 21，无缺失",
      "reference": "368 行/23 人/缺 21",
      "recomputed": "368 行/n=23/1..26 中缺 3,21,25（3,25 全表缺）/缺失 0/重复 0",
      "status": "matched",
      "source": "pack/stages/3/public/data/aa_long.csv"
    },
    {
      "claim": "AA 基线 Control 18.31 最低 vs Trier 31.15",
      "reference": "18.31 / 31.15",
      "recomputed": "18.304783 / 31.153913",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/aa_long.csv"
    },
    {
      "claim": "AA 曲线 Trier 31.15,29.64,28.20,26.83；CP 30.46,28.16,28.07,27.63；Math 24.34,33.07,24.88,22.97；Control 18.31,29.16,25.20,22.08",
      "reference": "as listed",
      "recomputed": "31.15,29.64,28.20,26.83；30.46,28.16,28.07,27.63；24.34,33.07,24.88,22.97；18.30,29.16,25.20,22.08",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/aa_long.csv"
    },
    {
      "claim": "AA 峰值 Δ：Trier +6.82, CP +8.49, Math +12.59, Control +16.60；vs Ctrl Trier −9.78 p=0.0729、CP −8.11 p=0.185、Math −4.00 p=0.464",
      "reference": "as listed",
      "recomputed": "6.8226/8.4904/12.5939/16.5983；−9.7757 p=0.0729/−8.1078 p=0.1852/−4.0043 p=0.4644",
      "status": "matched",
      "source": "pack/stages/3/public/data/aa_long.csv"
    },
    {
      "claim": "NB 各 864 行=24×4×3×3；hit/sens 无缺失；RT 缺 1 格（18, Control, t3, b1）",
      "reference": "864 行/缺 1 格",
      "recomputed": "三表各 864 行 n=24 无重复；hit 缺失 0，sens 缺失 0，RT 缺失 1 且为 ('18','Control','3','1')",
      "status": "matched",
      "source": "pack/stages/3/public/data/nb_rt_long.csv"
    },
    {
      "claim": "NB 条件×时点均值（hit/RT/dprime 全部 12 组值）",
      "reference": "见参考答案",
      "recomputed": "hit 0.6453/0.6362/0.6338 等全部一致；RT 766.3535/702.7149/715.0483 等一致；d′ 0.4729/0.4728/0.4692 等一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/nb_hit_long.csv"
    },
    {
      "claim": "NB t3−t1 vs Ctrl：hit p=0.550/0.349/0.289；RT −56.8 p=0.121/−61.3 p=0.078/−23.9 p=0.534；d′ p=0.831/0.312/0.426",
      "reference": "as listed",
      "recomputed": "hit −0.0206 p=0.5499/−0.0271 p=0.3491/−0.0349 p=0.2888；RT −56.8053 p=0.1214/−61.3384 p=0.0782/−23.8922 p=0.5338；d′ −0.0244 p=0.8306/−0.0947 p=0.3116/−0.0892 p=0.4255",
      "status": "matched",
      "source": "pack/stages/3/public/data/nb_rt_long.csv"
    },
    {
      "claim": "交集 19 人编号列表",
      "reference": "1,2,4,6,7,9,10,11,13,14,15,16,17,18,20,22,23,24,26",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "跨系统 Pearson（n=76）：HR–Cort 0.111 p=0.339；HR–AA −0.009 p=0.938；Cort–AA −0.360 p=0.0014；HR–Tension 0.199 p=0.085；Cort–Tension 0.131 p=0.259；AA–Tension −0.047 p=0.685",
      "reference": "as listed",
      "recomputed": "0.1112 p=0.3390；−0.0091 p=0.9375；−0.3604 p=0.0014；0.1986 p=0.0854；0.1311 p=0.2589；−0.0472 p=0.6854",
      "status": "matched",
      "source": "pack/stages/3/public/data/aa_long.csv"
    },
    {
      "claim": "条件内 HR–Cort：Trier r=0.094 p=0.703；CP −0.141 p=0.564；Math −0.012 p=0.963；Control 0.210 p=0.388",
      "reference": "as listed",
      "recomputed": "0.0936 p=0.7031；−0.1413 p=0.5639；−0.0115 p=0.9629；0.2103 p=0.3876",
      "status": "matched",
      "source": "pack/stages/1/public/data/cort_long.csv"
    },
    {
      "claim": "敏感性（非交集）：HR–AA n=92 r=−0.037 p=0.724；HR–Tension n=96 r=0.164 p=0.109；AA–Tension n=92 r=−0.086 p=0.418；其余 n=76",
      "reference": "as listed",
      "recomputed": "n=92 r=−0.0374 p=0.7237；n=96 r=0.1644 p=0.1094；n=92 r=−0.0855 p=0.4177；其余 n=76",
      "status": "matched",
      "source": "pack/stages/3/public/data/aa_long.csv"
    },
    {
      "claim": "Responder 表（4 条件×7 规则，共 28 个计数）",
      "reference": "见参考答案表",
      "recomputed": "Trier 13/10/8, 13/11, 8/6；CP 19/9/5, 12/6, 12/3；Math 13/4/1, 8/2, 5/1；Control 12/6/2, 10/4, 8/2（n=19）全部一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/hr_long.csv"
    },
    {
      "claim": "源 log10 列 10^Lg/raw 中位约 0.995–0.999；Cort 尾部空行；NB Sens 18 个空差值列（432 格）；POMS 表头末两列错位；NB 行序不同；xlsx SHA-256",
      "reference": "provenance 记录",
      "recomputed": "无法重算（pack 内无源 xlsx）",
      "status": "unchecked",
      "source": "pack/provenance.md"
    },
    {
      "claim": "“30 次检验（10 指标 × 3 对比）”计数",
      "reference": "30",
      "recomputed": "阶段 2 峰值检验为 9 指标×3=27；含恢复期与阶段 3 检验后总数远超 30，无可唯一复算的 30",
      "status": "mismatch",
      "source": "pack/private/reference.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "环境无 pandas/scipy，脚本用纯 Python stdlib 重写配对 t、Pearson 与双侧 p（Numerical Recipes betai 不完全 beta 函数），p 值精度经与常见实现对照量级一致但未做交叉验证；源 xlsx 不在题包内，无法复核 provenance 中关于源表结构/空行/空差值列/log10 列/SHA-256 的断言及“未改数值”的派生声明；无法复核 peak Δ 与源列顺序推定的恢复期划分是否与真实时钟对应。四舍五入采用 Python 格式化（半偶舍入），对 1.125/2.625/7.125/4.125 等 .125 边界值会与参考答案的半进位差 0.01，已确认非数据错误；AA Control 基线 18.31 vs 18.3048 为真实 0.005 偏差而非舍入约定差异。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-a3671b465c73c5f8bddd41d9be5c98fe27f9f5e837c822394f8f51cbd4b74484`
- 科研协作设计专家：`local-2ae6a1501c2c090cf48dfb7b9b5dbccd9a3dcbf55ead2ee1bce29d568d778cb6`
- 证据审计专家：`local-39a24df4def50808ad82e7cb1e2df80089877a689410abd29db2ebba51f62530`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2027-01-01 说“开始执行计划”，批准 plan5.0 的 29 条自动化 Roll 题包
- 时间：2027-01-01T22:51:32+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
