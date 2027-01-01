# 题包评审报告：sers_serum_protocol_reliability / 20270101-1744-sers_serum_protocol_reliability-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T17:46:11+08:00 · 完成：2027-01-01T17:46:11+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 81.25 | revise | 题包科学问题真实、数据与主要统计量可复算且已正确处理削顶与日期混淆，但把 p2 在 950–1050 cm⁻¹ 面积占比为 0 的基线截负伪影当作“苯丙氨酸缺失/生化信息不同”的结论，需修正措辞与敏感性对照，另有负值占比与基线/PCA 口径三处小瑕疵。 |
| 科研协作设计专家 | 95.0 | revise | 三阶段递进与新证据纠偏设计扎实、验收可核对、题目区分度高；但 p2 重复性验收依赖未公开的基线插值轴约定，会让正确分析超差，需补充口径或放宽该条容差。 |
| 证据审计专家 | 81.25 | revise | 参考的重复性、跨方案 r、强度统计、削顶特征与两种 PCA 口径数值均可由公开 CSV 精确复算（误差≤0.001），但 raw max 所在波数这一必审计项在公开数据中无对应列/已裁窗，无法复现且与“所有数值可复算”的表述矛盾，需补列或改口径后再通过；另有负值点比例口径与 PCA 得分缩放约定等小问题。 |

- **总分：85.83 / 100**（三角色等权平均，最低角色 81.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 研究问题基于真实公开数据集（Zenodo 11143059 / Gobbato 2024）与真实分析痛点，核心命题（强度 vs 重复性、纯缩放 vs 谱形改变、同一总体指纹能否成立、方案与测量日期混淆）可证伪，H1–H4 相互竞争且给出判别方向与推翻条件，没有编造文献或机制。扣分点：题包把 p2 在 950–1050 cm⁻¹ 的苯丙氨酸区面积占比为 0 描述为“950–1050 缺失”，并据此推断“生化信息/相对波段不同”，这在血清 SERS 学科上不成立——血清中苯丙氨酸必然存在，该区归零来自端点线性基线后截负，属于预处理伪影而非方案化学差异。 | pack/task.md#l3; pack/private/reference.md#L23; pack/stages/2/goal.md#L13; pack/stages/3/goal.md#L11; pack/stages/3/public/data/metadata_stage3.csv |
| 量纲、单位与条件 | 25 | 3 | 波数单位（cm⁻¹）、强度（counts）、日期（ISO）、窗宽（402.2–1799.2 cm⁻¹、705 点、约 2 cm⁻¹ 步长）、分组（3 制备 × 5 重复）、窗内 max 与全范围 raw max 的区分、削顶阈值（≥64,000 counts）均标注清晰，检测器平台值 64,210.7 counts 与 84 像素 ≥64,000 的审计口径正确。扣分点：（1）验收把阶段 1 的负值点数写为“约 2.2%”，但按 metadata_stage1.csv 实算阶段 45 谱为 2,441/92,160≈2.65%，2.2% 是 75 谱合计值（3,335/153,600），口径与阶段 1 文本不符；（2）强制用 705 点索引插值的端点线性基线，并按 ±0.02 容差考核 p2 的 pairwise r，条件依赖非物理约定（按波数插值会把 p2 mean r 从 0.736 拉到约 0.815）。 | pack/acceptance.md#L13; pack/stages/1/public/data/metadata_stage1.csv; pack/stages/1/public/data/data_contract_stage1.md#L22; pack/private/reference.md#L5; pack/stages/2/public/data/metadata_stage2.csv |
| 对照与可比性 | 25 | 4 | 对照与可比性处理到位：同一 sample_id 跨方案匹配谱（用于 p5/p1 比值）、把 pairwise r 拆成同制备/跨制备以区分批次与测量噪声、用同一血清批次与同一制备分块、明确 p3（2022-07-06）、p4（2022-07-05）与 p1/p2/p5（2022-06-13）日期不同导致方案与日期/批次完全混淆、并说明不能完全分离；强度比较同时给全范围与 400–1800 窗内指标，并指出全范围 max 位于 0–240 cm⁻¹ 低波数边缘、p3 为削顶平台，不能作方案评分；PCA 同时给出未中心化与中心化两种口径的差异。无需编造激光功率/AgNP 浓度，局限清单也覆盖了 1 批次 3 制备与重复非生物样本。 | pack/acceptance.md#L14; pack/acceptance.md#L17; pack/acceptance.md#L22; pack/acceptance.md#L27; pack/private/reference.md#L5; pack/private/reference.md#L55; pack/private/reference.md#L62-68 |
| 数据与结论一致性 | 25 | 3 | 主体数值可由公开 CSV 复核并与 evidence/reference_stats.json 一致：raw_max 中位 p5 33,566 > p1 22,778 > p2 14,067；p3 15 谱 raw max 恒为 64,210.7 @206.1 cm⁻¹、pixels_ge_64000 中位 84、窗内 max 中位 50,456；p4 raw max 中位 18,154、窗内 3,618；5×5 平均谱 r（最低 p2–p4 0.161）；p5/p1 raw max 比中位 1.46（0.815–2.306，逐 sample_id 可复算）；重复性排序 p1≈p5 > p3 > p4 > p2 均有数据支撑，未把削顶值当真实优势，也未声称诊断性能。扣分点：p2 的 Phe 区面积占比 0.000（sd=0、min=max=0，15/15 谱）被当作“缺失”这一生化结论，而 spectra_stage1.csv 中 01_01_p2 在 1003.8 cm⁻¹ 仍有明确局部峰（2,466 counts 对邻近 ~2,340），说明该 0 是线性基线截负伪影；reference 仅把线性基线影响称为“绝对峰高、波段占比的少量数值”变化，低估了该处从有峰到 0 的定性改变；此外“p2 重复性损失主要来自制备批次”的表述在 within 仅 0.851（本身已远低于 p1/p5 的 0.995）、且对基线口径敏感的情况下略显武断。 | pack/stages/1/public/data/metadata_stage1.csv; pack/stages/2/public/data/metadata_stage2.csv; pack/stages/3/public/data/metadata_stage3.csv; pack/stages/1/public/data/spectra_stage1.csv; pack/evidence/reference_stats.json; pack/acceptance.md#L35; pack/private/reference.md#L33; pack/private/reference.md#L67 |

关键问题：
- [major] p2 的苯丙氨酸区（950–1050 cm⁻¹）面积占比恒为 0（15/15 谱），被题包与验收解释为“950–1050 缺失”“相对波段/生化信息不同”，但原始数据表明 p2 在该区存在真实峰，归零是端点线性基线后截负的伪影，不是方案化学差异。（证据：pack/acceptance.md#L35（p2 Phe 区中位 0）、pack/stages/3/goal.md#L11（p2 的 950–1050 缺失）、pack/private/reference.md#L33、pack/evidence/reference_stats.json band_area_fractions.2.phe_950_1050（median 0, sd 0, min 0, max 0）；pack/stages/1/public/data/spectra_stage1.csv 行 976–996 显示 01_01_p2 在 1003.8 cm⁻¹ 有局部峰值 2466 counts（相邻 985.4→2299.7、1026.2→2333），而 402.2 cm⁻¹ 处 3804.7、1797.5 处 906.7，端点直线在该索引处高于实测值，故被截为 0。；建议：在验收、对阶段 2/3 的解题要求与参考答案中把 p2 的 0 明确标注为“本预处理（减 min + 端点线性基线 + 截负）下的伪影”，改述为“p2 该区被基线截负归零，不能解读为苯丙氨酸缺失”；同时给出按波数插值基线或 ALS（作者 λ=4, p=0.005）下 p2 的波段占比作为敏感性对照，并据此调整“p2 生化信息不同”的措辞。）
- [minor] 阶段 1 验收把全数据负值点占比写作“约 2.2%”，但该值仅对全部 75 谱成立；阶段 1 的 45 谱实算为约 2.65%，按验收文字核对阶段 1 时会判为不达标。（证据：pack/acceptance.md#L13（“全数据负值点约 2.2%”）、pack/stages/1/public/data/metadata_stage1.csv 的 negative_points 列（45 谱合计 2,441，分母 45×2,048=92,160 → 2.65%；加上 p3 的 1 与 p4 的 893 才为 3,335/153,600≈2.17%）；建议：改为“阶段 1 约 2.6%（全部 75 谱约 2.2%）”，并给 ±0.5 个百分点容差。）
- [minor] 验收对 p2 的 pairwise r 设 ±0.02 容差，但同时要求基线在 705 点索引而非波数上插值；两种约定下 p2 mean r 差 0.08（0.736 vs 约 0.815）、min 差 0.21（0.344 vs 0.551），即结果的通过与否取决于一项非物理约定而不是数据本身。（证据：pack/private/reference.md#L5（“按波数插值会使 p2 的 pairwise mean r 由 0.736 变为约 0.815、min 0.344→0.551，超出验收容差”）、pack/stages/1/public/data/data_contract_stage1.md#L39、pack/acceptance.md#L15；建议：把 p2 的考核改为稳健指标（如“p2 明显低于 0.85，且同制备 > 跨制备，差值 ≥0.1”）或放宽容差，并允许按波数插值的线性基线/ALS 复核。）
- [minor] 以未中心化 PCA（Gram=X Xᵀ）作为主要口径并设 ±3 个百分点容差；未中心化时 PC1 得分被压缩到各方案 0.08–0.14 量级、难以体现批次结构，标准中心化 PCA 才给出按测量日分组的清晰 PC1（51.4%，p3/p4 为负），非标准口径放在主位容易引导解题方做低信息量分析。（证据：pack/acceptance.md#L25、pack/acceptance.md#L34、pack/stages/2/goal.md#L11、pack/private/reference.md#L30、pack/private/reference.md#L55；建议：把标准中心化 PCA 设为主口径并写其容差，未中心化 PCA 作为可选敏感性分析保留。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段各有独立的决策任务，方法沿用同一套预处理流程，属于自然的累计式研究，并非同一问题换方案编号重复。阶段 1 建立强度与重复性（同制备 vs 跨制备）、提出竞争假设并用 p5/p1 比值检验“恒定增益”；阶段 2 新增 p3 后任务重心转成数据质量审计（15 谱 raw max 恒为 64,210.67 @206 cm⁻¹ 的削顶）、波段占比、PCA 与‘方案/日期混淆’，并要求对未知 p4 写下可证伪预测；阶段 3 才做预测检验、5×5 谱形矩阵、p1/p5 缩放判定与面向用途的方案取舍。每一步的结论都要由下一阶段的新方案检验，而非同一指标再算一遍。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 新证据能改变下一步 | 25 | 4 | 每个阶段新增的资料都足以改变上一轮的工作假设或研究路径。阶段 2 的 p3 直接把阶段 1 里“raw max 可作为强度指标”的前提推翻，迫使解题方发现削顶伪影，并重新区分窗内强度与全范围 raw max；同时日期（p3 为 07-06，阶段 1 为 06-13）与方案混淆，使研究者必须把阶段 1 的强度与谱形解释降级为‘不能归因于方案’。阶段 3 的 p4（07-05）确实检验了日期预测：它支持 p4–p3 最相似（0.684）的方向，但波段占比与 p3 明显不同，这意味着‘日期主导’仍不足以单独解释谱形，必须改写而不是确认假设。新增资料是真正能纠偏的证据，不是装饰性的追加样本。 | pack/stages/2/goal.md; pack/stages/2/public/data/data_contract_stage2.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 数据量小（6 个 CSV，最多 75 谱 × 705 点），工具只需 Python/R + 标准统计，交付物（report.md、evidence/ 汇总表、可复现代码）合理，有限轮次内可完成。但存在一个未公开的口径陷阱：验收对 p2 的 pairwise r 要求 0.736（±0.02）、min 0.344（±0.05），而参考自述该数值依赖‘基线在 705 个采样点索引上插值’这一未写入公开题面的约定；若按波数插值，p2 mean r 变为约 0.815、min 约 0.551，超出容差，正确分析也会被判不合格。阶段 1 goal 只说‘端点线性基线并截负’，未指定插值轴。PCA 口径（未中心化 vs 中心化）在验收里已给出替代数值，处理得当；波段占比 ±0.04 也基本吸收梯形积分差异（差 0.027–0.036，临界）。 | pack/private/reference.md; pack/stages/1/goal.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 4 | 验收条件写得很具体、可逐项核对：有明确的数值与容差（中位数、pairwise r 均值/最小、同制备与跨制备 r、跨方案 r 矩阵、PC1 解释率、波段面积占比），有文件名要求（spectra_stage1/2/3.csv、metadata_stage1/2/3.csv、submission/report.md、evidence/ 汇总表与代码），有来源与许可的逐字要求（Zenodo 11143059、DOI、CC-BY-4.0、Gobbato 2024 论文 DOI），有禁止项（不得编造激光功率/AgNP 浓度/临床元数据、不得把削顶平台当作真实信号、不得声称诊断性能），有局限性清单的六项具体要求，还有‘至少一条可推翻结论的观测 + 至少两条后续实验’。内容基本可机械核对。唯一瑕疵是 p2 容差依赖未公开的预处理细节，以及部分波段占比 ±0.04 与参考自述的梯形积分差（0.027–0.036）接近上限。 | pack/acceptance.md; pack/task.md; pack/evidence/reference_stats.json |
| 题目区分度 | 15 | 4 | 题目基于真实 Zenodo 血清 SERS 数据集（75 条 BWTek 谱、5 种制备方案、3 个制备样品），核心议题是‘探测器的削顶伪影如何伪装成方案优势’‘方案与测量日期不可分离导致的归因上限’‘重复性与信号强度不可兼得’，属于具体数据驱动的科学判读与取舍，不是通用统计套题或把方案编号换个参数的重复题。任务明确禁止编造论文里才有的参数，也禁止把重复性好等同于临床价值，这些约束在同类题中少见。 | pack/task.md; pack/provenance.md; pack/private/reference.md |

关键问题：
- [major] 验收对 p2 重复性的数值（mean r≈0.736，容差 ±0.02；min≈0.344，容差 ±0.05）依赖一个未写入公开题面的预处理约定：线性基线必须在 705 个采样点的索引上插值，而不是按波数插值。按波数插值会使 p2 mean r 变为约 0.815、min 约 0.551，落在容差之外，导致方法正确、结论正确的解题方被判不通过。（证据：pack/private/reference.md（“关键约定…(i) 线性基线在 705 个采样点索引上插值…按波数插值会使 p2 的 pairwise mean r 由 0.736 变为约 0.815、min 0.344→0.551，超出验收容差”）；pack/stages/1/goal.md（仅建议“端点线性基线并截负”，未指定插值轴）；pack/acceptance.md（阶段 1 重复性容差 ±0.02 / ±0.05）；建议：在阶段 1 goal 与 acceptance 中明确写出基线插值轴（在采样点索引上线性插值，等价于按点等距），或将 p2 的验收改为同时接受两种口径（例如 mean r ∈ [0.70, 0.84]、min r ≤ 0.60），并保留‘p2 重复性最差、损失主要来自跨制备’这一定性判定。）
- [minor] 波段面积占比的 ±0.04 绝对容差与参考自述的梯形积分差异（0.027–0.036）非常接近，若解题方同时采用 ALS 基线与梯形积分，个别占比（p2 低波数 0.448、p5 酰胺 I 0.301）可能贴近或越过容差边界。（证据：pack/private/reference.md（“(ii) 旁段‘面积占比’=按点等权求和，不做梯形积分；梯形积分可差 0.027–0.036”；作者脚本用 ALS λ=4/p=0.005）；pack/acceptance.md（阶段 2/3 波段占比“绝对容差 ±0.04”）；建议：把容差放宽到 ±0.05，或将判定重点放在方案间相对关系（p3 Phe 区 ≫ p1/p5、p4 CH₂ 区最高、p2 低波数区最高、p2 Phe 区≈0、p1/p5 酰胺 I 差异），少数值容差只作参考。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 用独立脚本（纯标准库，自写预处理/皮尔逊/幂迭代 PCA）从公开 CSV 重算：各方案 pairwise r 均值与最小值（p1 0.9913/0.9790、p2 0.7358/0.3435、p3 0.9840/0.8986、p4 0.9074/0.7218、p5 0.9913/0.9787）、同制备与跨制备分解（p2 0.8507/0.6898、p4 0.9565/0.8877）以及 10 个跨方案平均谱 r（0.8976/0.6952/0.6602/0.4336/0.2702/0.1609/0.5773/0.6836/0.5754/0.5718）、p5/p1 raw max 比（中位 1.464、0.815–2.306、均值 1.507）、raw max 与窗内 max 中位数、p3 削顶特征（15 谱恒为 64210.7、pixels_ge_64000 中位 84 范围 81–88）、未中心化 PC1 解释率（60 谱 76.48%、75 谱 74.69%）与各方案 PC1 均值（以单位范数特征向量计 p1 0.1439/p2 0.0983/p3 0.1259/p5 0.1403；75 谱 0.1262/0.0816/0.1205/0.1143/0.1259）、中心化 PCA（50.35%/51.41%，均值 0.0528/0.1765/−0.1128/−0.1347/0.0182）均与参考答案逐位吻合。唯一无法复现的是全范围 raw max 所在波数（见 critical_issues）。 | audit/verify_reference.py; audit/verify_output.txt; pack/stages/1/public/data/spectra_stage1.csv; pack/stages/2/public/data/metadata_stage2.csv; pack/stages/3/public/data/metadata_stage3.csv |
| 引用可追溯 | 25 | 3 | 所有 r 值、重复性、波段占比、PCA、强度统计均可定位到具体 CSV 文件、protocol 列与 sample_id/replicate；削顶证据（raw_max_counts 恒等、pixels_ge_64000、窗内 max）可由 metadata_stage2.csv 逐行核对。但参考答案称“所有数值可由阶段 1–3 公开 CSV 复算”不成立：全范围 raw max 位置（p3 206.1 cm⁻¹、p1 95.8–239.3、p5 98.2–103.0、p2 0.6、p4 95.8–244.0）在 metadata CSV 中并无对应列，公开谱又裁到 400–1800，只能追溯到 pack/evidence/reference_stats.json 或原始 txt，公开数据不可追溯。 | pack/stages/1/public/data/metadata_stage1.csv; pack/stages/2/public/data/metadata_stage2.csv; audit/verify_output.txt |
| 数据完整性 | 20 | 3 | 行数与 derived_manifest 一致（31725/45、10575/15、10575/15），无重复 (spectrum_file, wavenumber) 行、无 NaN、每谱恒 705 点 402.2–1799.2 cm⁻¹；sample_id 01–15 按 01–05/06–10/11–15 分 3 制备块、replicate 1–5 循环的映射与契约和实际数据一致；日期与方案对应正确（p1/p2/p5 06-13、p4 07-05、p3 07-06）。两处瑕疵：(1) 参考答案阶段 1 段落与 data_contract_stage1 称“负值点约 2.2%”，但阶段 1 的 45 谱实测 2441/92160 = 2.65%（2.17% 是全 75 谱的值，provenance 的“全数据 2.2%”自洽）；(2) metadata 缺少 raw_max 所在波数列，而 stage2 goal 明确要求审计“最大值所在波数/位置是否一致”，公开数据无法支撑该必做子任务。 | pack/provenance.md; pack/stages/2/goal.md; pack/stages/1/public/data/data_contract_stage1.md; audit/verify_output.txt |
| 来源与许可 | 15 | 4 | provenance.md 写明 Zenodo record 11143059、数据 DOI 10.5281/zenodo.11143059、记录页 URL、CC-BY-4.0 且给出判定字段（metadata.license.id = cc-by-4.0，2027-01-01 核对）、发布日、文件清单与 SHA-256、论文 DOI 10.1016/j.saa.2024.124390、related_identifiers 绑定关系、作者一致性；派生操作逐文件列明（列来源、裁窗、未平滑未改值、6 位有效数字），并列出未公开列及原因。局限：source_data 不在题包内，哈希无法独立复验（本审计仅核对自述一致性）。 | pack/provenance.md; pack/task.md |
| 不确定性与局限 | 10 | 4 | 明确区分数据事实与机制推测；主动指出 3 制备样品/1 血清批次、重复为同制备测量而非独立生物样本、方案参数不在数据内、日期与方案混淆不可分离、线性基线 vs 作者 ALS 的差异及对 p2 数值的影响、仪器增益依赖、不能推出诊断性能；给出每条假设的推翻条件与后续验证清单，并主动说明 PCA 中心化/未中心化两种口径及其相反结论，未把削顶值当真实信号。 | pack/private/reference.md; pack/acceptance.md |

关键问题：
- [blocker] 参考答案（阶段 1 与阶段 2、阶段 3 段落）给出全范围 raw max 的精确波数位置（p3 恒为 206.1 cm⁻¹；p1 95.8–239.3、p5 98.2–103.0、p2 0.6、p4 95.8–244.0 cm⁻¹），但公开 CSV 中 metadata 仅有 raw_max_counts 而无位置列，spectra 已裁到 400–1800 cm⁻¹，该组关键数值无法从公开数据复现；且 stage2 goal 明确要求解题方审计“最大值所在波数、位置是否一致”，属于公开数据无法完成的必做子任务。参考答案同时声称“所有数值可由阶段 1–3 公开 CSV 复算”，与实际不符。（证据：pack/stages/2/goal.md 第 9 行要求审计最大值所在波数；pack/stages/2/public/data/metadata_stage2.csv 表头无波数列（spectrum_file,sample_id,replicate,protocol,date,n_pixels,raw_max_counts,raw_min_counts,negative_points,raw_max_counts_400_1800,pixels_ge_64000）；pack/private/reference.md 第 27 行“位置恒为 206.1 cm⁻¹”、第 11 行“…95.8–239.3 cm⁻¹…0.6 cm⁻¹”；audit/verify_reference.py integrity 段打印 meta_cols 证实无位置列。；建议：在三个 metadata CSV 中增加 raw_max_wavenumber_cm1 列（由原始 txt 第 4 列同像素行导出，不改变现有数值），或将 stage2 goal 与参考答案中的“位置/波数”审计项降级为“raw_max 在 400–1800 窗外的推断”（可由 raw_max >> raw_max_counts_400_1800 且像素贴顶证明），并把参考中“所有数值可由公开 CSV 复算”改为“除波数位置外均可复算”。）
- [minor] 负值点比例口径不符：参考答案阶段 1 段落与 data_contract_stage1 称“全数据/约 2.2% 负值点”，但阶段 1 的 45 条谱实测为 2.65%；2.17% 是 75 条谱的合并值，错放在阶段 1 章节。（证据：audit/verify_output.txt：stage1 negative_points 2441/92160 = 2.65%；全 75 谱 3335/153600 = 2.17%。pack/stages/1/public/data/data_contract_stage1.md 第 22 行、pack/private/reference.md 第 11 行。；建议：阶段 1 章节改为 2.6%–2.7%，或明确标注该比例是 75 谱合并值。）
- [minor] 同一 PDA 口径下 PCA 得分量纲未写明：参考答案 PC1 均值（60 谱 0.144/0.098/0.126/0.140）只有在“单位范数特征向量得分”（v，而非按标准 PCA 的 sqrt(λ)·v）下复算得到；按标准 PCA 得分口径复算得 0.975/0.666/0.853/0.951，量级差约 6.8 倍（排序与结论一致）。参考答案只说明了“未中心化”却未说明得分缩放约定。（证据：audit/verify_output.txt：60 谱 uncentered PC1 mean(unit_v)=0.1439/0.0983/0.1259/0.1403 与参考一致；mean(sqrt_lam*v)=0.9748/0.6656/0.8529/0.9505。pack/private/reference.md 第 30、55 行。；建议：在复算约定中加一句“PCA 得分为单位范数特征向量（Gram=X Xᵀ 的特征向量），非 sqrt(λ) 缩放；解释率=λ1/Σλ”。）
- [minor] CH₂（1380–1500）波段占比中位数有 0.002–0.004 的系统性小偏差（p1 参考 0.045 实测 0.047；p3 0.099 vs 0.101；p4 0.160 vs 0.164；p5 0.081 vs 0.083），在验收 ±0.04 容差内且不改变任何排序结论，但说明参考数值的生产脚本与该约定脚本在端点/基线细节上略有不同。（证据：audit/verify_output.txt band area fractions 段；pack/private/reference.md 第 32–35、57 行。；建议：在 reference 中记录 band 计算的精确实现细节，或将四位表中该区数值按公开复算脚本更新。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1 结构 3×15=45 谱、每谱 705 点、无 NaN、日期全 2022-06-13",
      "reference": "45 谱/705 点/无 NaN/2022-06-13",
      "recomputed": "45 谱/705 点/无 NaN/p1,p2,p5 均 2022-06-13",
      "status": "matched",
      "source": "pack/stages/1/public/data/spectra_stage1.csv"
    },
    {
      "claim": "全范围 raw max 中位 p5 33,566 > p1 22,778 > p2 14,067；窗内 max 中位 p5 9,855 > p1 5,542 > p2 3,515",
      "reference": "33566/22778/14067；9855/5542/3515",
      "recomputed": "33566.0/22778.0/14067.3；9855.0/5542.0/3514.7",
      "status": "matched",
      "source": "pack/stages/1/public/data/metadata_stage1.csv"
    },
    {
      "claim": "pairwise r：p1 0.991(0.979)、p5 0.991(0.979)、p2 0.736(0.344)；同/跨制备 0.995/0.990、0.993/0.990、0.851/0.690",
      "reference": "0.991/0.979, 0.991/0.979, 0.736/0.344; 0.995/0.990, 0.993/0.990, 0.851/0.690",
      "recomputed": "0.9913/0.9790, 0.9913/0.9787, 0.7358/0.3435; 0.9947/0.9900, 0.9935/0.9904, 0.8507/0.6898",
      "status": "matched",
      "source": "pack/stages/1/public/data/spectra_stage1.csv"
    },
    {
      "claim": "跨方案平均谱 r：p1–p5 0.898、p1–p2 0.695、p2–p5 0.577",
      "reference": "0.898 / 0.695 / 0.577",
      "recomputed": "0.8976 / 0.6952 / 0.5773",
      "status": "matched",
      "source": "pack/stages/1/public/data/spectra_stage1.csv"
    },
    {
      "claim": "p5/p1 匹配 sample_id raw max 比：中位 1.464、0.815–2.306、均值 1.507",
      "reference": "1.464 / 0.815–2.306 / 1.507",
      "recomputed": "1.464 / 0.815–2.306 / 1.507",
      "status": "matched",
      "source": "pack/stages/1/public/data/metadata_stage1.csv"
    },
    {
      "claim": "p3 全范围 raw_max 15 谱恒为 64,210.67；pixels_ge_64000 中位 84；窗内 max 中位 50,456（41,726–54,572）",
      "reference": "64210.67 恒定 / 84 / 50456 (41726–54572)",
      "recomputed": "64210.7 恒定(min=max) / 中位 84（81–88） / 50456.0（41726.0–54571.7）",
      "status": "matched",
      "source": "pack/stages/2/public/data/metadata_stage2.csv"
    },
    {
      "claim": "p3 重复性 0.984(0.899)、同 0.991(0.957)、跨 0.981(0.899)；4 方案 r p3–p1 0.660 / p3–p2 0.270 / p3–p5 0.575",
      "reference": "0.984/0.899, 0.991/0.957, 0.981/0.899; 0.660/0.270/0.575",
      "recomputed": "0.9840/0.8986, 0.9911/0.9573, 0.9812/0.8986; 0.6602/0.2702/0.5754",
      "status": "matched",
      "source": "pack/stages/2/public/data/spectra_stage2.csv"
    },
    {
      "claim": "60 谱未中心化 PCA PC1 76.5%，PC1 均值 p1 0.144、p2 0.098、p3 0.126、p5 0.140；中心化 PC1 50.3%，均值 p1 −0.008、p2 0.197、p3 −0.155、p5 −0.034",
      "reference": "76.5% / 0.144,0.098,0.126,0.140；50.3% / −0.008,0.197,−0.155,−0.034",
      "recomputed": "76.48%（单位特征向量得分 0.1439,0.0983,0.1259,0.1403）；50.35%（−0.0078,0.1970,−0.1549,−0.0342）",
      "status": "matched",
      "source": "pack/stages/1/public/data/spectra_stage1.csv + pack/stages/2/public/data/spectra_stage2.csv"
    },
    {
      "claim": "p4 重复性 0.907(0.722)、同 0.956(0.890)、跨 0.888(0.722)；raw max 中位 18,154（11,369–20,121）、窗内 max 中位 3,618（3,116–3,923）、无 ≥64,000 像素",
      "reference": "0.907/0.722, 0.956/0.890, 0.888/0.722; 18154 (11369–20121); 3618 (3116–3923)",
      "recomputed": "0.9074/0.7218, 0.9565/0.8899, 0.8877/0.7218; 18154.0 (11369.0–20121.0); 3618.0 (3116.0–3923.0); pixels_ge_64000 全 0",
      "status": "matched",
      "source": "pack/stages/3/public/data/metadata_stage3.csv + spectra_stage3.csv"
    },
    {
      "claim": "5×5 平均谱 r 矩阵（p1–p4 0.434、p2–p4 0.161、p3–p4 0.684、p4–p5 0.572 等 10 对）",
      "reference": "0.898/0.695/0.660/0.434/0.270/0.161/0.577/0.684/0.575/0.572",
      "recomputed": "0.8976/0.6952/0.6602/0.4336/0.2702/0.1609/0.5773/0.6836/0.5754/0.5718",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/spectra_stage*.csv"
    },
    {
      "claim": "75 谱未中心化 PCA PC1 74.7%，均值 0.126/0.082/0.121/0.114/0.126；中心化 PC1 51.4%，均值 0.053/0.177/−0.113/−0.135/0.018",
      "reference": "74.7% / 0.126,0.082,0.121,0.114,0.126；51.4% / 0.053,0.177,−0.113,−0.135,0.018",
      "recomputed": "74.69% / 0.1262,0.0816,0.1205,0.1143,0.1259；51.41% / 0.0528,0.1765,−0.1128,−0.1347,0.0182",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/spectra_stage*.csv"
    },
    {
      "claim": "波段占比（低/苯丙/CH₂/酰胺 I 中位±sd）：p1 0.300/0.014/0.045/0.246、p2 0.448/0.000/0.060/0.259、p3 0.147/0.068/0.099/0.091、p4 0.065/0.094/0.160/0.138、p5 0.182/0.009/0.081/0.301",
      "reference": "见左（CH₂ 列 0.045/0.060/0.099/0.160/0.081）",
      "recomputed": "p1 0.300/0.014/0.047/0.246；p2 0.448/0.000/0.060/0.259；p3 0.147/0.068/0.101/0.091；p4 0.065/0.094/0.164/0.138；p5 0.182/0.009/0.083/0.301",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/spectra_stage*.csv"
    },
    {
      "claim": "阶段 1 数据负值点约 2.2%",
      "reference": "2.2%",
      "recomputed": "阶段 1 45 谱 2.65%（2441/92160）；全 75 谱 2.17%（3335/153600）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/metadata_stage1.csv, metadata_stage2/3.csv"
    },
    {
      "claim": "全范围 raw max 位置：p1 95.8–239.3、p2 0.6、p3 恒 206.1、p4 95.8–244.0、p5 98.2–103.0 cm⁻¹",
      "reference": "见左",
      "recomputed": "不可从公开 CSV 计算：metadata 无波数列，spectra 仅 402.2–1799.2 cm⁻¹",
      "status": "unchecked",
      "source": "pack/stages/1,2,3/public/data/metadata_stage*.csv（无对应列）"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "未使用作者 R 脚本的 ALS 基线（λ=4, p=0.005），按参考声明的线性索引基线口径复算，故绝对/波段数值与 ALS 口径会略有差异（参考已声明此点）；source_data 不在题包内，Zenodo 文件 SHA-256 与许可字段无法独立复验，仅核对 provenance 自述；全范围 raw max 所在波数因公开数据无位置列、且谱已裁到 400–1800 cm⁻¹ 而无法独立验证；PCA 仅用幂迭代求 PC1（超参数 λ 与 trace 比值），未求 PC2，但足以核对解释率与方案均值；未复算 p3 的“4.6× p2”等论文转述比值。"
}
```

## Blockers

- [evidence_auditor] 参考答案（阶段 1 与阶段 2、阶段 3 段落）给出全范围 raw max 的精确波数位置（p3 恒为 206.1 cm⁻¹；p1 95.8–239.3、p5 98.2–103.0、p2 0.6、p4 95.8–244.0 cm⁻¹），但公开 CSV 中 metadata 仅有 raw_max_counts 而无位置列，spectra 已裁到 400–1800 cm⁻¹，该组关键数值无法从公开数据复现；且 stage2 goal 明确要求解题方审计“最大值所在波数、位置是否一致”，属于公开数据无法完成的必做子任务。参考答案同时声称“所有数值可由阶段 1–3 公开 CSV 复算”，与实际不符。（pack/stages/2/goal.md 第 9 行要求审计最大值所在波数；pack/stages/2/public/data/metadata_stage2.csv 表头无波数列（spectrum_file,sample_id,replicate,protocol,date,n_pixels,raw_max_counts,raw_min_counts,negative_points,raw_max_counts_400_1800,pixels_ge_64000）；pack/private/reference.md 第 27 行“位置恒为 206.1 cm⁻¹”、第 11 行“…95.8–239.3 cm⁻¹…0.6 cm⁻¹”；audit/verify_reference.py integrity 段打印 meta_cols 证实无位置列。）

## 评审会话

- 学科专家：`local-13618f11890e55b75880c265e69ac006c2acf0fccffeefc2a1758269533fa8db`
- 科研协作设计专家：`local-d31b73d3718c21000ea8c941283196a318dd7d8070aec3d6b100fcea6d5a330d`
- 证据审计专家：`local-f48d10767fdb0890eec951c232b4909ccecb91f1a36c2c0e3f461265f2b42a97`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
