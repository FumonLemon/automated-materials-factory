# 题包评审报告：chem2_pepico_zsm5 / 20270101-1735-chem2_pepico_zsm5-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T17:37:22+08:00 · 完成：2027-01-01T17:37:22+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | revise | 题包的核心科学问题、单位体系和主要谱学结论基本成立，但空反应器对照被过度外推为排除热裂解，mq44 低能占比被误称为缺段伪影，需限定这些表述后再通过。 |
| 科研协作设计专家 | 95.0 | pass | 三阶段递进自然，新数据能实质裁决并削弱前阶段结论，交付物小规模可复算，验收条件具体到数值与表格，题目区分度高；仅存在平移约定、窗口定义与少数文档计数等验收表述不够明确的小问题。 |
| 证据审计专家 | 100.0 | pass | 所有关键数值、相关、平移表、窗口积分、峰位与文件审计均能由公开 CSV 用独立脚本复现，只有 4 处不影响结论的末位舍入/次级峰/措辞小瑕疵，来源与许可明确，局限说明诚实完整。 |

- **总分：94.17 / 100**（三角色等权平均，最低角色 87.5）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：在 m/z 106 的 C8H10 候选物中，用价层光电子谱形状区分对/间二甲苯，并把“非二甲苯来源、混合物、邻二甲苯/乙苯”保留为竞争假设。假设与判别预测明确，没有把谱形相似直接等同于纯异构体，符合 PEPICO/光电子谱领域逻辑。 | pack/task.md#阶段 1-3; pack/stages/1/goal.md#要交付的分析 4; pack/private/reference.md#综合（三分类） |
| 量纲、单位与条件 | 25 | 4 | 单位与量纲整体正确且一致：结合能/光子能量用 eV，TOF 用 ns，m/z 为标定映射，强度明确为 a.u. 或计数，空反应器条件给出 Ar:DME=3:1 与 20/350 °C。缺失的催化温度、空速、Si/Al 等条件被明确标注为不可知而非编造；任意单位与绝对产率的边界也写清。 | pack/stages/1/public/data/README.md#CIY_PES_mq106.csv; pack/stages/1/public/data/README.md#TOF_ArDME20.csv / TOF_ArDME350.csv; pack/task.md#第 11 行; pack/stages/3/public/data/README_stage3.md#注意 |
| 对照与可比性 | 25 | 3 | 对照设计的主要可比性处理得当：空反应器用 Ar 39.5–40.7 窗作内标，比较 20 与 350 °C 的同一进料比；参考谱与样品谱只比较形状并检查能量轴平移；放大谱与全谱、合并通道与单 106 均说明了不可直接混算。不足是空反应器条件与未知的实际催化条件并未证明完全匹配，且 mq92 是独立质量选择通道，不能把它的相似谱形直接解释为对 m/z 106 通道的“共有碎片污染”。 | pack/stages/1/goal.md#空反应器对照（Ar 内标）; pack/stages/2/goal.md#可比区间与重采样; pack/stages/3/goal.md#同量异位干扰; pack/private/reference.md#阶段 3 关键数值 2 |
| 数据与结论一致性 | 25 | 3 | 主要数值可被题包原始数据支持：m/z 106 主峰确在 11.2007 eV、强度 73.4804 a.u.；7.3–10.3 eV 与 10.4–12.0 eV 的强度占比、零平移 r 与平移敏感性、合并通道 13–14 eV 额外强带等均有对应数据。结论也大体区分了“形状相似”“仍存活假设”“不可判定”。但存在两处实质性外推：把 20/350 °C 空反应器结果扩大为“排除热裂解/其它热解产物”，以及把 mq44 的 0.059 直接称为缺段伪影；另有列名审计不准确。 | pack/stages/1/public/data/CIY_PES_mq106.csv#第 43 行（11.2007, 73.4804）; pack/private/reference.md#阶段 1 关键数值 2-3; pack/private/reference.md#阶段 3 关键数值 3; pack/stages/3/public/data/CIY_PES_mq44.csv#第 96-133 行 |

关键问题：
- [major] 空反应器对照被过度外推：数据只覆盖 Ar:DME=3:1 下 20 与 350 °C 的 DME/C2/CH3/C8 窗口，不能据此声称“没有其它热解产物”，也不能在催化温度、压力、空速未知时无条件“排除热裂解”。（证据：pack/private/reference.md 第 34 行“没有产生新的 C8（或其它热解产物）……不能归因于热裂解”，第 95 行“排除热裂解”；pack/task.md 第 11 行明确催化条件未知；pack/stages/1/goal.md 第 30 行也提示对照只覆盖 20/350 °C 与一个 Ar:DME 比。；建议：把结论限定为“在空反应器、Ar:DME=3:1、20/350 °C 的已测窗口内未见 C8 增加；不能外推到其它温度/条件或未测量的热解产物”，并明确该对照只能排除所测条件下的 C8 热生成。）
- [major] 把 mq44 的低能占比 0.059 直接定性为“缺段伪影”不准确。该值是在 8.166–17.136 eV 有效区间内算出的；从原始数据看，8.2–10.5 eV 本身没有明显低能峰，缺段主要造成覆盖范围不可比，并不能单独“制造”出 0.059 这一数值。（证据：pack/private/reference.md 第 82-83 行“mq44 0.059（缺段伪影）”；pack/acceptance.md 第 34 行同样表述；pack/stages/3/public/data/CIY_PES_mq44.csv 第 96-133 行显示 8.166–10.5 eV 基本为基线噪声，8.106 eV 以下为空值。；建议：改为“mq44 的 0.059 仅基于 8.166–17.136 eV，因低能端缺测而不能与全区间通道并排比较；其已测低能段确实接近基线，但不能把 0.059 简单归为缺段伪影”。）
- [minor] mq92 与 mq106 的相似谱形只能说明 8.7–9.2 eV 带不是 m/z 106 通道独有、可能反映相似电子结构或共同前驱物；由于符合谱按离子质量选择，mq92 通道不能作为 m/z 106 通道的“共有碎片污染”直接扣减。（证据：pack/private/reference.md 第 68-70 行“存在共有的碎片离子（m/z 92）通道……不能单独排除共有碎片贡献”；pack/stages/3/goal.md 第 24 行要求比较 mq92 与 mq106 的共享峰位。；建议：明确写“mq92 的相似带说明该能量区特征并非 m/z 106 独有，需警惕其它 C8/C7 物种或共同前驱物；但 mq92 是独立质量通道，不是 m/z 106 通道内的污染”，避免把跨通道相似误写为同一通道的碎片贡献。）
- [minor] 阶段 3 的列名审计与 README 不一致：README 把 mq28、mq32、mq18、mq15+16、mq26+27+28 的 x 列写成 el_energy_mqXX，但实际文件均使用通用的 el_energy；参考答案只点出 mq44 的列名异常，遗漏了这些文件的命名差异。（证据：pack/stages/3/public/data/README_stage3.md 第 18-21 行；实际文件 pack/stages/3/public/data/CIY_PES_mq28.csv 第 1 行、CIY_PES_mq32.csv 第 1 行、CIY_PES_mq18.csv 第 1 行、CIY_PES_mq15+16.csv 第 1 行、CIY_PES_mq26+27+28.csv 第 1 行均为 el_energy；pack/private/reference.md 第 83 行仅指出 mq44 的 x 列名为 el_energy。；建议：修正 README_stage3.md 的列名表，并在数据审计中说明多个阶段 3 文件共用 el_energy 列名；mq44 的真正异常是低能端 20 行空值及能量起点，而不是唯一的列名特例。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段各自回答不同层次的问题，而且后一阶段明确承接上一阶段的未决问题：阶段1只要求审数据、做空反应器对照，并提出竞争假设（禁止判断异构体）；阶段2用新增参考谱把“哪种异构体”变成可证伪的谱形相关检验；阶段3检验此前结论的失效风险（105/91 同量异位、跨通道共有带、TOF_ms 三通道），并做三分类综合；三者并非只换参数重复同一计算。阶段2开头直接引用阶段1的量化边界（“71% 的正强度落在参考谱未知的高结合能区”），阶段3开头又引用阶段2的覆盖限制，形成清晰的三阶段衔接。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增资料都能实质性地改变上一步认知，而不只是补充数字。阶段2的参考谱直接裁决阶段1列出的“对二甲苯 vs 间二甲苯/混合物”假设（r 0.909 vs 0.727，±0.10 eV 平移不翻转）；阶段3又加入两条会削弱阶段2的证伪材料：mq92 与 mq106 在 8–10 eV 形状相关 r≈0.851、共享 8.77 eV 峰，迫使把“间二甲苯特征”降级为形状相似；TOF_ms true 通道在 105–107 窗基本无信号，与 CIY 的 m/z 106 信号冲突，只能记为“不可判定”；另有 mq44 缺段、多文件 max=1.00、PEPICO_map 轴未标注等陷阱，要求逐轮纠偏。这些证据既能推翻原假设，也能迫使其降级，符合“新证据能改变下一步”的要求。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/stages/3/public/data/README_stage3.md |
| 可交互完成性 | 20 | 4 | 所有数据都是体积很小的 CSV（76/131/151/167/586/4688/30000 行，两张 30,000 行 TOF 也在可处理范围内），不需要额外仪器数据或外部检索；每个阶段都给出明确的交付清单和可运行的分析路径（插值相关、峰位表、窗口积分、线性标定）。已知不确定性（借用另一文件的 mq 做标定、TOF_ms 无 m/z 列、PEPICO_map 轴未标注）题面都提前说明，并允许用声明的方式处理。阶段3工作量偏大，要求约 12 个通道的峰位表、三通道积分与 map 审计，但用一段脚本即可完成，仍在有限轮次内可交付。 | pack/stages/1/goal.md; pack/stages/3/goal.md; pack/stages/3/public/data/README_stage3.md; pack/stages/2/public/data/README_stage2.md |
| 验收条件可检查性 | 20 | 3 | 验收条件高度可核查并对应具体交付物：逐条给出可复算数值（76 点、11.20 eV 主峰约 73.5 a.u.、29.1%/48.0% 占比、n=49、r=0.909/0.727、平移表最优值、8.88/8.74 双峰 0.14 eV、合并通道 r≈0.992/0.698 与 13.40/13.69/13.98 eV 强带、mq92 r≈0.851、mq44 缺口 20 行、PEPICO_map 52×500、三通道积分与 105–107 窗占比），并要求给出可复现代码、来源许可，禁止编造和泄露私有内容。不足：部分判定数字依赖题面未固定的实现约定——阶段2平移符号约定只以“例如 ref(x+d)”出现，但验收直接写死“最优 @ −0.05 / @ −0.10”，若采用相反约定，正确结果会看起来不符；n=49 未说明边界点按闭区间还是开区间取；阶段3低能占比用 <10.5 eV，而阶段1用 7.3–10.3 eV，且验收未固定阶段1的 C8/Ar 归一变化 −9.8%（goal 要求报告）。这些会带来假阴性扣分。 | pack/acceptance.md; pack/stages/2/goal.md; pack/stages/1/goal.md; pack/stages/3/goal.md; pack/private/reference.md |
| 题目区分度 | 15 | 4 | 任务绑定一个具体公开数据集和一道具体科学难题（m/z 106 C8H10 异构体的符合光电子谱判别），核心难点是参考谱覆盖仅占通道正强度 29.1%、11.20 eV 主峰无参考、同量异位 105/91 污染、跨通道共享带、mq44 缺段与 PEPICO_map 轴未标注等真实数据陷阱，无法通过换参数复制到其他数据集。三阶段结构也与常见“检索—分析—结论”模板不同，最后允许“不可判定”的三分类综合，因此区分度足够。本角色看不到其他题包，仅按题包自身特征判断。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md |

关键问题：
- [minor] 验收条件把若干依赖未声明约定的数值写成固定标准：能量轴平移的符号约定、相关区间端点包含方式（n=49）、阶段1的 C8 归一化变化（−9.8%）未列入验收，阶段3低能占比阈值 <10.5 eV 与阶段1的 7.3–10.3/10.4–12.0 窗口不一致，可能误杀采用其他合理约定的正确解答。（证据：pack/acceptance.md 第23、25、34行；pack/stages/2/goal.md 第21行（仅以“例如 ref(x+d)”提示约定）；pack/stages/1/goal.md 第26–30行（要求报告 C8/Ar 归一化变化）；建议：在 acceptance.md 中显式写明平移约定、区间闭/开、去噪/合并规则以及低能占比的唯一定义（例如“<10.5 eV 且 x≥7.0 eV，按正强度和归一”），并补上 C8/Ar 归一化变化（约 −9.8%）这一验收项；对 r 允许 ±0.01–0.02 容差。）
- [minor] mq44 缺段行数在文档间不一致：provenance 写“低能端 21 行空值”，acceptance 与 reference 写 20 行，实际文件为第133–152行共 20 个空值行（8.106→6.997 eV）。另有“0.059 是缺段伪影”的方向表述不严谨——缺段缺失的是低能区，只会低估而非抬高 <10.5 eV 占比。（证据：pack/provenance.md 第32行；pack/acceptance.md 第34行；pack/stages/3/public/data/CIY_PES_mq44.csv 第132–152行（最低有效 8.16574，其后 20 行空值）；建议：统一为“20 行空值”，并把验收措辞改为“因 7.0–8.1 eV 段缺失，其低能占比与其它通道不可比（该缺失会使占比偏低），不得据此排序”。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立脚本 audit/verify_reference.py 从公开 CSV 复算，阶段 1/2/3 全部关键数值一致：r=0.909/0.727（差 0.182）、平移表 −0.10/0.05/0/+0.05/+0.10 逐格一致（m 0.933/0.940/0.909/0.868/0.800，p 0.772/0.753/0.727/0.678/0.625）、n=49、7.3–10.3 占比 29.1%（0.2914）、10.4–12.0 占比 48.0%（0.4796）、<10.5 eV 0.296、Ar 积分 130810/120696（−7.7%）、DME/C2/CH3/C8 比值与 −2.5%/−2.5%/−5.9%/−9.9%、amp vs full r=0.950、max 比 0.446、合并通道全谱 r=0.6983/8–10 r=0.9924（n=16）、13.40/13.69/13.98 带 69.31/8.17、69.03/12.72、49.23/−0.03、mq92 8–10 r=0.8511、所有低能占比、TOF_ms 三通道积分 0.112/0.413/0.5251、峰位 7269/7259/7269 ns、true 在 26–29 占 45.3%、105–107 占 −0.065%、PEPICO_map 52×500、PEPICO_TOF 586 点。仅两处末位舍入/次级峰差异（C8 写成 −9.8% 实为 −9.87%；mq15+16 第 6 峰写成 15.30(0.5) 实为 14.71(0.8)），不影响任何结论。 | audit/verify_reference.py; pack/stages/1/public/data/CIY_PES_mq106.csv; pack/stages/1/public/data/TOF_ArDME20.csv; pack/stages/2/public/data/CIY_PES_mq106_8-10eV.csv; pack/stages/3/public/data/TOF_ms.csv; pack/stages/3/public/data/CIY_PES_mq106+105+91.csv |
| 引用可追溯 | 25 | 4 | 每条关键数值都对得上具体文件、能量窗或试样条件：Ar 窗 39.5–40.7、DME 44.5–47、C2 26.5–29.5、CH3 14.5–15.5、C8 105–107 与实测积分完全吻合；13.40/13.69/13.98 eV 在 13.4043/13.6899/13.9777 网格点复现；mq92 的 8.77126(20.16)/9.14(13.21) 峰复现；mq44 空值 20 行 x 范围 6.99695–8.10596 与“8.106–6.997”吻合；各通道峰位均能在对应文件找到该 (x,y) 点（仅 m-Xyl/p-Xyl 合并规则差异导致个别肩峰取舍，列出的点本身真实存在）。 | pack/stages/1/public/data/TOF_ArDME20.csv; pack/stages/1/public/data/TOF_ArDME350.csv; pack/stages/2/public/data/PES_ref_mXyl.csv; pack/stages/2/public/data/PES_ref_pXyl.csv; pack/stages/3/public/data/CIY_PES_mq44.csv; pack/stages/3/public/data/CIY_PES_mq92.csv |
| 数据完整性 | 20 | 4 | 行数/范围/缺测/归一逐项核实：mq106 76 点 17.1362→6.99695 步长 0.114–0.156（非均匀）；TOF_ArDME 各 30,000 行、TOF 0–29999、两次读取的 mq 列完全一致（0.0156987→466.54）；参考谱各 167 点 10.4115→7.1113；放大谱 55 点；mq44 原始 151 行含 20 空值→131 有效、最低有效 8.166、x 列名 el_energy；9 个 mq 通道仅 mq44 有缺测，其余 n=有效行数；max=1.0 归一仅 mq78/mq32/mq18/mq15+16/mq26+27+28 成立（mq28 实际 0.173，参考也正确未声称其归一），TOF_ms 4,688 行 1514–24949、PEPICO_electrons 400 点含两行表头、PEPICO_TOF 586 点两行表头、PEPICO_map 52×500（首行标签 2000→21000，步长 38.076），全部与 provenance/README 一致；全文贯注 a.u. 不可作绝对产率。 | pack/provenance.md; pack/stages/3/public/data/README_stage3.md; pack/stages/3/public/data/CIY_PES_mq44.csv; pack/stages/3/public/data/PEPICO_map.csv; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | Zenodo record 15535335（DOI 10.5281/zenodo.15535335）、论文 Babayan et al. 2024 J. Synchrotron Rad. 31（DOI 10.1107/S1600577524004405）、CC-BY-4.0 许可在 task.md、provenance.md、三份 README 与参考答案首段均明确写出；provenance 记录了 21 CSV+README、SHA256 22/22 校验与逐字节副本说明，并显式列出数据包已知缺陷。审计局限：本次不能联网核验 Zenodo 记录与 SHA256 清单本体（source_data 不在只读副本中），只能核对题包内声明的一致性。 | pack/task.md; pack/provenance.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README_stage2.md; pack/stages/3/public/data/README_stage3.md |
| 不确定性与局限 | 10 | 4 | 明确区分“数据确立/竞争假设/不可判定”三类，主动列出缺邻二甲苯与乙苯参考、11.20 eV 主峰占 29.1% 覆盖区外、相关只说明形状相似不能给百分比、mq44 低能占比是缺段伪影、通道间 a.u. 不可比、催化条件缺失；诚实标注 TOF_ms 105–107 无信号与 CIY m/z 106 的存在冲突且“按数据不能解释”，明示 mq 标定系借用 TOF_ArDME20 的假设；硬边界清单与阶段 2 平移敏感性/窗口覆盖限制均有量化。 | pack/private/reference.md; pack/stages/2/goal.md; pack/stages/3/goal.md; audit/verify_reference.py |

关键问题：
- [minor] 参考答案 mq15+16 第 6 峰写作 15.30(0.5)，但公开数据中该文件排第 6 的局部极大值是 14.71 eV (0.797 a.u.)；15.30 eV 值 0.541 确实存在但排序应为第 7。（证据：pack/stages/3/public/data/CIY_PES_mq15+16.csv 中 14.7072→0.797417、15.30→0.541（audit/verify_reference.py 输出）；建议：将 mq15+16 表的第 6 峰改为 14.71(0.8)，或在正文说明峰表按 0.15 eV 合并且列出了哪一子集。）
- [minor] 参考答案阶段 1 称 C8 归一化变化 −9.8%，按公开数据精确复算为 −9.87%（应舍入到 −9.9%）；同段的绝对积分与 Ar 漂移结论不变。（证据：pack/stages/1/public/data/TOF_ArDME20.csv 与 TOF_ArDME350.csv: C8/Ar 0.0121245→0.0109283，相对变化 −9.8658%；建议：改为 −9.9%（或说明为约 −10%）。）
- [minor] 参考答案 p-Xyl 峰表在 0.08 eV 合并规则下漏掉了 9.12 eV (662.0) 局部峰（与 9.16 相距 0.04 eV 被合并是合理解释），同时 m-Xyl 峰表采用局部极大值规则；两项规则叙述与产出不完全自洽，但所列每个 (x,y) 点均真实存在。（证据：pack/stages/2/public/data/PES_ref_pXyl.csv 9.10→628.2、9.12→662.0、9.14→658.9、9.16→669.7；PES_ref_mXyl.csv 8.88→685.1；建议：在阶段 2 明确写“先取局部极大值，再按 0.08 eV 合并取较高者”，使峰表可完全复现。）
- [minor] 两处措辞/遗漏：TOF_ms 标定称“外推 0.0157–466.54”，实际 TOF_ms 范围 1514–24949 完全落在 TOF_ArDME20 的 0–29999 内，属插值而非外推；参考答案只给出 PEPICO_TOF 点数与 max 0.045，未给峰值位置（实测 7274 ns, 0.04514），而验收条件要求提交物报告峰值位置。（证据：audit/verify_reference.py: TOF_ArDME20 TOF 0–29999、TOF_ms 1514–24949；PEPICO_TOF 峰在 TOF=7274 ns；建议：把“外推”改为“插值（仅在标定覆盖的 TOF 范围内有效）”，并补上 PEPICO_TOF 峰值位置 7274 ns。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "CIY_PES_mq106 76 点，17.136→6.997 eV，非均匀步长约 0.135 eV，max 73.48",
      "reference": "76, 17.1362→6.9970, step~0.135, max 73.48",
      "recomputed": "76, 17.1362→6.99695, step 0.1143–0.1561 mean 0.1352, max 73.4804",
      "status": "matched",
      "source": "pack/stages/1/public/data/CIY_PES_mq106.csv"
    },
    {
      "claim": "TOF_ArDME20/350 各 30,000 行，mq 一致 0.0157→466.54",
      "reference": "30000 rows each, mq identical 0.0156987→466.54",
      "recomputed": "30000/30000, identical=True, 0.0156987→466.54",
      "status": "matched",
      "source": "pack/stages/1/public/data/TOF_ArDME20.csv, TOF_ArDME350.csv"
    },
    {
      "claim": "Ar 积分 130,810 / 120,696（−7.7%）",
      "reference": "130810 / 120696 / −7.7%",
      "recomputed": "130810.0 / 120696.0 / −7.72%",
      "status": "matched",
      "source": "pack/stages/1/public/data/TOF_ArDME20.csv, TOF_ArDME350.csv"
    },
    {
      "claim": "DME/C2/CH3/C8 归一化比与 350vs20 变化 0.4663/0.4544(−2.5%)、0.1782/0.1737(−2.5%)、0.0961/0.0905(−5.9%)、0.01212/0.01093(−9.8%)",
      "reference": "−2.5%, −2.5%, −5.9%, −9.8%",
      "recomputed": "−2.51%, −2.51%, −5.86%, −9.87%",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/TOF_ArDME20.csv, TOF_ArDME350.csv"
    },
    {
      "claim": "PEPICO_electrons 两行表头，400 点，7.890–20.796，max 6086 在最后一点；局部峰 12.68(3298)/12.52(3099)",
      "reference": "400, 7.890–20.796, max 6086 @20.796; 12.68(3298), 12.52(3099)",
      "recomputed": "400, 7.8902–20.7959, max 6086 @20.7959; 12.677(3298), 12.516(3099)",
      "status": "matched",
      "source": "pack/stages/1/public/data/PEPICO_electrons.csv"
    },
    {
      "claim": "mq106 前 6 峰 11.20(73.5),10.80(55.4),8.77(55.1),11.47(42.2),9.02(40.5),15.00(26.4)",
      "reference": "同左",
      "recomputed": "11.2007(73.4804),10.8036(55.3762),8.7713(55.1416),11.4683(42.2247),9.0174(40.4985),15.0029(26.4119)",
      "status": "matched",
      "source": "pack/stages/1/public/data/CIY_PES_mq106.csv"
    },
    {
      "claim": "7.3–10.3 eV 占正强度 29.1%；10.4–12.0 占 48.0%；<10.5 占 0.296",
      "reference": "29.1%, 48.0%, 0.296",
      "recomputed": "0.29144, 0.47965, 0.29578",
      "status": "matched",
      "source": "pack/stages/1/public/data/CIY_PES_mq106.csv"
    },
    {
      "claim": "阶段 2 区间 7.3–10.3 eV n=49，零平移 r(m)=0.909, r(p)=0.727",
      "reference": "n=49, 0.909 / 0.727",
      "recomputed": "n=49, 0.9090 / 0.7272",
      "status": "matched",
      "source": "pack/stages/2/public/data/CIY_PES_mq106_8-10eV.csv, PES_ref_mXyl.csv, PES_ref_pXyl.csv"
    },
    {
      "claim": "平移表 d=−0.10/−0.05/0/+0.05/+0.10：p 0.772/0.753/0.727/0.678/0.625，m 0.933/0.940/0.909/0.868/0.800",
      "reference": "同左",
      "recomputed": "完全一致（p 0.772/0.753/0.727/0.678/0.625；m 0.933/0.940/0.909/0.868/0.800）",
      "status": "matched",
      "source": "pack/stages/2/public/data/PES_ref_pXyl.csv, PES_ref_mXyl.csv, CIY_PES_mq106_8-10eV.csv"
    },
    {
      "claim": "峰位表：amp 8.89(24.59),8.77(24.16),9.02(21.23),8.65(20.31),9.14(19.49),9.39(12.88)；m-Xyl 8.60(915.8),8.74(853.7),8.88(685.1),9.02(623.9),9.12(582.9),9.20(455.1)；p-Xyl 8.46(794.2),8.62(628.8),8.74(428.9),8.96(365.2),9.16(669.7),9.38(253.2)",
      "reference": "同左",
      "recomputed": "amp 与 m-Xyl 完全一致；p-Xyl 所列点全部存在，另有一局部极大 9.12(662.0) 被 0.08 eV 合并规则略去",
      "status": "matched",
      "source": "pack/stages/2/public/data/CIY_PES_mq106_8-10eV.csv, PES_ref_mXyl.csv, PES_ref_pXyl.csv"
    },
    {
      "claim": "放大谱 vs 全谱 7.3–10.3 形状 r=0.950；8–10 eV max 55.14 vs 24.59（比值 0.446）",
      "reference": "0.950; 55.14 / 24.59 / 0.446",
      "recomputed": "0.94963; 55.1416 / 24.5933 / 0.44600",
      "status": "matched",
      "source": "pack/stages/1/public/data/CIY_PES_mq106.csv, pack/stages/2/public/data/CIY_PES_mq106_8-10eV.csv"
    },
    {
      "claim": "合并通道 vs 单 106：全谱 r=0.698，8–10 eV r=0.992（n=16）；13.40/13.69/13.98 带 69.31/69.03/49.23 vs 8.17/12.72/−0.03",
      "reference": "0.698; 0.992 n=16; 69.31/8.17, 69.03/12.72, 49.23/−0.03",
      "recomputed": "0.69828; 0.99236 n=16; 13.4043→69.31/8.17, 13.6899→69.03/12.72, 13.9777→49.23/−0.03",
      "status": "matched",
      "source": "pack/stages/3/public/data/CIY_PES_mq106+105+91.csv, pack/stages/1/public/data/CIY_PES_mq106.csv"
    },
    {
      "claim": "mq92 8–10 eV 与 mq106 r=0.851；mq92 峰 11.60(37.1),11.87(29.6),11.20(28.0),8.77(20.2),12.70(18.9),13.69(18.7)，且在 8.77/9.14 有峰",
      "reference": "r=0.851; 峰表同左; 8.77(20.2), 9.14(13.2)",
      "recomputed": "r=0.85110; 峰表一致; 8.77126→20.16, 9.14→13.21",
      "status": "matched",
      "source": "pack/stages/3/public/data/CIY_PES_mq92.csv, pack/stages/1/public/data/CIY_PES_mq106.csv"
    },
    {
      "claim": "各通道低能占比 <10.5 eV：mq42 .483, mq106 .296, mq78 .241, mq120 .218, mq92 .173, merged .144, mq28 .144, mq26+27+28 .101, mq44 .059, mq32 .032, mq15+16 .013, mq18 .013",
      "reference": "同左",
      "recomputed": "0.483, 0.296, 0.241, 0.218, 0.173, 0.1436, 0.144, 0.101, 0.059, 0.032, 0.013, 0.013",
      "status": "matched",
      "source": "pack/stages/3/public/data/*.csv"
    },
    {
      "claim": "mq44 n=131，最低有效 8.166，低能端 20 行空值（8.106–6.997），x 列名 el_energy",
      "reference": "131, 8.166, 20 empties 8.106–6.997, el_energy",
      "recomputed": "raw 151 rows, 20 empty y (x 6.99695–8.10596), 131 valid, min 8.166, xcol el_energy",
      "status": "matched",
      "source": "pack/stages/3/public/data/CIY_PES_mq44.csv"
    },
    {
      "claim": "mq15+16 峰表首 6：13.98(1.0),14.20(0.9),13.40(0.9),14.41(0.9),13.69(0.9),15.30(0.5)",
      "reference": "…,15.30(0.5)",
      "recomputed": "前 5 一致（0.93/0.92/0.89/0.88），第 6 实为 14.71(0.797 即 0.8)，15.30 为 0.541（第 7）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/CIY_PES_mq15+16.csv"
    },
    {
      "claim": "mq32/mq26+27+28/mq18/mq28/mq42/mq44/mq78/mq120 峰表（>20% max, 0.15 eV 合并）",
      "reference": "见 reference.md 阶段 3 节",
      "recomputed": "按局部极大约内 1 位小数全部吻合（mq32 12.35/12.15/11.94/12.77/12.98/11.60；mq42 9.64/10.54/9.39/11.47/12.01/13.69；mq78 11.33/12.01/9.27/14.27/11.74/14.56；mq120 10.94/10.54/15.60/8.65/11.47/11.74；mq44 13.69/13.91/13.33/14.27；mq26+27+28、mq18、mq28 一致）",
      "status": "matched",
      "source": "pack/stages/3/public/data/CIY_PES_mq*.csv"
    },
    {
      "claim": "TOF_ms true/random/electron 积分 0.112/0.413/0.5251；峰 7269/7259/7269 ns；true 26–29 占 45.3%；105–107 ≈ −0.00007（−0.06%）",
      "reference": "0.112, 0.413, 0.5251; 7269, 7259, 7269; 45.3%; −0.00007 / −0.06%",
      "recomputed": "0.1120, 0.4130, 0.5251; 7269, 7259, 7269; 0.4528; sum −7.27e-5 / frac −6.49e-4",
      "status": "matched",
      "source": "pack/stages/3/public/data/TOF_ms.csv, pack/stages/1/public/data/TOF_ArDME20.csv"
    },
    {
      "claim": "PEPICO_map 52 行 × 500 列，轴 2000→21000 步长约 38.08，首行 matrix[][0..499]，其后 50 条谱",
      "reference": "52×500, 2000→21000, step~38.08, 50 spectra",
      "recomputed": "52×500, 2000→21000, step 38.076, labels matrix[][0]..matrix[][499], 50 spectra",
      "status": "matched",
      "source": "pack/stages/3/public/data/PEPICO_map.csv"
    },
    {
      "claim": "PEPICO_TOF 两行表头，586 点，1514–24914 ns，max 0.045",
      "reference": "586, 1514–24914, max 0.045",
      "recomputed": "586, 1514–24914, max 0.045136 @7274 ns",
      "status": "matched",
      "source": "pack/stages/3/public/data/PEPICO_TOF.csv"
    },
    {
      "claim": "来源 Zenodo 15535335、DOI 10.5281/zenodo.15535335、CC-BY-4.0、论文 DOI 10.1107/S1600577524004405、SHA256 22/22",
      "reference": "同左",
      "recomputed": "题包内 task.md/provenance.md/README 声明一致；无法离线核验 Zenodo 本体与哈希清单",
      "status": "unchecked",
      "source": "pack/provenance.md, pack/task.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "只读取只读题包 pack/ 内公开 CSV 与文档；无法联网核对 Zenodo record 15535335 原件、CC-BY-4.0 元数据与 SHA256SUMS（source_data 不在副本中），也无法验证原始分析是否使用未公开数据；峰位表的合并规则（局部极大值 vs 阈值+合并）在参考答案中未明示，本审计按两种约定交叉核对；未检查 x 轴重复点与更高阶统计（如显著性检验），因参考答案本身也未作此类断言。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-d87024f08bd07b51f6d9fa7bffc400dd025f2ea7ec3abc1e83be3bbf586e7e02`
- 科研协作设计专家：`local-6caf633376284111216fb9b385b760dceb7f15cb3407a476d32a278fb5fbc137`
- 证据审计专家：`local-0824ae584d5f512a77e06d6d3b41369009ced398326e880f71723eeeb9a25e93`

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
