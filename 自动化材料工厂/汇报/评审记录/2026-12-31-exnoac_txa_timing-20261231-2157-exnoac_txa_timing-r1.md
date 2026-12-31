# 题包评审报告：exnoac_txa_timing / 20261231-2157-exnoac_txa_timing-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2026-12-31T21:58:40+08:00 · 完成：2026-12-31T21:58:40+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 56.25 | revise | 数据基础和主要终点复算基本可靠，但阶段 3 的 NOAC 分层分析人群写错、多重比较和基线校正不完整、部分结论无法由公开数据支持，需修正后再交付。 |
| 科研协作设计专家 | 91.25 | revise | 三阶段递进清晰、验收数字可机械核对且内部自洽，但阶段 3 的 NOAC 分层层级与多重比较家族定义在 goal 与 acceptance 之间互相矛盾且未公开清单，需先对齐再入库。 |
| 证据审计专家 | 86.25 | pass | 我用独立脚本从三阶段公开 CSV 重算了参考答案中约 60 个数值和 3 个趋势结论，除 1 处口径标签错误（0.541 被误标为粗率比）和 2 处舍入或措辞瑕疵外，全部都能复现，没有编造，也没有 blocker 问题；数据完整性、溯源与许可、不确定性的表述也都到位。 |

- **总分：77.92 / 100**（三角色等权平均，最低角色 56.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 研究问题来自真实的 EXTRACT-NOAC 随机对照试验（RCT），围绕总体效应、出血时点与拔牙数量的效应修饰展开，因此真实且可证伪；但标题用“总体无效”“由…决定”的口吻偏强，且没有把治疗与分层的交互检验列为正式假设，部分结论仍依赖各亚组内部的 p 值。 | pack/task.md#标题与三阶段; pack/stages/2/goal.md#任务1-4; pack/private/reference.md#阶段2关键结论 |
| 量纲、单位与条件 | 25 | 2 | 浓度 10% TXA、年龄（岁）、随访 7 天、VAS 0–10、拔牙颗数和 NOAC 剂量字符串均写明；但“早期/延迟”没有操作性定义与时间切点，TXA 漱口的体积、频次和疗程缺失，CHADS-VASc 也非标准命名（应为 CHA2DS2-VASc）。 | pack/task.md#数据来源段; pack/stages/2/public/data/README.md#列含义; pack/stages/3/public/data/README.md#列含义; pack/private/reference.md#关键局限 |
| 对照与可比性 | 25 | 2 | 随机、双盲、安慰剂对照和统一 7 天随访保证了基本可比性；但性别严重不平衡（TXA 女性 25/106 vs Placebo 女性 48/112，p≈0.0027）未进入校正，MH 仅按拔牙数量分层。更严重的是，阶段 3 按 NOAC 分层的实际分析人群是全队列（Rivaroxaban 38/112 等），不是任务要求的 ≥2 颗牙层，无法回答该层信号是否由某一 NOAC 驱动。 | pack/task.md#数据来源段; pack/private/reference.md#阶段1与阶段3; pack/stages/3/goal.md#任务1; pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv |
| 数据与结论一致性 | 25 | 2 | 主要终点 28/106 vs 32/112、早期 25/106 vs 27/112、延迟 7/106 vs 17/112、≥2 颗牙延迟 5/61 vs 16/57 等与公开 CSV 一致，结论也明确标注探索性；但 NOAC 分层分析人群与任务书不一致，多重比较没有纳入 4 个 NOAC 亚组和 2 个 CHADS-VASc 亚组，公开 CSV 中没有非口腔出血细分成分列，却称“各成分均不显著”，试验因无效（futility）提前终止也与原报告所称的因招募缓慢而提前终止相矛盾。 | pack/private/reference.md#阶段1、阶段3与关键局限; pack/stages/3/goal.md#任务3; pack/stages/3/public/data/README.md#列清单; pack/acceptance.md#阶段3必达数值 |

关键问题：
- [major] 阶段 3 的 NOAC 分层没有在 ≥2 颗牙层内进行，而是用了全队列，因此不能判断阶段 2 的多牙延迟出血信号是否由某一 NOAC 驱动。（证据：pack/stages/3/goal.md#任务1 明确要求“在「多颗牙（≥2）」层内，按 NOAC 种类分层”；pack/private/reference.md#阶段3 给出 Rivaroxaban 5/38 vs 10/40，但公开数据中 Placebo 的 Rivaroxaban 患者共有 40 例，其中仅 22 例为 ≥2 颗牙，说明该分母来自全队列。；建议：在 ≥2 颗牙层内重新估计四种 NOAC 的延迟出血分组差异，并报告分层分母；若实际意图是分析全队列，则应修改 stage 3 goal 与 acceptance，并删除“阶段 2 信号是否由某一种 NOAC 驱动”的表述。）
- [major] 多重比较校正没有覆盖阶段 3 新做的全部亚组检验。（证据：pack/stages/3/goal.md#任务3 要求对“全部终点与全部亚组检验”校正；pack/private/reference.md#阶段3 仅做 13 个终点和 9 个阶段 2 亚组，遗漏了 4 个 NOAC 分层检验和 2 个 CHADS-VASc 分层检验。；建议：把 4 个 NOAC 与 2 个 CHADS-VASc 亚组检验纳入同一 multiplicity family，重新计算 Bonferroni/Holm；或明确预先指定更窄的主要 family 并解释其理由。）
- [major] 基线性别严重不平衡，但没有在校正分析中处理，结论“控制拔牙数后信号仍在”不足以说明基线不平衡已得到校正。（证据：pack/private/reference.md#阶段1 记录女性 25/106 vs 48/112、p≈0.0027；pack/task.md 要求“在校正基线不平衡与多重比较后”判断剩余信号；而 pack/private/reference.md#阶段3 只报告按拔牙数量的 Mantel–Haenszel（MH）分析，明确未做多变量模型校正。；建议：增加同时校正性别、年龄、拔牙数量（必要时还包括 CHADS-VASc）的多变量模型或分层敏感性分析，并报告校正后的效应与置信区间；至少应给出性别分层的敏感性结果。）
- [major] 参考答案称试验因无效（futility）提前终止，这与 EXTRACT-NOAC 因招募缓慢而提前终止的实际原因不符，可能误导对阴性结果的解释。（证据：pack/private/reference.md#关键局限 第 64 行写“试验因无效（futility）提前终止”。；建议：改为“因招募缓慢提前终止，未达到原计划样本量”，并把由此导致的把握度不足与 futility stopping 的推断问题区分开。）
- [major] 参考答案声称非口腔出血的各个成分均不显著，但公开数据中只有复合终点，无法复算这些成分结果。（证据：pack/private/reference.md#阶段3 第 59 行列出了面部血肿、鼻衄、眼、淤斑、血尿便血等成分；pack/stages/3/public/data/README.md 与 EXTRACTNOAC_FAS_stage3.csv 只有 `Non-oral Bleeding (yes/no)` 复合列，没有任何成分列；pack/acceptance.md 要求所有数字可由 public CSV 复算。；建议：删除无法由公开数据复算的“各成分均不显著”表述，或补充相应成分列并给出复算口径；在现有数据下只能报告复合终点。）
- [major] 核心的时间分层（早期/延迟）缺少操作性定义，无法核实时间切点和两组暴露窗是否一致。（证据：pack/stages/2/goal.md#任务1 与 pack/stages/2/public/data/README.md 只写“早期/围手术期”“延迟”，未说明早期与延迟的分界时间、随访窗；pack/private/reference.md#阶段2 直接使用这些标签进行时点分离分析。；建议：补充早期与延迟出血的起止时间定义，并说明是否包含围手术期事件、两者重叠的处理方式；在报告中固定并复述该定义。）
- [minor] 试验干预条件不完整：给出 10% TXA，但未说明漱口体积、每日频次和疗程，影响临床可解释性与对照描述。（证据：pack/task.md#数据来源段仅写“10% 氨甲环酸（TXA）漱口或安慰剂，随访 7 天”；README 与 reference 均未补全给药方案。；建议：补充 TXA 与安慰剂的体积、频次、疗程及冲出/吐出方式，或明确说明这些信息未在公开数据中提供。）
- [minor] 用各亚组分别做显著性检验来支撑“效应修饰”，缺少正式的治疗 × 分层交互检验。（证据：pack/private/reference.md#阶段2 依次报告早期/延迟、≥2 颗牙/1 颗牙等亚组 p 值，并称“时点分离”“探索性效应修饰”，但未给出交互项检验。；建议：报告治疗 × 出血时点、治疗 × 拔牙数量的交互检验 p 值；如样本量不足以检验交互，明确说明亚组比较仅用于生成假设。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是干净递进而非换参数：阶段 1 求总体效应（阴性）+ 平衡检验，阶段 2 把终点拆成时点与手术负荷去看效应修饰，阶段 3 再加入 NOAC 分层、CHADS-VASc 分层、按拔牙数 MH 校正、多重比较与安全性汇总，最后落入决策/样本量。每阶段的产出物的确是下一阶段问题形式的输入（总体阴性→是否有时点/负荷修饰；发现多牙延迟信号 + 拔牙数不平衡→是否由某 NOAC 或基线不平衡解释；多重检验后是否还显著）。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 4 | 新增资料对下一步有真实引导作用：阶段 1 只有分组/性别/年龄/主要终点，阴性结果与性别 p≈0.0027 的不平衡直接驱动阶段 2 去问「是否需要时点或手术负荷来解释」；阶段 2 追加 Early/Delayed、拔牙数、VAS 后同时暴露了「≥2 颗牙延迟出血 p≈0.0072」和「TXA 组拔牙数更多（3.06 vs 2.63）」两个互相冲突的解释，正好驱动阶段 3 的 NOAC 分层、CHADS-VASc 分层与按拔牙数 MH 分层；阶段 3 再追加 13 个终点和多组亚组，使多重比较校正成为必要而非形式。 | pack/stages/1/goal.md; pack/stages/1/public/data/README.md; pack/stages/2/goal.md; pack/stages/2/public/data/README.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 数据体量小（218 行，6/8/31 列），产物是脚本 + 证据 CSV + 报告，有限轮次内可完成，denominator 缺失（再次干预 TXA=105）也在 README 提示。但存在两处让 Agent 按题面做会给错数的缺陷：(1) 阶段 3 goal 明确要求在「多颗牙（≥2）」层内按 NOAC 种类分层，而 acceptance/reference 给出的 Rivaroxaban 5/38 vs 10/40 等分母合计正好是全部 106/112，即实为全人群分层——公开 CSV 中 ≥2 颗牙且服 Rivaroxaban 的仅 43 例，照 goal 做无法复现验收数字；(2) 阶段 3 goal 要求对「全部终点与全部亚组检验」做多重比较校正，acceptance 却固定为「13 个终点」+「9 个阶段 2 亚组」，未在公开说明中给出这 13/9 的清单，Agent 若把 NOAC/CHADS-VASc 分层也计入校正族，阈值和 Holm 校正结果必然与验收不符。 | pack/stages/3/goal.md; pack/acceptance.md; pack/private/reference.md; pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv |
| 验收条件可检查性 | 20 | 4 | 验收条目可直接机械化核对：每阶段必须的具体计数/百分比/p 值/RR/CI、需交付的至少 3 张证据 CSV 及对应脚本、必须区分的「人」与「次」统计方式、分母 105 的处理、以及必须避免的表述（不得写作个体临床建议）。我抽验了 MH 延迟出血 RR：按 1 颗牙 2/45 vs 1/55 与 ≥2 颗牙 5/61 vs 16/57 计算得 0.403，总体口腔出血得 0.883，与验收的 ≈0.40/≈0.88 一致；Bonferroni 0.05/13=0.00385 也自洽。 | pack/acceptance.md; pack/private/reference.md; pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv |
| 题目区分度 | 15 | 3 | 题目本身是特定公开 RCT（EXTRACT-NOAC, PLoS Med 2021、Zenodo 4621031）的二次分析，含该数据的特异陷阱（人数与次数统计方式不可混用、Early 与 Delayed 可并存、NOAC 剂量为字符串、再次干预 TXA 分母 105），与泛泛的统计练习题有区分度。但「复现主要终点 → 亚组/效应修饰 → 多重比较与探索性警示」是临床试验再分析类题包的通用骨架；本工作区看不到同批其他题包，无法确认它不是同骨架换数据集的复用。 | pack/task.md; pack/provenance.md; pack/stages/3/public/data/README.md; pack/stages/1/goal.md |

关键问题：
- [major] 阶段 3 goal 要求在「多颗牙（≥2）」层内做 NOAC 分层，但 acceptance 与 reference 的 NOAC 分层数字（Rivaroxaban 5/38 vs 10/40、Apixaban 2/29 vs 5/33、Edoxaban 0/21 vs 2/19、Dabigatran 0/18 vs 0/20）分母合计为全部分组 106/112，即实为全人群分层；公开 CSV 中 ≥2 颗牙且用 Rivaroxaban 者仅 43 例。按 goal 做必然与验收不符。（证据：pack/stages/3/goal.md 任务1「在「多颗牙（≥2）」层内，按 NOAC 种类分层检查延迟出血」；pack/acceptance.md「NOAC 分层延迟出血至少给出 Rivaroxaban（5/38 vs 10/40…）、Apixaban（2/29 vs 5/33…）、Edoxaban（0/21 vs 2/19）、Dabigatran（0/18 vs 0/20）」；pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv；建议：二者取一并对齐：或在 stage3 goal.md 中明确「NOAC 分层在总体人群（或同时报告全人群与 ≥2 颗牙层）」，或在 acceptance/reference 中改成 ≥2 颗牙层的 NOAC 数字并重算。）
- [major] 多重比较的「家族」定义不一致且未公开清单。阶段 3 goal 要求对「全部终点与全部亚组检验」校正，acceptance 固定为「13 个终点」和「9 个阶段 2 亚组」两族，并把阈值写死为 0.00385/0.00556、Holm 最小校正 p≈0.44/0.065。公开题面从未列出这 13 个终点与 9 个亚组，也未说明 NOAC/CHADS-VASc 分层不入校正族，Agent 照 goal 把分层检验也纳入就会得到不同阈值与结论。（证据：pack/stages/3/goal.md 任务3「对你在本阶段考察的全部终点与全部亚组检验做多重比较校正（Bonferroni 与 Holm 都算）」；pack/acceptance.md「13 个终点 Bonferroni 阈值 ≈ 0.00385…9 个亚组 Bonferroni 阈值 ≈ 0.00556」；pack/private/reference.md 列出的 13 终点与 9 亚组清单；建议：在 stages/3/goal.md 中显式给出待校正的终点列表与亚组列表（或说明「阶段 3 新终点 13 个为一族、阶段 2 的 9 个亚组为另一族，分层探索检验单列不纳入 Holm」），并把该清单同步到 acceptance.md。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我用独立的标准库脚本重算了阶段 1、2、3 的全部关键数值（主要终点 28/106 对 32/112，RR 0.925（0.600–1.424），Fisher p 0.7629；事件次数 46 对 85；性别女性 25/106 对 48/112，p 0.0027；年龄 74.79 对 72.70；阶段 2 的 10 行分层表、相关系数 0.071/+0.221/−0.087、拔牙数均值 3.06 对 2.63、≥2 颗牙 61/106 对 57/112；阶段 3 的 NOAC 四层、CHADS-VASc 两层、MH RR 0.403/0.883、13 个终点的计数、RR、p 与 Holm 最小校正 p 0.4377、9 个亚组的 Holm 最小校正 p 0.0647、Bonferroni 阈值、样本量约 58/组），除一处外全部与参考答案一致到四舍五入精度。唯一不符：参考答案写「次数比值 0.541（粗率比）」，0.541 实际是事件总次数之比 46/85；人均粗率比为 0.434/0.759=0.572，而参考答案同时引用的论文 rate ratio 0.57 对应的正是 0.572，因此 0.541 标注为「粗率比」是把口径标错了。此外 VAS≥4 的 CI 下限参考答案写 0.143，重算为 0.144（舍入差异）。 | pack/private/reference.md:9-10,16-27,37-58; pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv; pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv; pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv; audit/verify_reference.py |
| 引用可追溯 | 25 | 3 | 每条关键数字都能落到具体的 public CSV 列（例如 No. Oral Bleedings、Early Oral Bleeding (yes/no)；No. Oral Bleedings 的求和口径已显式写出；再次干预终点缺失值对应的分母 105 已在参考答案及 stage3 README 中标注）；阶段 3 的终点表逐行都能对应到 stage3 的同名列。不足在于：参考答案只用通配形式 `stages/{1,2,3}/public/data/EXTRACTNOAC_FAS_stage*.csv` 说明数据出处，逐条结论没有写明来源文件与列名，也没有注明分析所用的筛选条件（如 ≥2 颗牙、VAS 分层阈值）；参考答案还提到本包内不存在的 `verify_reference.py`（它只出现在 provenance 中），因此对读者来说，这个引用无法在本包内复现。 | pack/private/reference.md:5,10-11,16-27,42-56; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 重算确认：三阶段文件均为 218 行（列数分别为 6、8、31），分组 TXA 106 例、Placebo 112 例，与 provenance 一致；随访天数全部为 7 天；年龄范围 25–93；拔牙数范围 1–19，总体均值 2.84；VAS 取值 0–9；恰好有 1 名 TXA 受试者的再次干预字段为空，与 README 声明一致（分母为 105）；Early 与 Delayed 同时为 1 的有 16 例，两者的并集恰等于 Oral bleeding（0 例不一致）；No. Oral Bleedings>0 与 Oral bleeding=1 完全一致（0 例不一致）；每名患者恰好对应一种 NOAC 剂量字符串（0 例例外）。少数不足：CSV 没有患者 ID，行对齐只能靠按行比较 Study Arm 与 Age（我验证过三阶段逐行一致）来间接确认；阶段 1 有 69 行各字段完全相同，这是因为缺少 ID，不能算重复录入错误。 | pack/provenance.md:13-16; pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv; pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv; pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance 明确给出了论文 DOI（10.1371/journal.pmed.1003601）、Zenodo record 4621031 及其 concept DOI、数值型 CC-BY-4.0 许可（并注明取自 zenodo_record.json 的 metadata.license.id）、论文与数据集的绑定关系（PLoS 论文的 Data Availability 指向 Zenodo）、源文件大小与 SHA-256 校验值、派生规则与隐私说明，信息组合满足 CC-BY 署名要求。唯一局限是源文件本身不在只读包内，因此无法在本包内复核 SHA-256；不过这不属于题包内容的缺陷。 | pack/provenance.md:3-18; pack/task.md:3; pack/stages/1/public/data/README.md:3 |
| 不确定性与局限 | 10 | 4 | 参考答案如实说明：主要终点为阴性，点估计虽偏向保护，但 CI 跨过 1；亚组和次要终点的事件数少、CI 很宽；把探索性亚组与确证性结论明确区分开，并明确不把 Holm 校正后不显著的结果写成疗效；指出基线偶然不平衡（性别 p=0.0027，且 TXA 组拔牙数更多，方向会低估 TXA 的效应）；MH 分层的局限、VAS 不能作为创伤的替代指标、无法检验机制、NOAC 剂量为字符串因而未做剂量-反应分析、因无效（futility）提前终止与 7 天随访等局限，并给出了确证试验的样本量方向（约 58/组）。只有一处小瑕疵：参考答案把 MH 称为「未加权/粗分层结果」，但 MH 实际上按各层样本量加权，属于轻微表述不准。 | pack/private/reference.md:12,29-33,39,58-69; audit/verify_reference.py |

关键问题：
- [minor] 参考答案把「次数比值 0.541（粗率比）」当作粗率比，但 0.541 是事件总次数之比 46/85；按人均计算的粗率比（人均事件率比）为 0.434/0.759=0.572，而参考答案同时引用的论文 rate ratio 0.57 对应的是 0.572，因此此处标签与数值不匹配。（证据：重新计算得到：No. Oral Bleedings 合计 46 对 85（46/85=0.541），人均 0.434 对 0.759（0.434/0.759=0.572）；见 pack/private/reference.md:10 与 audit/verify_reference.py 输出。；建议：改为「事件总次数之比 46/85 = 0.541；按人均次数 0.434 对 0.759，粗率比 0.572，与论文 rate ratio 0.57 一致」。）
- [minor] 参考答案逐条结论没有标注来源文件、列名与筛选条件（只用通配形式说明数据出处），并且引用了本包内不存在的 verify_reference.py；这会影响报告写作和读者逐条核验。（证据：pack/private/reference.md:5 及 16-58 各行只写计数和 p 值；provenance.md:17 提到 verify_reference.py，但 pack 内没有这个文件。；建议：为每张表和每条结论补上「来源文件 + 列名 + 筛选条件」，并说明 verify_reference.py 不在本包中，或者把可直接运行的核验脚本附在题包内。）
- [minor] VAS≥4 延迟出血的 RR 95% CI 下限参考答案写 0.143，独立重算为 0.144（舍入差异）；参考答案把 MH 称为「未加权」，但 MH 实际按各层样本量加权。（证据：audit/verify_reference.py 的输出为 RR 0.433 (0.144-1.309)；reference.md:26 写 0.143；reference.md:39 写「未加权/粗分层结果」。；建议：把 CI 下限改为 0.144（或注明使用 z=1.96 的舍入口径）；把「未加权」改为「分层加权（MH）」。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "N=218，TXA 106 / Placebo 112",
      "reference": "TXA 106 / Placebo 112",
      "recomputed": "106 / 112，218 行（三阶段一致）",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "主要终点 TXA 28/106 (26.4%) vs Placebo 32/112 (28.6%)",
      "reference": "28/106 vs 32/112",
      "recomputed": "28/106 (26.4%) vs 32/112 (28.6%)",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "主要终点 RR 0.925 (95% CI 0.600–1.424)",
      "reference": "0.925 (0.600–1.424)",
      "recomputed": "0.925 (0.600–1.424)",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "主要终点双侧 Fisher p = 0.7629",
      "reference": "0.7629",
      "recomputed": "0.7629",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "事件次数 TXA 46 vs Placebo 85",
      "reference": "46 vs 85",
      "recomputed": "46 vs 85",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "人均次数 TXA 0.434 vs Placebo 0.759",
      "reference": "0.434 vs 0.759",
      "recomputed": "0.434 vs 0.759",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "次数比值 0.541（粗率比）",
      "reference": "0.541 标为粗率比",
      "recomputed": "46/85=0.541 为总次数比；人均率比 0.572（论文 0.57 对应 0.572）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "16 例患者早期和延迟均出血",
      "reference": "16",
      "recomputed": "16（Early=1 且 Delayed=1）",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "女性 TXA 25/106 (23.6%) vs Placebo 48/112 (42.9%)，Fisher p = 0.0027",
      "reference": "25/106 vs 48/112, p=0.0027",
      "recomputed": "25/106 (23.6%) vs 48/112 (42.9%), p=0.0027",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "年龄均值 74.79 vs 72.70",
      "reference": "74.79 vs 72.70",
      "recomputed": "74.79 vs 72.70",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "早期口腔出血 25/106 vs 27/112，RR 0.978 (0.609–1.573)，p 1.0000",
      "reference": "25/106 vs 27/112, RR 0.978, p 1.0000",
      "recomputed": "25/106 vs 27/112, RR 0.978 (0.609–1.573), p 1.0000",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟口腔出血 7/106 vs 17/112，RR 0.435 (0.188–1.007)，p 0.0520",
      "reference": "7/106 vs 17/112, RR 0.435, p 0.0520",
      "recomputed": "7/106 vs 17/112, RR 0.435 (0.188–1.007), p 0.0520",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟≥2 颗牙 5/61 vs 16/57，RR 0.292 (0.114–0.745)，p 0.0072",
      "reference": "5/61 vs 16/57, RR 0.292, p 0.0072",
      "recomputed": "5/61 vs 16/57, RR 0.292 (0.114–0.745), p 0.0072",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟 1 颗牙 2/45 vs 1/55，RR 2.444，p 0.5867",
      "reference": "2/45 vs 1/55, RR 2.444, p 0.5867",
      "recomputed": "2/45 vs 1/55, RR 2.444 (0.229–26.094), p 0.5867",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟 2 颗牙 0/14 vs 7/18，p 0.0105",
      "reference": "0/14 vs 7/18, p 0.0105",
      "recomputed": "0/14 vs 7/18, p 0.0105",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟≥3 颗牙 5/47 vs 9/39，RR 0.461 (0.168–1.262)，p 0.1485",
      "reference": "5/47 vs 9/39, RR 0.461, p 0.1485",
      "recomputed": "5/47 vs 9/39, RR 0.461 (0.168–1.262), p 0.1485",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "口腔出血≥2 颗牙 19/61 vs 24/57，RR 0.740，p 0.2532",
      "reference": "19/61 vs 24/57, RR 0.740, p 0.2532",
      "recomputed": "19/61 vs 24/57, RR 0.740 (0.457–1.197), p 0.2532",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "早期≥2 颗牙 17/61 vs 20/57，RR 0.794，p 0.4322",
      "reference": "17/61 vs 20/57, RR 0.794, p 0.4322",
      "recomputed": "17/61 vs 20/57, RR 0.794 (0.465–1.358), p 0.4322",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟 VAS≥4 4/60 vs 10/65，RR 0.433 (0.143–1.309)，p 0.1595",
      "reference": "4/60 vs 10/65, RR 0.433, p 0.1595",
      "recomputed": "4/60 vs 10/65, RR 0.433 (0.144–1.309), p 0.1595（CI 下限 0.001 舍入差）",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟 VAS≤3 3/46 vs 7/47，RR 0.438 (0.121–1.591)，p 0.3161",
      "reference": "3/46 vs 7/47, RR 0.438, p 0.3161",
      "recomputed": "3/46 vs 7/47, RR 0.438 (0.121–1.591), p 0.3161",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "拔牙数均值 TXA 3.06 vs Placebo 2.63",
      "reference": "3.06 vs 2.63",
      "recomputed": "3.06 vs 2.63",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "≥2 颗牙 TXA 61/106 (57.5%) vs Placebo 57/112 (50.9%)",
      "reference": "61/106 vs 57/112",
      "recomputed": "61/106 (57.5%) vs 57/112 (50.9%)",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "r(拔牙数,VAS)=0.071；r(拔牙数,口腔出血)=+0.221；r(VAS,口腔出血)=−0.087",
      "reference": "0.071 / +0.221 / −0.087",
      "recomputed": "+0.071 / +0.221 / −0.087",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "VAS=0 仅 2 例且均出血",
      "reference": "n=2 均出血",
      "recomputed": "n=2，均口腔出血",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "Rivaroxaban 延迟 5/38 vs 10/40，RR 0.526 (0.198–1.399)，p 0.2530",
      "reference": "5/38 vs 10/40, RR 0.526, p 0.2530",
      "recomputed": "5/38 vs 10/40, RR 0.526 (0.198–1.399), p 0.2530",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "Apixaban 延迟 2/29 vs 5/33，RR 0.455 (0.095–2.171)，p 0.4325",
      "reference": "2/29 vs 5/33, RR 0.455, p 0.4325",
      "recomputed": "2/29 vs 5/33, RR 0.455 (0.095–2.171), p 0.4325",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "Edoxaban 延迟 0/21 vs 2/19，p 0.2192",
      "reference": "0/21 vs 2/19, p 0.2192",
      "recomputed": "0/21 vs 2/19, p 0.2192",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "Dabigatran 延迟 0/18 vs 0/20，p 1.0000",
      "reference": "0/18 vs 0/20, p 1.0000",
      "recomputed": "0/18 vs 0/20, p 1.0000",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "CHADS-VASc ≤3（≥2 颗牙延迟）2/25 vs 9/24，RR 0.213 (0.051–0.888)，p 0.0181",
      "reference": "2/25 vs 9/24, RR 0.213, p 0.0181",
      "recomputed": "2/25 vs 9/24, RR 0.213 (0.051–0.888), p 0.0181",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "CHADS-VASc ≥4（≥2 颗牙延迟）3/36 vs 7/33，RR 0.393 (0.111–1.395)，p 0.1767",
      "reference": "3/36 vs 7/33, RR 0.393, p 0.1767",
      "recomputed": "3/36 vs 7/33, RR 0.393 (0.111–1.395), p 0.1767",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "MH 按拔牙数（1 vs ≥2）分层 RR：延迟 0.403，总体口腔 0.883",
      "reference": "0.403 / 0.883",
      "recomputed": "0.403 / 0.883",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "13 个终点的计数、RR 与 Fisher p（含再次干预 TXA 分母 105）",
      "reference": "见 reference.md:42-56 表",
      "recomputed": "13/13 行逐项一致；再次干预 4/105 vs 10/112，RR 0.427，p 0.1685",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "13 个终点的 Holm 校正后最小 adj p = 0.4377（非计划医疗接触），Bonferroni 阈值 0.05/13 = 0.00385，无一显著",
      "reference": "0.4377 / 0.00385 / 无一显著",
      "recomputed": "0.4377 / 0.00385 / 无一显著（最小原始 p=0.0337）",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "9 个阶段 2 亚组 Bonferroni 阈值 0.00556，Holm 最小 adj p = 0.0647（≥2 颗牙延迟）",
      "reference": "0.00556 / 0.0647",
      "recomputed": "0.00556 / 0.0647",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "安全性：非口腔出血 12/106 vs 24/112 p 0.0472；任何出血 33/106 vs 49/112 p 0.0689；血栓 0 vs 1；过敏 2 vs 2",
      "reference": "12/106 vs 24/112 p 0.0472 等",
      "recomputed": "全部一致（p 0.0472 / 0.0689 / 1.0000 / 1.0000）",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "确证试验样本量：28.1%→8.2%，双侧 α=0.05，80% power，每组约 58 例",
      "reference": "每组约 58 例",
      "recomputed": "合并方差正态近似每组 58 例（未合并方差法为 55 例）",
      "status": "matched",
      "source": "pack/private/reference.md:60"
    },
    {
      "claim": "阶段 3 README：每例仅一种非 0 NOAC；再次干预仅 1 名 TXA 缺失；Early/Delayed 并集=Oral bleeding",
      "reference": "README 声明",
      "recomputed": "0 例有多于或少于一种 NOAC 剂量；1 例 TXA 缺失；并集不一致 0 例",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "我仅能基于 pack 内的三份公开 CSV 进行核对；源文件 EXTRACTNOAC_FAS.xlsx 与 zenodo_record.json 不在包内，因此 provenance 中的 SHA-256、许可字段和论文 Data Availability 声明无法在本包内独立复核（只能核对 provenance 文本自身的内部一致性）。Fisher 精确检验、RR/CI、Pearson 相关、MH RR、Holm/Bonferroni 均由我自己用 Python 标准库实现并通过内部一致性检查，但没有和 scipy/statsmodels 做交叉验证。三阶段 CSV 没有患者 ID（pack 中也没有提供），跨阶段的行对齐只能按行比较 Study Arm+Age+结局一致性来间接确认（已验证一致），严格来说无法排除行序被重排而字段巧合相同的可能；另外，由于 Fisher 双侧精确检验对尾部区域的定义不同，p 值可能有极小差异（本处全部匹配到 4 位小数）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-f053f94c677a019197547c32b838da1956cf994bd21f245c54bc57cbb2c66740`
- 科研协作设计专家：`local-d29040ec12863b27da80dfe4661595eb816a117056ec7c8b44e8a4029595e1e5`
- 证据审计专家：`local-6f85f5025d27b624756bc5b7778bec6df9ab2deb8fd8873f44a9e9f992c77d9b`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
