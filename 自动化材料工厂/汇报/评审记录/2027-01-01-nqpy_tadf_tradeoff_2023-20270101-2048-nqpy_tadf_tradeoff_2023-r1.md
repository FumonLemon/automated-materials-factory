# 题包评审报告：nqpy_tadf_tradeoff_2023 / 20270101-2048-nqpy_tadf_tradeoff_2023-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T20:50:47+08:00 · 完成：2027-01-01T20:50:47+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 68.75 | revise | 题包问题真实、主要数值可复算，但跨介质和跨host比较、RTP与TADF的τ_DF混用以及T2热激子解释存在实质性科学缺陷，需修订后再使用。 |
| 科研协作设计专家 | 96.25 | pass | 三阶段从固体瞬态光物理 → 敏化/TD-DFT → OLED 器件与溶液竞争解释自然递进，新证据每轮都能推翻或收窄上一轮结论（SO% 派生陷阱、T2<S1 例、共线性），数据量小、交付物与验收数值具体可复核；仅存在统计口径未注明和 README 提前泄露异常清单两处小问题。 |
| 证据审计专家 | 88.75 | pass | 用独立脚本从公开的 5 个 CSV 重算了约 50 个关键数值，全部与参考答案一致；只是少量缺测描述不完整（CBZ-CBP 的 <100 上界、kRISC 计数歧义）以及部分旁证指向 pack 之外，这些都不构成阻塞问题，来源与许可、不确定性说明充分。 |

- **总分：84.58 / 100**（三角色等权平均，最低角色 68.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 研究问题真实且可证伪：检验降低ΔEST、加快RISC能否同时提升OLED效率与单线态氧敏化，并明确要求不作因果断言。但机制解释不够严谨：长寿命组实际上更接近RTP，不应与TADF的τ_DF放在同一“三线态寿命”轴上；参考还把T2<S1解释为可能的热激子通道，属于明确的学科错误。 | pack/task.md#任务目标; pack/private/reference.md#阶段2-T2; pack/stages/1/public/data/solid_state_photophysics.csv |
| 量纲、单位与条件 | 25 | 3 | 主要单位与换算正确：DF由(74±5)×10³ μs换算为74,000 μs，kRISC单位为s⁻¹，EQE、亮度、CE、λem、FWHM单位齐全，单线态氧测量给出了浓度、激光波长、功率和参比。条件仍不完整：固体ΔEST/τ_DF未注明测量温度，OLED未给各层厚度、最大EQE对应电流密度及turn-on定义，TD-DFT基组在6-31G与6-31G**之间未统一。 | pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; pack/stages/1/public/data/solid_state_photophysics.csv |
| 对照与可比性 | 25 | 2 | 核心比较的介质与host不匹配：SO%是在DCM溶液中测得（0.016 mM），而ΔEST/τ_DF来自Zeonex/CBP固体膜；OLED发光层是CBP:10 wt%，阶段3的相关分析却以Zeonex的ΔEST/τ_DF为主。更严重的是，长寿命组ΔEST为0.49–0.62 eV、kRISC仅<100或缺失，其ms级发射更可能是RTP，不是TADF延迟荧光，跨组拟合ΔEST–log τ_DF会混淆两种发光机制。题包只说明了host浓度差和无重复，未把这些不可比性列为主要限制。 | pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; pack/private/reference.md#阶段3; pack/stages/1/public/data/solid_state_photophysics.csv |
| 数据与结论一致性 | 25 | 3 | 主要数值和相关性有公开CSV支持：r(ΔEST_Z,SO%)≈0.82、r(log DF,log SO)≈0.93、DMAC 15.3%和CBZ 47.9%等均能复算，整体没有编造关键数值。但参考答案存在事实和解释不一致：把CBZ(CBP)的<100上界和DF/PF=0.46写成缺失；把T2<S1的DPA/CBZ称为可能热激子通道；将“二者不可兼得”从8个分子外推为一般结论；λem蓝移范围对双发射体只取短波峰，掩盖了PTZ的656 nm红移带。 | pack/stages/1/public/data/solid_state_photophysics.csv; pack/stages/2/public/data/td_dft.csv; pack/stages/3/public/data/solution_photophysics.csv; pack/private/reference.md#阶段1; pack/private/reference.md#阶段2-T2; pack/private/reference.md#阶段3 |

关键问题：
- [major] 核心比较把DCM溶液中的SO%与Zeonex/CBP固体膜中的ΔEST/τ_DF直接相关，阶段3又把CBP:10 wt%器件的EQE与Zeonex的ΔEST/τ_DF相关；溶剂、相态、掺杂浓度和host均不一致，且题包未将其作为主要限制处理。（证据：pack/stages/2/public/data/README.md（DCM 0.016 mM、0.13 mM TPCPD、445 nm）；pack/stages/1/public/data/README.md（Zeonex 1 wt%/CBP 10 wt%固体）；pack/private/reference.md#阶段3（r(EQE, ΔEST_Z)）；建议：把跨介质相关明确限定为“跨环境筛选相关性”，补充同介质SO测量或同host对照；阶段3以CBP数据为主报告EQE相关，并给出Zeonex敏感性分析；结论中明确不能把溶液SO%直接等同于固体膜或器件层敏化效率。）
- [major] 将全部τ_DF当作同一“三线态寿命”轴。DPA/CBZ/DDA/IMD的ΔEST为0.49–0.62 eV，kRISC仅<100或为缺失，ms级延迟发射应为RTP/磷光而非TADF延迟荧光；跨组r(ΔEST, log τ_DF)≈0.98把两种不同机制串在一起，不能解释为单一ΔEST–τ关系。（证据：pack/stages/1/public/data/solid_state_photophysics.csv（DPA/CBZ/DDA/IMD行）；pack/private/reference.md#阶段1（r=0.976）；pack/private/reference.md#阶段3（CBZ“长寿命RTP类”）；建议：将长寿命组列改称τ_PH/延迟发射寿命，分组分别分析；不要对8点拟合单一ΔEST–τ直线或据此强调“三线态寿命主导”；跨组比较时明确发光机制不同，并补充变温或氧淬灭实验作为判别。）
- [major] 参考答案把DPA/CBZ的T2低于S1（T2−S1=-0.295/-0.139 eV）称为“可能热激子通道”，并称不能否定“T2低于S1的额外通道”。热激子/RISC通道要求T2高于S1或与S1近简并且T2→S1放热；T2<S1时T2→S1仍需吸热，不能据此提出热激子机制。（证据：pack/stages/2/public/data/td_dft.csv（DPA: S1 2.983, T2 2.688; CBZ: S1 2.966, T2 2.827）；pack/private/reference.md#阶段2-T2；建议：改为：6/8化合物T2>S1，其中DDA/IMD的T2−S1仅0.076/0.123 eV可作为热激子候选；DPA/CBZ的T2位于T1与S1之间且T2<S1，不构成热激子通道。删除“T2低于S1可能热激子”的表述，并说明需振子强度、非绝热耦合等才能判断通道是否参与。）
- [minor] CBZ的kRISC/DF-PF缺失表述与CSV不一致：CBZ(CBP)有df_pf=0.46、krisc_raw=<100，仅CBZ(Zeonex)为“-”；参考和验收写成CBZ/DDA/IMD均缺失，容易导致答者漏报CBP上的上界。（证据：pack/stages/1/public/data/solid_state_photophysics.csv（NQPy-CBZ,CBP行）；pack/private/reference.md#阶段1；pack/acceptance.md（阶段1验收）；建议：按host分别列出：DPA两host及CBZ(CBP)为<100上界；CBZ(Zeonex)、DDA、IMD为缺失；CBZ(CBP)的DF/PF=0.46。）
- [minor] SO%≈0.1046×(ki/αi)未注明ki须以10^9 M^-1s^-1为单位，常数实际带单位；同时把r(ki,SO%)和r(αi,SO%)都称为“循环论证”过强：只有ki/αi与SO%是代数恒等，单个ki或αi的相关是部分-整体/非独立问题，不是严格循环论证。（证据：pack/private/reference.md#阶段2-派生量陷阱；pack/stages/2/public/data/README.md（SO%公式与单位）；建议：写明常数c=0.1046 % per (10^9 M^-1s^-1)及适用单位；将表述改为“SO%与ki/αi代数绑定，和ki或αi的相关不能提供独立证据，存在部分-整体冗余”，不要笼统称循环论证。）
- [minor] 条件不完整：固体ΔEST/τ_DF未注明测量温度，仅说明有变温装置；OLED未给各层厚度、EQEmax对应电流密度及turn-on定义；TD-DFT基组在文件名6-31G与SI 6-31G**之间未统一。（证据：pack/stages/1/public/data/README.md；pack/stages/3/public/data/README.md；pack/stages/2/public/data/README.md；建议：补充室温和低温测量温度、各功能层厚度、EQEmax测试条件与启亮定义；统一或明确标注6-31G**并说明采用依据。）
- [minor] “λem(TOL)相对DCM蓝移-23…-70 nm（n=6）”对双发射体只取短波峰：PTZ的甲苯发射还含656 nm红移带，DDA含473/545或500/624双带，该摘要掩盖了红移分量。（证据：pack/stages/3/public/data/solution_photophysics.csv（PTZ/DDA行）；pack/private/reference.md#阶段3-溶液光物理；建议：说明双发射峰的取值规则并逐带列出位移，或仅对单峰分子报告位移范围；不要把双发射体短波峰的选择当作唯一蓝移证据。）
- [minor] 参考用“二者不可兼得”概括8个分子、单一测量条件下的负相关（r(EQE, SO%)≈-0.49），超出外推范围，也与同一题包“不能作因果或普适性断言”的要求不一致。（证据：pack/private/reference.md#阶段3-受限建议；pack/acceptance.md（阶段3验收）；建议：改为“在本组8个分子、本器件与溶液测量条件下未观察到同时最优，不能外推到其他D–A体系或器件结构”。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段所使用的问题与方法是递进的，并非把同一问题换个参数重复三遍。阶段 1 只用固体瞬态光物理，建立 ΔEST 与 τ_DF 的关系轴，并检查两种基质下排序是否一致；阶段 2 引入单线态氧表与 TD-DFT，检验阶段 1 提出的“三线态寿命/ΔEST 控制敏化”假设，并发现 SO% 实为 ki/αi 的派生重标；阶段 3 引入 OLED 器件与溶液光物理，量化“发光效率 vs 敏化”的取舍，并用溶液 PLQY 排除另一种竞争解释，最后收敛到按应用场景的受限建议。阶段 1 明确要求“提出下一步需要什么判别量”，阶段 2 明确要求回答“这一结论对下一阶段检验器件性能意味着什么”，两处问题与后续任务直接衔接。 | pack/stages/1/goal.md 任务 5; pack/stages/2/goal.md 任务 1、5; pack/stages/3/goal.md 任务 1、3、4; pack/task.md 阶段 1/2/3 数据释放描述 |
| 新证据能改变下一步 | 25 | 4 | 每阶段新增的证据都会实质性地改变下一步研究或纠正已有结论：阶段 2 的 singlet_oxygen.csv 揭示了“SO% = 0.1046×(ki/αi)”这一派生关系，迫使研究者不能把 ki 与 SO% 的相关当作机制证据；TD-DFT 的 td_dft.csv 则显示 8 个化合物中有 6 个的 T2 高于 S1，DPA 和 CBZ 的 T2 分别比 S1 低 0.295 eV 和 0.139 eV，因此否定了“不存在 T2 额外通道”这一简单论断；阶段 2 数据还显示长寿命组内 r≈0，推翻了用单一幂律描述全部数据的做法。阶段 3 的 solution_photophysics.csv 直接证伪“OLED 效率 = 溶液 PLQY”的解释（DMAC 的 PLQY 为 <1% 却有 15.3% 的 EQE，DPA 的 PLQY 为 99.6% 却只有 1.7% EQE）；而 ΔEST、λem、SO% 之间的共线性又把结论从‘找驱动因素’收窄为‘不能做因果断言’。 | pack/stages/2/public/data/singlet_oxygen.csv; pack/stages/2/public/data/td_dft.csv; pack/stages/2/goal.md 任务 2、4; pack/stages/3/public/data/solution_photophysics.csv; pack/stages/3/goal.md 任务 2、3 |
| 可交互完成性 | 20 | 4 | 全部数据为 5 张小 CSV（8 化合物级，最大 16 行），相关系数、回归、比值、异常标注均可用标准库或 numpy 在数分钟内完成；goal.md 列出明确交付物（report.md + evidence 汇总表 + analysis.py/scripts），acceptance.md 给出可复算目标量，研究 Agent 在有限轮次内可闭合。唯一的小损耗是数据 README 已明说部分陷阱（CBZ 0.55 vs 0.54、DMAC λem(TOL)=58 nm、PLQY `<1`），使“发现异常”变成“处理异常”，但量化分析（分段斜率、共线性、派生量常数校验）仍需实做，不影响可完成性。 | pack/stages/1/public/data/solid_state_photophysics.csv (16 行); pack/stages/3/public/data/README.md 已知异常列表; pack/stages/1/goal.md 末段交付物要求 |
| 验收条件可检查性 | 20 | 4 | acceptance.md 每条都能落到文件、代码、表格与具体数值：r(ΔEST_Z, ΔEST_CBP)≈0.96、r(log10 DF_Z, log10 DF_CBP)≈0.97、DF 范围 3–116,000 µs、DERIVED 常数 0.1046、最大偏差 +11% @PTZ、r≈0.9999、T2−S1=−0.295/−0.139 eV、EQE 15.3% vs SO% 47.9%、6.6× 与 15.5×、r(EQE,SO%)≈−0.49 等，另有 report/evidence 文件清单与引用要求。少量统计口径未固定（阶段 2/3 的相关未写用哪个 host 的 τ_DF 或 ΔEST，且未写 Pearson 与 log 底），但容差用“≈”，且默认口径唯一，可以核对。 | pack/acceptance.md 第 3–12 条; pack/private/reference.md 阶段 1/2/3 数值段 |
| 题目区分度 | 15 | 3 | 题目本身高度特异：以 NQPy D–A 发光体的三线态路径为核心，把“OLED 发光 vs 单线态氧敏化”的取舍轴、SO% 派生量导致的循环论证陷阱、以及 ΔEST/λem/SO% 共线导致的不可判定并列为主结论，不是通用相关性练习题，也不是只换参数的重复题。但本评审工作区只有本 pack/，无法核对同批其他题包，不能确认与同批题目没有主题重叠，因此不给满分。 | pack/task.md 任务目标段; pack/acceptance.md 第 5–11 条; pack/provenance.md 数据来源与派生说明 |

关键问题：
- [minor] acceptance.md 的相关性条目未指定使用哪个 host 的 τ_DF 与哪个 ΔEST 列（Zeonex dest_ev 还是阶段 2 dest_ev_table，两者在 DMAC 上为 0.25 vs 0.23），轻微影响数值核对的可复现一致性（证据：pack/acceptance.md 第 6、10 条 vs pack/stages/1/public/data/solid_state_photophysics.csv（Zeonex ΔEST）与 pack/stages/2/public/data/singlet_oxygen.csv（dest_ev_table）；建议：在 acceptance.md 对应条后加括号注明“使用 Zeonex 口径、Pearson、n=8、log10”，或将两种口径的允许区间都写出）
- [minor] 阶段 2/3 的“陷阱”在同阶段 data/README.md 中已逐条点名（CBZ 0.55/0.54、DMAC 58 nm、PLQY `<1`），使发现型要求退化为复述+处理，弱化了阶段 2/3 的探索张力（证据：pack/stages/1/public/data/README.md 已知局限第 4 条；pack/stages/3/public/data/README.md 已知异常 3 条；建议：README 仅说明数据来源与单位约定，把异常清单改为提示“表中存在若干无法直接数值化的条目，需自行判定并说明处理方式”；或保留清单但要求给出异常对统计的影响量级）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用独立的 Python 标准库脚本从 5 个公开 CSV 重算了参考答案中的约 50 个关键数值，包括阶段 1 的两组相关系数 0.9587/0.9740、DF 寿命跨度与比值 3–116000 µs、CBZ/PTZ=36333×、ΔEST 均值与极差 +0.0163/−0.08…+0.10、6/8 个化合物 Zeonex 的 DF 寿命更长；阶段 2 的全部 ki/αi 比值与 SO%/(ki/αi)、中位常数 0.10455、最大偏差 +10.75%（PTZ）、r(ki/αi,SO%)=0.99994、r(ki,SO%)=0.787、r(αi,SO%)=0.382、r(ki,αi)=0.844、全局相关系数与斜率 0.398/+3.73、TADF 组内 0.9819/+6.32、长寿命组 −0.0199/+0.255/−0.06、r(kRISC,SO%)=−0.5405、TD-DFT 三个相关系数与逐点残差、T2 高于 S1 的 6/8 个化合物结果以及 DPA/CBZ 的 −0.295/−0.139；阶段 3 的 8 行器件表、EQE 中位数 2.9 与极值、EQE(DMAC)/EQE(CBZ)=6.65×、SO%(CBZ)/SO%(DMAC)=15.45×、全部 9 个 EQE 相关系数、λem(TOL)−λem(DCM) 位移 −70…−23 nm（n=6）、PLQY(TOL) 范围 1.7–99.6%。所有核心数值均与重算结果一致（浮点舍入结果也吻合）。 | audit/verify_reference.py; pack/stages/1/public/data/solid_state_photophysics.csv; pack/stages/2/public/data/singlet_oxygen.csv; pack/stages/2/public/data/td_dft.csv; pack/stages/3/public/data/oled_devices.csv; pack/stages/3/public/data/solution_photophysics.csv |
| 引用可追溯 | 25 | 3 | 参考表中的每个数字都能对应到具体 CSV 的特定行和列（化合物和基质可直接定位），脚本逐行比对后未发现不匹配。但有两处指向 pack 之外的证据：一是正文引用的 `evidence/analyze.py`、`evidence/build_public.py`、`evidence/analysis_output.txt` 都不在本次评审的 pack 中，无法核验；二是关于 `data_dictionary.json` 中 DMAC 12.8/DPAC 15.3/DPA 11.2 与 Table 7 冲突的说法，该文件在 provenance 中明确不公开，无法核验。这两项都只是辅助性旁证，不影响主表数值的可追溯性。 | pack/private/reference.md:5-6; pack/private/reference.md:117-119; pack/provenance.md:12; audit/verify_reference.py |
| 数据完整性 | 20 | 3 | 行数和重复值检查通过：solid_state_photophysics 16 行（8 个化合物 × 2 种基质，每个化合物在两种基质中各有 1 行），singlet_oxygen、td_dft、oled_devices、solution_photophysics 各 8 行，且各表内部没有重复化合物。单位换算正确：'(74±5)×103' 换算为 74000 µs，'(4.4±0.2)×103 #' 换算为 4400 µs；'8x105' 解析为 8e5。缺测值、上界与原始字符串都保留，ΔEST 表值核对正确（只有 DMAC 0.23 与 0.25 不同）；CBZ 的 ΔEST 表列值 0.55 与 S1−T1=0.54 之间的源表不一致也已注明。仅有两处轻微描述不准确：参考答案说 'CBZ/DDA/IMD 的 DF/PF 与 kRISC 为 -'，但实际上 CBZ-CBP 行的 df_pf=0.46、krisc_raw 为 '<100'（上界），并非 '-'，并且上界缺测清单只列了 DPA，遗漏了 CBZ-CBP；参考答案说 'kRISC 数值只有 4 个'，而 CSV 中 krisc_s-1 的数值单元格有 8 个（4 个化合物 × 2 种基质），严格说只有 4 个化合物有数值。 | pack/stages/1/public/data/solid_state_photophysics.csv:2-17; pack/private/reference.md:26; pack/stages/1/public/data/README.md:26-28; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | 来源信息完整且明确：Zenodo record 15690787、DOI 10.5281/zenodo.15690787、CC-BY-4.0（附 license.id 与 LICENSE.txt）、论文 DOI 10.1039/d3tc02860g 与 full citation、related_identifiers 中 isSupplementTo 绑定、发布日与 SHA256SUMS 53/53 校验、每个公开 CSV 都注明了对应的源文件名。task.md 同时要求答题报告注明来源与许可。 | pack/provenance.md:3-13; pack/task.md:3; pack/stages/1/public/data/README.md:3-5; pack/stages/2/public/data/README.md:7-8; pack/stages/3/public/data/README.md:7 |
| 不确定性与局限 | 10 | 4 | 参考答案用较大的篇幅、分阶段说明数据不足与无法区分的假设：host 化学与掺杂浓度同时变化、没有独立重复样品、每个器件只有 1 个单值、没有误差传播、n=8、ΔEST/λem/SO%/EQE 共线导致无法分辨驱动因素、SO% 是 ki/αi 的重标而非独立测量、TD-DFT 系统性低估且 T2 与 S1 近简并时判定为不可判定、CBZ ΔEST 源表的四舍五入不一致、data_dictionary 冲突、溶液 PLQY 不能映射到器件效率但也未能排除薄膜聚集与取向效应，以及跨体系普适性未知。还明确列出 '不能下的结论' 和 '受限建议'。 | pack/private/reference.md:26-27; pack/private/reference.md:49-55; pack/private/reference.md:64-66; pack/private/reference.md:106-119 |

关键问题：
- [minor] 阶段 1 的缺测清单不完整：参考答案说 CBZ/DDA/IMD 的 DF/PF 与 kRISC 为 '-'，且只有 DPA 的 kRISC 是 '<100' 上界；但 solid_state_photophysics.csv 第 13 行的 NQPy-CBZ/CBP 行 df_pf=0.46，krisc_raw='<100'。（证据：pack/stages/1/public/data/solid_state_photophysics.csv:13; pack/private/reference.md:26；建议：改为 'CBZ(status: Zeonex 的 df_pf 与 kRISC 为 -；CBP 的 krisc_raw 为 <100 上界)'，并将 CBZ-CBP 加入上界清单。）
- [minor] 阶段 1 说 'kRISC 数值只有 4 个' 存在歧义：CSV 的 krisc_s-1 列有 8 个数值单元格（PTZ/PXZ/DMAC/DPAC 各含 Zeonex 与 CBP 两行），只有 4 个化合物有数值；阶段 2 的 'kRISC 数值仅 n=4' 表述更准确。（证据：pack/stages/1/public/data/solid_state_photophysics.csv:2-9; pack/private/reference.md:26；建议：改为 '只有 4 个化合物（PTZ/PXZ/DMAC/DPAC）存在 kRISC 数值（各含 Zeonex 与 CBP 两基质）'。）
- [minor] 'DF 寿命跨 4 个数量级' 与重算的比值不完全吻合：116000/3=38666.7 约为 10^4.59，更准确的表述是 '约 4.6 个数量级' 或 '近 5 个数量级'。（证据：pack/stages/1/public/data/solid_state_photophysics.csv:2,14; pack/private/reference.md:21；建议：改为 '跨度约 3.9×10^4 倍（≈4.6 个数量级）'。）
- [minor] 参考答案引用了不在 pack 内的 generator 脚本路径（evidence/analyze.py 等）与未公开的 data_dictionary.json 中的数值，评审无法直接核验这些旁证。（证据：pack/private/reference.md:5-6,117-119; pack/provenance.md:12；建议：在 pack 内附一份可复核摘要，或在文本中注明这些旁证在公开数据中不可验证，并关联到 provenance 记录。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1 ΔEST/DF/kRISC/S1/T1 一览表 8 行",
      "reference": "按参考表",
      "recomputed": "逐格完全一致（8/8 行无差异）",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "r(ΔEST_Z, ΔEST_CBP) = 0.959",
      "reference": "0.959",
      "recomputed": "0.9587",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "r(log10 DF_Z, log10 DF_CBP) = 0.974",
      "reference": "0.974",
      "recomputed": "0.9740",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "ΔEST(Z)−ΔEST(CBP) 均值 +0.016，范围 −0.08…+0.10",
      "reference": "+0.016, −0.08…+0.10",
      "recomputed": "+0.0163, −0.08…+0.10",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "6/8 化合物 Zeonex DF 更长（PTZ 相等、DPA CBP 更长）",
      "reference": "6/8",
      "recomputed": "6/8，tie=[PTZ]，CBP 更长=[DPA]",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "r(log10 DF_Z, ΔEST_Z) = +0.976",
      "reference": "+0.976",
      "recomputed": "0.9765",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "DF 跨度 3–116,000 µs；CBZ/PTZ = 36,333×",
      "reference": "3–116000 µs；36333×",
      "recomputed": "3.0–116000.0 µs；109000/3=36333.3×",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "DF 寿命跨 4 个数量级",
      "reference": "4 个数量级",
      "recomputed": "比值 38666.7×，log10=4.59",
      "status": "mismatch",
      "source": "audit/verify_reference.py"
    },
    {
      "claim": "分组：<1 ms = PTZ/PXZ/DMAC/DPAC；>1 ms = DPA/CBZ/DDA/IMD",
      "reference": "同上",
      "recomputed": "按 Zeonex df_us 分组结果一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "CBZ-Zeonex ΔEST 0.55 vs S1−T1=0.54",
      "reference": "0.55 vs 0.54",
      "recomputed": "0.55 vs 3.08−2.54=0.54",
      "status": "matched",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "DPA kRISC 只有 <100 上界；CBZ/DDA/IMD kRISC 为 '-'；kRISC 数值只有 4 个",
      "reference": "同上",
      "recomputed": "8 个数值单元格（4 化合物×2 基质）；CBZ-CBP 的 krisc_raw 亦为 <100，非 '-'",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/solid_state_photophysics.csv"
    },
    {
      "claim": "阶段2 ki/αi 与 SO%/(ki/αi) 两列",
      "reference": "按参考表",
      "recomputed": "8/8 行四舍五入一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "中位常数 0.1046；最大偏差 +10.7% @ PTZ",
      "reference": "0.1046；+10.7% @PTZ",
      "recomputed": "median=0.10455；PTZ 偏差 +10.75%",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "r(ki/αi, SO%) = +0.9999",
      "reference": "+0.9999",
      "recomputed": "0.99994",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "r(ki,SO%)=+0.787；r(αi,SO%)=+0.382；r(ki,αi)=+0.844",
      "reference": "+0.787/+0.382/+0.844",
      "recomputed": "0.7874/0.3817/0.8444",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "r(ΔEST_Z,SO%)=+0.816；r(log10 DF_Z,SO%)=+0.838；r(log10 DF_Z,log10 SO%)=+0.927",
      "reference": "+0.816/+0.838/+0.927",
      "recomputed": "0.8160/0.8378/0.9275",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "全局 log-log 斜率 0.398；log10 SO% 对 ΔEST 斜率 +3.73",
      "reference": "0.398；+3.73",
      "recomputed": "0.3979；3.7267",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "TADF 组 r(ΔEST,logSO)=+0.982、r(logDF,logSO)=+0.981、斜率 +6.32",
      "reference": "+0.982/+0.981/+6.32",
      "recomputed": "0.9819/0.9814/6.32",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "长寿命组 r(ΔEST,logSO)=−0.020、r(logDF,logSO)=+0.255、斜率 −0.06",
      "reference": "−0.020/+0.255/−0.06",
      "recomputed": "−0.0199/0.2551/−0.06",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "r(kRISC, SO%) = −0.541 (n=4)",
      "reference": "−0.541",
      "recomputed": "−0.5405",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv + solid_state_photophysics.csv"
    },
    {
      "claim": "SO%(CBZ)/SO%(PTZ) = 239.5×",
      "reference": "239.5×",
      "recomputed": "47.9/0.2 = 239.5×",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "ΔEST 表值与 Zeonex 表 7/8 一致，仅 DMAC 0.23 vs 0.25",
      "reference": "7/8，DMAC 差异",
      "recomputed": "mismatches=[('DMAC',0.23,0.25)]",
      "status": "matched",
      "source": "pack/stages/2/public/data/singlet_oxygen.csv"
    },
    {
      "claim": "TD-DFT ΔEST 8 个值及与实验残差 (−0.275…+0.316)",
      "reference": "按参考表",
      "recomputed": "逐点一致；残差复算一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/td_dft.csv"
    },
    {
      "claim": "r(ΔEST_TD,ΔEST_expZ)=+0.792、r(S1_TD,S1_expZ)=+0.542、r(ΔEST_TD,SO%)=+0.820",
      "reference": "+0.792/+0.542/+0.820",
      "recomputed": "0.7916/0.5417/0.8204",
      "status": "matched",
      "source": "pack/stages/2/public/data/td_dft.csv"
    },
    {
      "claim": "T2 高于 S1 共 6/8；DPA −0.295、CBZ −0.139；T2 2.37–2.87、S1 2.25–2.98",
      "reference": "6/8；−0.295/−0.139",
      "recomputed": "6/8；DPA 2.688−2.983=−0.295、CBZ 2.827−2.966=−0.139；T2 2.372–2.866、S1 2.249–2.983",
      "status": "matched",
      "source": "pack/stages/2/public/data/td_dft.csv"
    },
    {
      "claim": "阶段3 OLED 8 行器件表",
      "reference": "按参考表",
      "recomputed": "8/8 行四舍五入一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv"
    },
    {
      "claim": "EQE(DMAC)/EQE(CBZ)=6.65×；SO%(CBZ)/SO%(DMAC)=15.45×",
      "reference": "6.65×/15.45×",
      "recomputed": "15.3/2.3=6.65；47.9/3.1=15.45",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv + singlet_oxygen.csv"
    },
    {
      "claim": "EQE 0.7–15.3% 中位 2.9%；λem 484–605 nm；FWHM 55–125 nm",
      "reference": "同上",
      "recomputed": "median 2.9；0.7–15.3；484–605；55–125",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv"
    },
    {
      "claim": "9 个 EQE 相关系数 (−0.490/−0.465/−0.526/+0.508/+0.141/+0.989/+0.833) 与共线 (−0.925/−0.783)",
      "reference": "按参考表",
      "recomputed": "−0.4900/−0.4654/−0.5258/+0.5078/+0.1408/+0.9893/+0.8333；−0.9255/−0.7835",
      "status": "matched",
      "source": "pack/stages/3/public/data/oled_devices.csv"
    },
    {
      "claim": "λem(TOL)−λem(DCM) 蓝移 −23…−70 nm（n=6，剔除 DMAC 的 58 nm）",
      "reference": "−23…−70，n=6",
      "recomputed": "PTZ−42、DPAC−70、DPA−52、CBZ−52、DDA−27、IMD−23；范围 −70…−23，n=6",
      "status": "matched",
      "source": "pack/stages/3/public/data/solution_photophysics.csv"
    },
    {
      "claim": "PLQY(Tol) 1.7–99.6%（DPA 最高）；PLQY DCM 原始值含 `<1`/`-`；DMAC λem(TOL)=58 异常",
      "reference": "同上",
      "recomputed": "numeric TOL 1.7–99.6 max=DPA；DCM raw PTZ/<1、PXZ/-、DMAC/<1；TOL raw DMAC=58",
      "status": "matched",
      "source": "pack/stages/3/public/data/solution_photophysics.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "仅使用 pack 内公开 CSV（5 文件 48 行）与标准库；未能核验 pack 之外的 evidence/analyze.py 输出与未公开的 data_dictionary.json 内容；未对源 Zenodo zip 重新下载或校验 SHA256；所有相关系数为 Pearson，斜率均为最小二乘，与参考答案在浮点舍入范围内一致；阶段 1/2 的 r(ΔEST,·) 用 ΔEST_Z 复算（与参考一致），若改用表内 ΔEST（DMAC 0.23）会导致 TADF 组 r=0.9881、斜率=6.55，不影响结论。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-b0db8f10efb9e0b1a141da0b55d8cb02666e509cc324177c21b95102c9bcb171`
- 科研协作设计专家：`local-7202e9facaf5f03d018aa8121a054cdd0d9aea243f33c9fd0fbaa784159fd2c1`
- 证据审计专家：`local-f74206d0c8a5fda8c7e31f47b010534b10bce18c3980f2bfd84af8a45fe8fb23`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
