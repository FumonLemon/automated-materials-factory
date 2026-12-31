# 题包评审报告：uio66_os_coating_capacity_selectivity / 20261231-2251-uio66_os_coating_capacity_selectivity-r4

- 轮次：r4 · 状态：`error` · 决定：`ERROR`
- Rubric：1.0 · 创建：2026-12-31T22:53:26+08:00 · 完成：2026-12-31T22:53:26+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 评审错误

- evidence_auditor: evidence_auditor failed after 1 attempt(s): hermes exited 1: 0.35–0.90", "reference": "见上", "recomputed": "0.190→0.312、0.367→0.537、0.230→0.400、0.523→0.688；0.549–0.981；0.093–0.217；0.747–1.014、0.865–1.110、0.349–0.903", "status": "matched", "source": "pack/stages/3/public/data/regeneration_cycles.csv"},
      {"claim": "总回收率 12 项与“MeOH-NaCl 总体最优、F4 单体系 MeOH 略优”", "reference": "见参考", "recomputed": "0.661/0.755/0.686、0.760/0.838/0.676、0.819/0.758/0.752、0.833/0.898/0.745；最优溶剂逐材料与参考一致", "status": "matched", "source": "pack/stages/3/public/data/regeneration_recovery.csv"}
    ],
    "scripts": ["audit/verify_reference.py"],
    "limitations": "1) 229 项检查仅覆盖参考答案明确列出的数值/趋势/行数与范围，未重新拟合 Langmuir/Freundlich 模型或重算 Pearson 以外统计量，因此 qmax/R² 只核对与 isotherm_model_params.csv 的转写一致性，不能验证源表拟合本身的质量；2) pack 内无 source_data/（原始 xlsx、zenodo_record.json、SHA256SUMS.txt）与 evidence/architect_datasets.py，无法独立核验 CC-BY-4.0 许可元数据、文件哈希与“数值未改写”的派生声明；3) 未读取论文正文/SI，无法判断“未记录条件”是否在论文中实际存在；4) 脚本按材料+条件键定位行，未核对源表行号/样本 ID 级引用；5) 结果文件 audit/verify_out.txt 为 2026-12-31 运行快照，重跑同样命令可复现。"
  }
}

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | - | pass | 题包的科学问题真实可证伪，三个阶段的数值经抽查与公开 CSV 全部吻合，C0 混杂、模型外推、PXRD 归一化与 N2 数据异常均被正确识别；仅存在 Kd 与等温线换算相差千倍未标注、N2 配对规则与跨文件差异未显式报告等次要问题，不影响结论方向。 |
| 科研协作设计专家 | - | revise | 三阶段递进和证据驱动设计很强、交互可完成且验收总体可查，但参考答案的“最大 qe”口径与阶段 3 任务及 ±2% 验收冲突，需统一后再通过。 |
| 证据审计专家 | - | - |  |

- **总分：None / 100**（三角色等权平均，最低角色 None）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 核心问题（OS 涂层提高平衡容量 / 改变链长选择性 / 改变动力学）是真实且可证伪的，不涉及明显学科错误：4 个竞争假设 (H1–H4) 各自给出了下一批数据的判别预测（11-PFAS 痕量混合、48 h 动力学的时间序列、PFOA 等温线 qe/Kd、N2 与 DVS、PXRD、再生），并且参考答案用数据否定了 H1（母体 UiO-66 在批式、痕量、等温线三处均下降），H3 只能部分成立（羧酸 C4–C9 的 Pearson r 0.881–0.948 说明链长排序未反转），H4 则被判定为证据不足（C0 不一致，而且方向与批式、痕量中的结果相反）。化学命名与身份表也正确（PFBA C4…PFNA C9、PFPA C3 不纳入回归、GenX/ADONA 为醚羧酸、PFOS C8）。把机制表述为相关性解释而不是因果，符合学科规范。 | pack/task.md#L3-L7; pack/stages/1/goal.md#L7; pack/private/reference.md#L7,L40-L44; pack/stages/2/public/data/pfas_identity.csv |
| 量纲、单位与条件 | 25 | 3 | 大部分单位与量纲正确且可以复算：qe（µg/g）与 Ce（µg/L）配合 V=0.025 L、loading（mg）能自洽（例如 UiO-66 loading 1 反推 C0≈129 µg/L，与 loading 6 的 C0≈129 µg/L 一致）；动力学时间单位为 min，浓度单位为 µg/L（PFOA 123.7/273.1/172.2，GenX 70.89/444.9 等与 CSV 完全一致）；N2 比表面积在 77 K 下测量；PXRD 使用 2θ 窗口；回收率与去除率用 0–1 小数表示；N2/DVS 的单位缺失已明示，并且没有写成 m²/g/cm³/g。批式、痕量、动力学的 pH、离子强度、接触时间、搅拌条件均已注明为“未记录”。扣分点：参考答案把 Kd 直接写成 L/kg（7934/5763/4427/11984），但用同一等温线的 qe/Ce 换算只有约 4–8 L/kg（例如 618.9 µg/g ÷ 80.66 µg/L ≈ 7.7 L/kg），二者相差约 10³ 倍，而源表未说明 Kd 的来源；参考答案未标注这一单位或计算方法不一致。另外，等温线与 DVS 的实验温度、脱气条件也没有在局限中列为未记录。 | pack/stages/3/public/data/isotherm_pfoa.csv#L2-L4 (loading 1: 1.95 mg, Ce 80.66 µg/L, qe 618.9 µg/g); pack/stages/3/public/data/isotherm_model_params.csv#kd_L_per_kg; pack/stages/3/public/data/data_contract.md#L7,L27,L33; pack/stages/2/public/data/kinetics_timeseries.csv#initial_conc_ug_L; pack/private/reference.md#L31,L48-L53 |
| 对照与可比性 | 25 | 3 | 对照关系处理总体清楚：pristine 与 OS 的配对由 parent/coating 派生；动力学逐材料、逐 PFAS 报告了 initial_conc_ug_L，并明确指出跨材料 C0 差异（GenX F4 70.89 与 F4-OS 444.9）使得不能直接比较速率；N2 在文件间出现同系列数值不一致（UiO-66 未涂层 15.42 与 17.70），并且 (F)4 文件的 pristine 列与 UiO-66 列完全相同（疑似复制）这两点已经点出；N2 与 DVS 只做相对比较；PXRD 归一化基准差异（PDMS 处理的 F4/NH2/NO2 在 6.5–8° 的最大值为 0.85–0.86）已经说明，因此不宜跨系列比较峰强比；再生部分的首循环偏低与 >1 异常保留并报告；没有做显著性检验。扣分点：没有按验收要求明确写出 N2 的配对规则，也没有报告跨文件配对带来的差异。同一 UiO-66 未涂层在文件内为 15.42，在另一文件为 17.70；OS 系列在 PDMS 文件的另一行中为 13.50，而且与 UiO66-OS-PFOAads 整段数值重复。若按同 source_file 配对，OS 效应应为 −3%（14.91/15.42）还是 −24%（13.50/17.70）并不明确；参考答案只给出 −3%，没有给出备选值，而 PDMS 的百分比实际上混用了两个文件中的 pristine 值。另外，动力学中 0 min 行写的是过滤母液 stock，并不是真正的 t=0 吸附点，这一点未在数值解读中提醒。 | pack/stages/3/public/data/n2_uptake_summary.csv#L2-L5,L12,L33-L38,L51-L55; pack/stages/3/public/data/pxrd_peaks.csv#L26,L28,L30; pack/stages/2/public/data/kinetics_timeseries.csv#L2,L68,L101; pack/acceptance.md#L7; pack/private/reference.md#L33,L35,L50-L53 |
| 数据与结论一致性 | 25 | 4 | 抽查了大量参考答案数值，均与公开 CSV 逐项吻合：批式 8 个材料的 3-PFAS 均值（0.691/0.544/0.321/0.474/0.357/0.579/0.525/0.733）与 OS−pristine 差值（−0.147、+0.153、+0.223、+0.208）；痕量 11-PFAS 均值与恶化项数（UiO-66 −0.247 且 10/11 变差、NO2 +0.028 且 6/11、NH2 +0.131 且 3/11、(F)4 +0.147 且 0/11 变差）；羧酸 C4–C9 Pearson r（手工复算 UiO-66 0.945、F4-OS 0.928）；动力学 3 min、60 min、1440 min、2880 min 与 48 h 的 PFOA/PFOS/GenX 值以及 R²；等温线实测最大 qe（618.9、415.7、360.5、712.6）与线性/非线性 qmax/R²；N2 与 DVS 的最大 uptake 与百分比（−3% 至 −46%、−47% 至 −85%、DVS −7% 至 −37%）；PXRD 三窗口峰保留与归一化异常；再生循环趋势与回收率（0.661/0.755/0.686 等，MeOH-NaCl 总体最优但 F4 的 MeOH 略优）。没有编造 GenX 的拟二级 R²，也没有把模型 qmax 当作实测饱和容量，也没有宣称“OS 普遍提升”或统计显著。扣分点仅为前述 Kd 与等温线换算不一致未被标注，以及阶段 3 任务要求报告的 Ce 范围没有在参考答案中出现；这些不改变定性结论与外推范围。 | pack/stages/1/public/data/batch_removal.csv#L2-L25; pack/stages/2/public/data/trace_removal.csv#L2-L89; pack/stages/3/public/data/isotherm_pfoa.csv#L2-L73; pack/stages/3/public/data/dvs_water_summary.csv#L2-L13; pack/stages/3/public/data/regeneration_cycles.csv#L2-L61; pack/stages/3/public/data/regeneration_recovery.csv#L2-L13; pack/private/reference.md#L9-L36 |

关键问题：
- [minor] Kd 数值（7934/5763/4427/11984 L/kg）与同一份 PFOA 等温线用 qe/Ce 换算出的结果（约 4–8 L/kg）相差约 10³ 倍，且源表未说明 Kd 的来源。参考答案把它当作与等温线一致的热力学量呈现，没有提示这一单位或计算方法不一致。（证据：pack/stages/3/public/data/isotherm_model_params.csv#kd_L_per_kg vs pack/stages/3/public/data/isotherm_pfoa.csv#L2-L4 (qe 618.9 µg/g, Ce 80.66 µg/L → 7.7 L/kg); pack/private/reference.md#L31,L48；建议：在参考答案与 data_contract 中注明 Kd 为源表直接给出、可能与等温线不在同一浓度/单位体系导出（先按 µg/g ÷ mg/L 或另一批痕量实验），列出 qe/Ce 换算值和差异，Kd 只做同源方向比较。）
- [minor] N2 未明确写出配对规则，也未报告跨文件配对的差异：按同 source_file 配对，UiO-66 OS 效应为 −3%（14.91/15.42），跨文件配对则为约 −24%（13.50/17.70）；PDMS 百分比又混用了不同文件的 pristine。此外 PDMS 文件中 'UiO66_OS coated ads' 与 'UiO66-OS-PFOAads' 整段数值重复（疑似复制或标签错误），参考答案未识别。（证据：pack/stages/3/public/data/n2_uptake_summary.csv#L2-L5,L12-L13,L51-L55; pack/acceptance.md#L7（要求说明配对规则并报告跨文件配对差异）；建议：在参考答案中明确按 source_file 配对，同时给出跨文件配对下的百分比区间，并把 'UiO66_OS coated ads' 与 UiO66-OS-PFOAads 的重复列入数据质量清单；相应地调整 OS 孔隙保留的表述为区间而非单点 −3%。）
- [minor] 等温线与 DVS 的温湿度/脱气条件、动力学 0 min 行为 filtered stock（非真实吸附起点），以及阶段 3 任务 1 要求的对应 Ce 与 Ce 范围，均未在参考答案中明示。（证据：pack/stages/3/goal.md#L4（要求对应 ce_ug_L、Ce 范围）; pack/stages/2/public/data/data_contract.md#L31 (t=0 为 filtered stock); pack/stages/3/public/data/data_contract.md#L7,L35-L37；建议：在关键数值段补上各材料 qe_max 对应 Ce 与 Ce 全范围（12–86 µg/L 量级），在局限中补充等温线/DVS 条件未记录，动力学比较只用 t>0 点。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段分别回答不同层次的问题：阶段 1 只判断 8 种材料对 3 种 PFAS 的批式方向与母体依赖，阶段 2 引入 11-PFAS 混合、链长相关和动力学以区分选择性与速率，阶段 3 再用 PFOA 等温线、N2/DVS、PXRD 和再生数据判断容量、孔结构、水竞争与稳定性，并最终落到选材决策。每一步都扩展了证据类型，而不是更换参数后重复同一分析。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新增证据足以改变下一步：阶段 2 的动力学在相同 C0 的 UiO-66-H/H-OS 上显示，PFOA 48 h 终点由 0.829 升至 0.942，而阶段 1 批式为 0.922→0.701、阶段 2 痕量中为 0.922→0.787，方向相反；再加上 C0 差异，这些结果直接迫使研究者修改 H4 并重新审视速率解释。阶段 3 的 DVS/N2 下降、PXRD 峰保留与再生数据又进一步约束“容量/孔口堵塞”解释，使假设逐轮被修正而不是被确认。 | pack/stages/2/goal.md; pack/private/reference.md; pack/stages/3/goal.md; pack/stages/2/public/data/data_contract.md |
| 可交互完成性 | 20 | 4 | 所有交付所需数据都以小型公开 CSV 给出，24、88、132、72、60 行等规模可直接用 Python 标准库读取；均值、差值、Pearson r、R² 汇总、百分比变化和回收率表都能在本地有限轮次内算出，无需外部 API、私有数据或原始 xlsx。任务虽多，但每项都对应明确的文件与输出位置。唯一小摩擦是任务和 data_contract 提到的 evidence/architect_datasets.py 未随题包提供，但验收只要求基于公开 CSV 重生成，因此不阻塞。 | pack/acceptance.md; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 验收条件可检查性 | 20 | 3 | 验收条件总体非常可核查：它列出了必须引用的 CSV、报告与 evidence 结构、具体数值容差、需报告的异常和局限，并直接对应代码和表格。但“4 材料实测最大 qe”没有说明取组均值最大值还是单个重复最大值；阶段 3 任务明确要求先按 loading_level 算组均值，而参考答案用的是单个重复最大值，导致该核心数值产生两个互斥判定标准。 | pack/acceptance.md; pack/stages/3/goal.md; pack/private/reference.md; pack/stages/3/public/data/isotherm_pfoa.csv |
| 题目区分度 | 15 | 4 | 本题不是泛化的“再测一组吸附容量”：关键区分点是 OS 涂层在母体 UiO-66 上出现方向反转，并要求同时用 11-PFAS 链长相关、动力学 C0 混杂、等温线外推、N2 文件间重复/不一致和再生分数 >1 五类证据裁决容量、选择性与动力学，最后给出条件性选材。这样的证据组合和异常处理要求难以通过简单换参数复制。题包未提供同批其他题包清单，无法直接横向比对，但就本包设计的特异性判断区分度充足。 | pack/task.md; pack/private/reference.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |

关键问题：
- [major] 参考答案的阶段 3 最大 qe 取的是单个重复的最大值，而阶段 3 任务要求先按 material 与 loading_level 对 3 个重复求组均值，再报告每个材料的最大 qe。按任务要求，UiO-66 组均值最大约为 602.81、UiO-66-F4 约为 402.01、UiO-66-OS 约为 336.95、UiO-66-F4-OS 约为 688.34 µg/g；参考答案却给 618.89、415.73、360.48、712.63 µg/g。这些差异约为 2.7%–7.0%，均超出验收的 ±2% 容差，因此按题面正确计算的答案会被参考答案判错，或反之。（证据：pack/stages/3/goal.md 第 4 行要求“按 material 与 loading_level 从 3 个重复计算组均值，报告每个材料的实测最大 qe_ug_g”；pack/acceptance.md 第 7 行要求 4 材料实测最大 qe 与 Kd、容差 ±2%；pack/private/reference.md 第 31 行给 UiO-66 618.9、F4 415.7、OS 360.5、F4-OS 712.6；pack/stages/3/public/data/isotherm_pfoa.csv 的 loading_level=1 三行均值分别为 602.81、402.01、336.95、688.34。；建议：统一口径：若坚持阶段 3 任务的组均值要求，将参考答案改为上述组均值最大值并重算相应说明；若实际想要单个重复最大，则修改阶段 3 任务与 acceptance，明确写“单个重复的最大 qe”并说明该值与组均值最大值的差异。同时把 ±2% 容差与选定口径对齐。）
- [minor] 任务和多个 data_contract 把数据派生归因于 evidence/architect_datasets.py，但该脚本并未出现在只读题包中；验收又要求 evidence 内提供只读公开 CSV 的可重现代码入口，容易让 Agent 误以为必须找到或复现一个并不存在的派生脚本。（证据：pack/task.md 第 9 行“派生脚本见 evidence/architect_datasets.py”；pack/stages/1/public/data/data_contract.md 第 3 行“由 evidence/architect_datasets.py 从 xlsx 派生”；pack/provenance.md 第 7 行；题包文件清单中没有该脚本；pack/acceptance.md 第 4 行只要求可基于公开数据重生成。；建议：要么把 architect_datasets.py 随题包提供，要么删除对具体脚本路径的引用，改成“数据由 Zenodo 原始文件派生，公开 CSV 已作为唯一分析输入；请提交读取这些公开 CSV 的可复现代码”。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |

## Blockers

- 无

## 评审会话

- 学科专家：`local-d745ab156d4434efa30b2f28992d48b8f9b438e3cb3b1df48c81d4ea2290bf45`
- 科研协作设计专家：`local-92e16d502f7a4490ca643e97f4122e26d0031890f9898f6ec4d95c03a30461b3`
- 证据审计专家：`None`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
