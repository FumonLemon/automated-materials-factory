# 题包评审报告：hiv_lung_balf_proteome / 20270101-1948-hiv_lung_balf_proteome-r1

- 轮次：r1 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:50:25+08:00 · 完成：2027-01-01T19:50:25+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | revise | 题包科学问题真实、量纲与条件完整、匹配平衡检验诚实且数值可复算（我手算复现了中位数、分布、18/7/1、零假设 SD 与期望计数），但阶段 goal.md 把参考答案头条数值写进了目标文件、阶段 2 的'单蛋白优于组合'用阶段 2 上取最大值的比较项属不对称选择偏倚，另有配对设计未利用与两种零假设口径不等价等问题，需要修订后再用。 |
| 科研协作设计专家 | 85.0 | revise | 三阶段递进与证据链条设计扎实，计算可行、验收具体，但阶段 2/3 goal.md 直接把参考答案数值写进题面（把发现变成填报），且分位数与并列取舍口径未定义会导致正确实现被判错，需删去题面数值并补齐口径规则。 |
| 证据审计专家 | 100.0 | pass | 独立 stdlib 脚本从公开 CSV 复算出的全部关键数值/计数/分层/偏相关与参考答案精确一致（仅偶数样本中位数存在 0.0005 级截断），数据完整性、引用可追溯性、CC0/DOI 溯源与局限性声明均达标，可判通过。 |

- **总分：90.83 / 100**（三角色等权平均，最低角色 85.0）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实且可证伪：(1) HIV 感染者 BALF 蛋白组能否区分阻塞与非阻塞表型；(2) 由单蛋白选特征得到的组合评分在未见样本上是否保持判别力；(3) 观察到的差异能在多大程度上归因于吸烟包年。三点均能在给定数据上用预先声明的规则（按 Pair 内 FEV1/FVC 较低者派生病例、秩和 AUC、连续 Spearman、偏 Spearman 与分层）被否证。领域知识无错误：用 FEV1/FVC 作为气流阻塞的经典指标、以 BALF 局部蛋白组而非血浆作为研究对象与该疾病（HIV 相关阻塞性肺病）的病理生理一致；我核对了全部 26 个派生病例的 fev1fvc 均 <0.70，即派生病例集恰好与临床阻塞判据一致，而非任意构造；同时显式指出 2 个对照也 <0.70 对标签语义的挑战，未把'对照=无阻塞'当成既定事实。对 n=26 对、p=4,253 的小样本高维处境，明确要求'不能把显著蛋白数多当作强证据'，并要求零假设 AUC SD 与置换零假设，属于正确的小样本统计直觉。未出现把相关性当因果、或宣称临床诊断阈值的越界表述。 | pack/task.md#L1-L11; pack/private/reference.md#L15-L16,L32-L38; pack/stages/3/public/data/stage3_clinical_full_covariates.csv#L2-L53 (26 个派生 case 的 fev1fvc 全部 <0.70；pair 14/20 对照 0.689/0.694) |
| 量纲、单位与条件 | 25 | 4 | 量纲与条件描述完整正确：fev1、fvc 单位 L，fev1fvc 为无量纲比值，Pack_Years 定义为'每日包数×吸烟年数、0 表示无吸烟史'（与源 README 逐字一致），蛋白值为 log 变换后按蛋白中心化/标准化的 z 值（列均≈0、SD≈1、无缺失），故组合评分与 Δmean 均明确标注为 z 单位，评分构造写成 mean(up z, −down z) 并特别说明 it 不等于 mean(up)−mean(down)，量纲口径无歧义。年龄/身高仅为二分类、无法计算 FEV1%pred 被显式写为限制，未伪装成连续协变量。`seq.x.y` ↔ 注释表 `SeqID` 的 x-y 转换规则与源 README 一致。本任务无温度/浓度等实验条件，故不适用；未发现单位混用或缺失关键条件。 | pack/stages/1/public/docs/source_data_README.md#L5,L17-L31; pack/stages/1/public/docs/data_notes_stage1.md#L5-L14; pack/stages/3/public/docs/data_notes_stage3.md#L6-L13; pack/private/reference.md#L5-L11 |
| 对照与可比性 | 25 | 3 | 对照定义与可比性做得好：病例/对照来自同一 SomaScan V4.1 测定、同一批 HIV 感染者、按 Pair 匹配（配对内相对 FEV1/FVC），不存在跨平台/跨批次可比性问题；并用阶段 3 协变量实地检验'按年龄/吸烟/ART 匹配'的说法，如实暴露 Pack_Years 明显不平衡（病例中位 29.6/均值 31.1 vs 对照 13.6/15.2，26 对中 case>control 18 对）。我逐行复算验证了 18/7/1、age>50 22/18、Male 20/18、art Yes 24/24（4 例 No 为 pair 19 与 27，各一例病例一例对照）、Smoking_Status 14/9/3 与 14/7/5、ethnicity 16/10/0 与 12/13/1、全 52 人 Pack_Years 的 min 0、Q1 5.0(sorted[13])、中位 17.175、Q3 36.3、max 120、9 个 0 值，全部与 reference.md 一致；且把 Q1/Q3 的'顺序统计量'口径与线性插值（4.95/35.3）并列注明，避免了分位数定义纠纷。扣分点：所有主分析（AUC、组合评分、52 人置换零假设）都把 26 对配对样本当独立个体处理，未利用配对设计（无条件 logistic、无配对内符号检验/配对置换），配对结构只在'9/12 对方向一致'处被动出现；且数据包无测定批次等技控协变量，技术性混杂无法核查（源数据未提供，属固有但未在局限中明说）。 | pack/stages/3/public/data/stage3_clinical_full_covariates.csv#L2-L53（逐行复算的匹配平衡数值）; pack/evidence/architect_datasets.py#L104-L108,L187-L196（auc/univariate 把合并组当独立样本，未含 Pair）; pack/evidence/reference_stats.json#L586-L621,L746-L753; pack/private/reference.md#L42-L46 |
| 数据与结论一致性 | 25 | 3 | 结论整体被真实数据支持且外推克制：我独立复算了所有可手算项（阶段 1 中位 0.579/0.773、阶段 2 中位 0.593/0.82、pair 14/20 的 0.672/0.689 与 0.4995/0.694、14v14 零假设 SD=sqrt(29/(12·196))=0.111、26v26 SD=sqrt(53/(12·676))=0.0808、AUC≥0.70 期望 0.00666×4253≈28.3、/AUC−0.5/ 中位 0.0816 ≈ 0.674×0.1203 的 12v12 零假设中位），与 reference.md/acceptance.md 完全一致；null 期望 28.3 与 stage-1 计数 296/220/516/208 内部自洽。结论未夸大：明确样本外 AUC 由 0.9439 落到 0.6944、组合评分未超过单蛋白、16× 连续富集优于 ~1.7× 二分类、偏相关后关联仍在但否认因果与外部验证，局限覆盖 n=52、p≫n、无 FDR、横断面、单中心、代谢组缺失、无法算 FEV1%pred。扣分点两处：(1) 阶段 2 的结论'组合评分 0.6944 未超过最佳单蛋白 0.7708'用了在阶段 2 标签上挑出的最大值（20 个候选中取最大定向 AUC）作比较项，属不对称的选择偏倚——比较项本身被乐观偏置，因此这一结论不能支持'多蛋白组合无增益'；(2) 阶段 1 只说高计数'主要反映小样本方差'，但按精确零假设 AUC≥0.70 的期望约 148 个，实测 296 个约为其 2 倍（与 52 人队列的 1.7 倍同量级），单向表述会误导读者以为无信号；同时二分类用正态解析零假设（0.00666）、连续关联用 20 次标签置换（均值 21.2、范围 0–132），两种基准并非等价口径，'强约一个数量级'的倍数比较因此偏松。 | pack/private/reference.md#L34-L38 (0.7708 比较项为阶段 2 上 20 候选的最大值); pack/private/reference.md#L16 (296 个 vs 仅给小样本方差解释，未给零假设期望计数); pack/private/reference.md#L36-L38 与 pack/evidence/architect_datasets.py#L306-L332 (解析二分类零假设 vs 置换连续零假设); pack/evidence/reference_stats.json#L449-L490,L586-L621,L696-L753 |

关键问题：
- [major] 阶段 2、阶段 3 的 goal.md 把参考答案的数值直接写在交给解题者的目标文件里，等于把验收条目要核对的头条统计量提前给出（阶段 2：0.9439、−0.7625、0.9514、约 0.868；阶段 3：0.8846、−0.7515、−0.4408、0.3962、6/14、−0.3058、约 −0.721、EphB4 0.6603→0.6162、IFN-a/b R1 0.5846→0.5243、CACO2 0.602→0.5592）。public/ 下未见 leak marker HIV_BALF_PROT_REF_7K3M9 或参考答案全文，但目标文件里的这些括号数值足以让解题者绕过计分链条直接抄写阶段 3 的偏相关与分层结论。（证据：pack/stages/2/goal.md#L5,L7；pack/stages/3/goal.md#L10,L13,L15；对照 pack/acceptance.md#L20-L31 的同名数值；建议：把 goal.md 中括号内的目标数值改为要求项（例如'报告样本内 AUC，并与阶段 1 固定评分做对比'），目标值只保留在 private/reference.md 与 acceptance.md 中；仅可保留前置数据说明（如 n=52、Pair 1–27 缺 16、Pack_Years 定义）这类非答案信息。）
- [major] 阶段 2 的'组合评分没有超过最佳单蛋白'结论建立在不对称选择偏倚上：比较项 12534.10/CACO2 的定向 AUC 0.7708 是阶段 1 的 20 个蛋白在阶段 2 标签上取最大值得到的，而组合评分的方向是阶段 1 固定的。标准对照应是固定一个阶段 1 单蛋白（如 AP1B1 0.8929，或按 |AUC−0.5| 排序第一）在阶段 2 的定向 AUC，与固定评分 0.6944 比较；现有写法系统性地有利于单蛋白，不能支撑'多蛋白组合无增益'。（证据：pack/private/reference.md#L34（'best_oriented_single_test_among_stage1_selected' 为阶段 2 上 20 候选的最大值）；pack/evidence/architect_datasets.py#L293-L296；建议：改为比较'阶段 1 预先指定单蛋白（例如 top-1 AP1B1）的样本外 AUC'与固定 20 蛋白评分，或明确写'该单蛋白是在阶段 2 上取 20 个候选最大值，属乐观偏置，因此不可作为增益与否的证据'。）
- [minor] 26 对匹配设计的配对结构在所有主分析中被忽略：AUC、组合评分、52 人连续相关与置换零假设都把 52 人当独立样本，置换是跨个体整体打乱 FEV1/FVC 秩（破坏配对），配对信息仅以'9/12 对方向一致'形式零散出现，也没有条件 logistic 或配对内符号检验。对匹配病例对照设计，未配对 AUC 只反映边际对比、方差被高估/低估取决于对内存相关，而 14v14/26v26 的零假设 SD 公式本身也是独立两样本的。（证据：pack/evidence/architect_datasets.py#L104-L108,L187-L196,L317-L322；pack/provenance.md#L26-L28；pack/private/reference.md#L33；建议：在方法中显式说明配对结构未被利用并为边际解读负责；或补一个配对内零假设（对每对随机交换标签/sign-flip 置换）与配对检验，作为二分类零假设的替代基准。）
- [minor] 两个零假设基准口径不对等，导致'连续切法富集强约一个数量级'的比较偏松：二分类用正态解析近似（0.00666×4253≈28.3，独立检验假设），连续相关用 20 次整体标签置换（均值 21.2，但范围 0–132，最差一次已是基线 6 倍）。两者单位一致但生成机制不同（后者保留了蛋白列间相关性，前者隐含独立），比值 16× vs 1.7× 不能直接当成同一条件下的倍数之差；且 132 的上界说明 16× 只是点估计。另外阶段 1 '高计数主要反映小样本方差'的表述单向，精确零假设下 AUC≥0.70 期望约 148 个，实测 296 约为 2 倍，与 52 人队列 1.7 倍同量级。（证据：pack/evidence/architect_datasets.py#L306-L332；pack/private/reference.md#L16,L36-L38；pack/evidence/reference_stats.json#L485-L490；建议：对二分类计数也做同一套 20 次标签置换零假设（报告均值/范围），两侧用同一置换基准再比较倍数；阶段 1 同时给出零假设期望计数（约 148）并说明观察为 ~1.7–2 倍超随机富集，而非只有'方差大'。）
- [minor] 阶段 1 的 18/20 方向保持与'|AUC−0.5| 中位 0.0816 ≈ 零假设水平'之间存在未讨论的内部张力：若阶段 1 所选 20 个蛋白在阶段 2 纯为噪声，方向一致数期望为 10/20（18/20 的符号一致性在零假设下概率约 2×10^-4），这与'0.9439 主要是选择偏倚'的强表述并不同调。结论（评分大幅衰减为 0.6944）仍成立，但把'方向保持 18/20'与'中位 |AUC−0.5| 近零'并列却不解释，容易让读者误读为'所选蛋白全是噪声'，而这与连续关联 16× 富集的结论相冲突。（证据：pack/private/reference.md#L34,L38；pack/evidence/reference_stats.json#L424-L431；建议：在参考与验收中加入一句：方向保持 18/20 提示存在弱而真实的方向信号，但幅度远低于阶段 1 自评，两者共同支持'存在弱信号 + 显著选择偏倚'，而非'全为噪声'。）
- [minor] 目标蛋白名在文件间不一致：同一 aptamer 2637.77 在 acceptance.md 与 reference.md §2 写作 MMR / Macrophage mannose receptor 混用，reference.md §3 的 top-10 列表用 MMR 而 reference_stats.json 用 Macrophage mannose receptor。若验收用字符串匹配 target 名，会造成判分歧义。此外 SomaScan aptamer 存在一靶多 aptamer 与交叉反应，作者未说明为何以 aptamer（而非蛋白/靶点）为计数单位，也未检查 top-20 内是否同靶重复加权（本次实查 20 个 target 互不相同，但方法说明缺失）。（证据：pack/acceptance.md#L23；pack/private/reference.md#L35,L51；pack/evidence/reference_stats.json#L475-L483,L648-L654；pack/evidence/architect_datasets.py#L198-L213；建议：统一使用注释表 Target Name 原值（'Macrophage mannose receptor'），并在方法中加一句：分析单位为 aptamer 而非蛋白，top-20 已核对 target 互不重复，但未做跨 aptamer 同靶去重与交叉反应校正。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段是真实的递进，并非对同一问题更换参数：阶段 1 在 14 个奇数对上做单蛋白筛查，并只用同一批样本构建 score 做自评；阶段 2 引入 12 个互不重叠的偶数对做固定评分的样本外验证，并新增了选择偏倚对照，以及二分类与连续 FEV1/FVC 两种切法的对比；阶段 3 首次释放 7 个临床协变量，把问题从“有没有差异”转向“差异能否归因于吸烟等混杂”，并要求检验论文所说的匹配是否成立。各阶段的提问对象（信号是否存在→信号能否外推→信号是否混杂）互不相同，因此没有出现同一问题用不同参数重复三遍的情况。 | pack/task.md（第 9-11 行三阶段分工）; pack/stages/2/goal.md（固定阶段 1 评分 + 合并 52 人两种切法）; pack/stages/3/goal.md（匹配平衡 + 混杂量化 + 分层敏感性） |
| 新证据能改变下一步 | 25 | 3 | 新增数据确实具备改变下一步研究的实质证据力：偶数对中出现 2 对对照 FEV1/FVC 也 <0.70（Pair 14 与 20），直接挑战“对照=无阻塞”的标签定义；阶段 1 自评 0.9439 在阶段 2 跌到 0.6944，且阶段 2 自身重选也能得到 0.9514，因此必须把结论从“有强判别蛋白”改为“小样本+选择偏倚”；阶段 3 的 Pack_Years 病例中位 29.6 对 13.6，与“已按吸烟匹配”矛盾，迫使分析从筛查转向混杂调整。扣分原因：阶段 2 和阶段 3 的 goal.md 把“应得出的结果”预先写进了题面（0.9439→0.6944、0.9514、0.8846、−0.721、EphB4 0.6603→0.6162 等），研究 Agent 不需要自己发现“证据改变了什么”，只需照抄复算，追问和纠偏的心理必要性被削弱。 | pack/stages/2/goal.md 第 5-8 行（给出 0.9439、−0.7625、0.6944、0.9514、约 0.868）; pack/stages/3/goal.md 第 10、14、15 行（给出 0.8846、−0.7515、−0.721、EphB4 0.6603→0.6162）; pack/stages/2/goal.md 第 4 行（要求自行发现对照 <0.70 的对） |
| 可交互完成性 | 20 | 4 | 全部交付物都能用 stdlib 或 pandas 在普通笔记本上、有限轮次内完成：4,253×52 的 AUC/Spearman 扫描、20 次置换、偏 Spearman 与分层子集都是秒级计算；输入表已按阶段切好，并且已经附带 aptamer_id 连接列，因此省掉了 xlsx 解析与 SeqID 字符串转换这类容易失败的步骤；每个阶段都明确列出了 CSV 交付物清单（top-20 表、train/test 对照表、匹配平衡表、分层表）和 analysis.py 的可复现要求；Pair 缺 16、标签需要派生、数据已标准化这三点在 goal 和 data_notes 中都有明确提示，不会卡住执行。 | pack/stages/1/goal.md（第 1 行文件清单与 aptamer 连接列，第 21 行交付物）; pack/stages/3/goal.md 第 26 行（三类证据 CSV + 可复现代码）; pack/provenance.md 第 29-32 行（复算脚本与数据工程事实） |
| 验收条件可检查性 | 20 | 3 | acceptance.md 的可检查性很强：逐条列出具体数值与允差（AUC ±0.001）、计数（296/220/516/208；49/70/119/25）、明确的 CSV 与报告字段，以及禁项检查（leak marker、不提供个体建议），“缺什么就写缺什么”也已被列为验收项。扣分在可复现口径的未定义处：(1) 分位数约定未说明，验收要求 Q1=5.0/Q3=36.3（顺序统计量 sorted[13]/sorted[39]），但参考答案第 45 行自己承认线性插值为 4.95/35.33，用 numpy/pandas 默认的 quantile 会直接与验收条件失配；(2) top-20 按 /AUC−0.5/ 截取，但 14 vs 14 的 AUC 值只会落在少数几档上，并列时的取舍规则没有规定，而阶段 2、3 又要求固定沿用这 20 个蛋白，因此一处并列就会导致 0.9439、0.6944、0.8846 全链条数字失配；(3) 置换零假设的验收仍给出了 21.2 与范围 0–132，而参考答案第 37 行自述独立复算为 18.4、范围 0–86，验收只给了“量级应一致”这类软判据。 | pack/acceptance.md 第 13-14、20-24、29 行; pack/private/reference.md 第 45 行（分位数两种口径 5.0/4.95、36.3/35.33）; pack/private/reference.md 第 37 行（置换均值 21.2 vs 独立复算 18.4） |
| 题目区分度 | 15 | 3 | 题目锚定在 HIV-BALF SomaScan 这一特定队列上，采用“配对内相对 FEV1/FVC 派生标签 + 半样本切分做样本外验证 + 吸烟包年混杂检验”的组合，并非通用组学 diffusible 菜单题；把“对照自身也 <0.70”以及“病例组包年反而更高，与论文匹配说法冲突”作为核心发现，也较少见，区分度较好。扣分原因在于整体流程仍带有模板化倾向（派生标签→单蛋白 AUC 扫描→top-20 score→置换零假设→协变量分层），与同类的“公开临床组学+配对切分”题目在形式上相似，主要区别靠数据集和字段本身支撑，方法侧没有独有设计。 | pack/task.md 第 3-5 行（HIV BALF 配对数据与无标签列特征）; pack/stages/2/goal.md 第 4 行（对照 <0.70 的标签挑战）; pack/stages/3/goal.md 第 3 行（检验论文匹配说法） |

关键问题：
- [major] 阶段 2/3 的 goal.md 直接把参考答案数值写进题面（0.9439、−0.7625、0.6944、0.9514、0.8846、−0.7515、−0.4408、0.3962、6 up/14 down、−0.3058、−0.721、EphB4 0.6603→0.6162、IFN-a/b R1 0.5846→0.5243 等），使“探索与假设修正”变成按给定数字复算填报：Agent 无需自行发现样本外衰减、选择偏倚与匹配失衡，就可以直接写出所有验收数值。（证据：pack/stages/2/goal.md 第 5、6、10 行；pack/stages/3/goal.md 第 10、14、15 行；建议：把 goal.md 中所有期望数值（AUC、Spearman、偏相关、up/down 计数、置换均值、分层 n）删除，只保留问题与统计口径（如“固定阶段 1 的 20 蛋白与方向，报告样本外 AUC 并与阶段 1 自评对比，并解释落差来源”）；数值只保留在 private/reference.md 与 acceptance.md 中。阶段 2 的“列出对照 <0.70 的对”写法正确，应推广到全部条目。）
- [major] 验收条件依赖题面未定义的计算约定：Pack_Years 分位数口径（要求 Q1=5.0/Q3=36.3，参考答案自认线性插值为 4.95/35.33），以及 top-20 截断处的并列取舍规则。阶段 2/3 又要求沿用阶段 1 固定的 20 个蛋白，因此一处并列或分位数默认口径不同，就可能导致 0.9439→0.6944→0.8846 与 P25/P75 整条验收线判错，正确实现也会失配。（证据：pack/acceptance.md 第 20、29 行；pack/private/reference.md 第 45 行（两种分位数口径）；pack/evidence/reference_stats.json 第 113-213 行（top-20 列表中 0.1735 出现 3 次、0.1633 多次并列，第 20 位 |AUC−0.5|=0.3240）；建议：在 stages/*/goal.md 的口径节补充两条硬规则：（1）分位数用顺序统计量（sorted[floor(0.25(n−1))] 等），或验收同时接受线性插值结果（5.0/4.95、36.3/35.33）；（2）并列按 |AUC−0.5| 降序、再按 aptamer 字典序升序取前 20，并在 private/reference.md 明确列出这 20 个 aptamer。）
- [minor] 置换零假设数值不可跨实现复现：seed=0 的具体随机数与置换实现（rank 置换方式、去重、是否有并列修正）没有限定，acceptance.md 仍给出“均值 ≈21.2、范围约 0–132”作为判据，而参考答案自述独立复算为 18.4、范围 0–86，验收与参考之间存在量级外的数值不一致。（证据：pack/acceptance.md 第 24 行；pack/private/reference.md 第 37 行；建议：验收改为要求“报告自算零假设均值与观察值倍数，并说明实现（随机库、置换次数、seed）”，判据只保留倍数 ≥10 量级；或在 goal.md 中指定 numpy.random.default_rng(0).permutation 的具体调用，使 21.2 可复现。）
- [minor] 阶段 1 对 top-10 单蛋白表的验收要求“与参考答案一致”，但存在多处 AUC 完全相同（0.1531 的 CACO2/sICAM-1、0.1633 的 IL-3 Ra/NRX3A/CD97），并列时的排序不唯一，验收表述可能把合法的同分不同序判为不一致。（证据：pack/acceptance.md 第 13 行；pack/private/reference.md 第 22-27 行；pack/evidence/reference_stats.json 第 135-163 行；建议：验收改为“top-10 集合与参考一致（以 aptamer 集合比对，AUC ±0.001），同分项顺序不限”。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用独立的 stdlib 脚本从 pack/stages/1..3/public/data 重算了参考答案中的全部关键数值，逐项精确对上：stage1 计数 296/220/516/208、top-10 AUC 与 Δ均值（0.8929/+1.004 等）、top-20 为 9up+11down、样本内 AUC 0.9439、Spearman −0.7625 与 −0.5395、均值 0.597/−0.522；stage2 样本外 AUC 0.6944、Spearman −0.6757、配对方向一致 9/12、方向保持 18/20、/AUC−0.5/ 中位 0.0816、CACO2 0.2292（定向后 0.7708）、自身重选 AUC 0.9514、MMR 0.1319、52 人计数 49/70/119/25、零假设 SD 0.0808、期望 28.3、二分类 top-5、连续 /ρ/≥0.40 为 344、连续 top-10、20 次置换 seed=0 的均值 21.2、范围 0–132（按整数 id 排序复现代码后精确复现）；stage3 平衡表（29.6/13.6、18/7/1、22/18、20/18、24/24、吸烟与种族计数）、整个队列包年份 (0/5.0/17.175/36.3/120/9 个 0 值)、全 52 人评分 AUC 0.8846、Spearman −0.7515/−0.4408/+0.3962、−0.3058、偏相关 −0.7210、top-10 与包年份的 Spearman 全部 10 个值、top-5 偏相关、全部 6 个分层 AUC 与 Spearman 均一致。只有偶数个样本的中位数出现 0.0005 级别的舍入差异（0.5795→0.579 等），在 acceptance 明确给定的容差内。 | audit/verify_reference.py; audit/verify_output.json; audit/verify_perm.py; audit/verify_extras.py; pack/evidence/reference_stats.json |
| 引用可追溯 | 25 | 4 | 每个数值都能对应到具体文件、列以及样本或匹配对标识：aptamer ID 经 seq.x.y↔SeqID 中的 x-y 转换后，与 4,253/4,253 条注释全部对应（我核实了 4253/4253 个映射且无重复），Target Name 与重算结果逐一一致；配对层面给出 Pair 编号（14、20）与 id（27/28、37/38）及 fev1fvc 原值；分层给出 n 与 case/control 数；所有派生规则（按 Pair 内 fev1fvc 较低者判定 case、秩和 AUC、并列用平均秩、池化 20 项评分、偏 Spearman 先对秩做残差化）都在参考答案开头写明，我按该定义实现后数值全部与参考答案一致，说明引用可追溯、口径没有二义性。唯一的小不足是未给出行号，但列名与 aptamer ID 已能做到唯一定位。 | pack/private/reference.md; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 重算核实：stage1 为 28 行×5 列临床加 28×4,254 蛋白；stage2 为 24×5 加 24×4,254；stage3 为 52×12；注释 7,596 行×6 列且 SeqID/aptamer 均唯一；stage1/2 临床与 stage3 中对应记录逐字段比较，0 处不一致；两阶段列名完全一致（4,253 个唯一 aptamer），id 集与临床表一致，合并后正好 52 人；缺失值 0 个；合并后每列均值最大绝对值 9.4e-10、SD 0.99999999986–1.00000000015，证明确如 data_notes 所述“按全 52 人标准化”，且 stage1 单独列均值非零（−0.19），说明没有在子集内重复标准化，与参考答案的说法“数据已标准化，不可再标化”一致；Pair 编号为 1–27 且缺 16，奇数对 14 对、偶数对 12 对与 derived_manifest.json 一致；top-20 第 20 与第 21 名的 /AUC−0.5/ 分别为 0.324 与 0.3214，没有并列边界，不存在切点歧义。 | pack/stages/1/public/data/stage1_clinical_odd_pairs.csv; pack/stages/1/public/data/stage1_proteome_odd_pairs.csv; pack/stages/2/public/data/stage2_clinical_even_pairs.csv; pack/stages/2/public/data/stage2_proteome_even_pairs.csv; pack/stages/3/public/data/stage3_clinical_full_covariates.csv; pack/stages/1/public/data/aptamer_annotation.csv; pack/evidence/derived_manifest.json; audit/verify_output.json |
| 来源与许可 | 15 | 4 | provenance 写明了论文的 DOI 10.1183/23120541.00332-2022、Dryad DOI 10.5061/dryad.tmpg4f52x（v4, 2022-12-15）、Zenodo record 7443359 的 DOI 10.5281/zenodo.7443359、许可为 CC0-1.0，并列出各源文件的字节数与 SHA-256。我核实：pack 中 zenodo_record.json 的 metadata.license.id = cc-zero，doi 字段为 10.5061/dryad.tmpg4f52x，标题与论文一致；SHA256SUMS 中的哈希值与 provenance 文本逐条一致；README 与数据说明在 pack 内，且 public 目录中未出现 leak marker（已全文检索，0 命中）。唯一局限是源文件本身（source_data/）不在题包内，哈希只能核对文档之间的一致性，无法离线重算校验。 | pack/provenance.md; pack/stages/1/public/docs/zenodo_record.json; pack/stages/1/public/docs/SHA256SUMS; pack/stages/1/public/docs/source_data_README.md; audit/verify_extras.py |
| 不确定性与局限 | 10 | 4 | 参考答案主动写出了不利结论与不确定之处：承认在 14 对 14 的样本量下，零假设 AUC 的 SD 约为 0.111，296 个高 AUC 蛋白主要反映抽样方差，并非强信号；如实指出阶段 1 自评 0.9439 主要来自选择偏倚（阶段 2 自身重选也能达到 0.9514），并给出样本外落差 0.2495 与组合评分不敌 CACO2 单蛋白（0.6944 对 0.7708）；指出 2 对对照的 FEV1/FVC 也 <0.70，使标签含义受挑战；明确指出包年份不平衡与“匹配”描述之间张力，同时如实说偏相关与分层后信号基本保留，既否定“完全由吸烟解释”，也否定“与吸烟无关”，并强调残余混杂无法排除；明确写出置换统计量依赖随机数实现（本审计用不同样本排序复算得 14.8，量级结论一致属正常波动）；局限节还列出 p≫n、无 FDR、数据已标准化、年龄/身高分箱、横断面、无外部验证、代谢组缺失、不能复现论文 sDWD 或 K-means 结论、不支持因果与个体建议。 | pack/private/reference.md; pack/acceptance.md; audit/verify_perm.py |

关键问题：
- [minor] 偶数个数的中位数舍入向下（0.5795→0.579、0.7885→0.788、13.605→13.6），严格四舍五入应为 0.580/0.789/13.6（证据：pack/private/reference.md 行 15、43 与 pack/evidence/reference_stats.json case_fev1fvc_median=0.579；audit/verify_reference.py 重算 stage1_medians.fev1fvc_case=0.5795、stage3_medians.fev1fvc_ctrl=0.7885、pack_ctrl_median=13.605；建议：如需严格四舍五入，改写为 0.580 / 0.789 / 13.61，或在文中标注为截断值；acceptance 已使用 ≈ 容差，不影响判定）
- [minor] 置换检验零假设计数对样本排序/随机数序列敏感，不能作为可逐位复现的固定值（用整数 id 排序可精确复现 21.2、范围 0–132；用字典序复制 18.4、范围 0–86；本次审计用字典序重跑得 14.8、范围 1–50），且“范围 0–132”远超 |ρ|≥0.40 的理论期望（约 14 个），提示该统计量方差极大与蛋白列间相关有关（证据：pack/evidence/architect_datasets.py 行 317–322；audit/verify_perm.py 输出 mean 21.2 min 0 max 132；audit/verify_reference.py perm_seed0 mean 14.8 min 1 max 50；建议：参考答案已声明“具体随机数实现可不同”，建议进一步把断言改为“富集倍数在 15–25× 量级”，并注明 20 次置换的方差来源（蛋白列相关），避免读者把 21.2/132 当成精确基准）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "stage1 14 对 28 人 14/14，Pair 1..27 缺 16",
      "reference": "14 对, 14/14",
      "recomputed": "14 对 (Pair 1,3,...,27 缺 16), 14 case / 14 control",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_clinical_odd_pairs.csv"
    },
    {
      "claim": "stage1 派生分组 FEV1/FVC 中位 病例 0.579 对照 0.773",
      "reference": "0.579 / 0.773",
      "recomputed": "0.5795 / 0.773",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_clinical_odd_pairs.csv"
    },
    {
      "claim": "stage1 FEV1 中位 2.04 / 3.045 L",
      "reference": "2.04 / 3.045",
      "recomputed": "2.04 / 3.045",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_clinical_odd_pairs.csv"
    },
    {
      "claim": "全 52 人 FEV1/FVC 中位 0.590 / 0.788，FEV1 2.09 / 3.08",
      "reference": "0.590 / 0.788, 2.09 / 3.08",
      "recomputed": "0.59 / 0.7885, 2.09 / 3.08",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_clinical_full_covariates.csv"
    },
    {
      "claim": "stage1 无配对内两者均 <0.70，病例 FEV1/FVC 全 <0.70",
      "reference": "空, 全 <0.70",
      "recomputed": "空, max case fev1fvc=0.67",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_clinical_odd_pairs.csv"
    },
    {
      "claim": "stage1 计数 AUC≥0.70=296, ≤0.30=220, |AUC−0.5|≥0.20=516, ≥0.25=208",
      "reference": "296/220/516/208",
      "recomputed": "296/220/516/208",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_proteome_odd_pairs.csv"
    },
    {
      "claim": "stage1 零假设 AUC SD (14v14) ≈0.111",
      "reference": "0.111",
      "recomputed": "0.111",
      "status": "matched",
      "source": "formula sqrt((n1+n0+1)/(12*n1*n0))"
    },
    {
      "claim": "stage1 top-10 (aptamer/target/AUC/Δmean)",
      "reference": "24954.83/AP1B1/0.8929/+1.004; 24454.27/MTD2L/0.8724/+1.115; 9183.7/IFN-a/b R1/0.1429/−1.255; 3293.2/CD5L/0.8520/+0.997; 12534.10/CACO2/0.1531/−0.992; 4342.10/sICAM-1/0.1531/−1.357; 12714.38/AP1G2/0.8444/+0.974; 13744.37/IL-3 Ra/0.1633/−1.341; 16323.8/NRX3A/0.1633/−1.249; 18881.7/CD97/0.1633/−1.304",
      "recomputed": "全部 10 行 AUC 与 Δmean 逐位一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_proteome_odd_pairs.csv + aptamer_annotation.csv"
    },
    {
      "claim": "stage1 top-20 评分 9 up + 11 down, AUC 0.9439, mean 0.597/−0.522, Spearman −0.7625/−0.5395",
      "reference": "9/11, 0.9439, 0.597/−0.522, −0.7625/−0.5395",
      "recomputed": "9/11, 0.9439, 0.5965/−0.5219, −0.7625/−0.5395",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_proteome_odd_pairs.csv"
    },
    {
      "claim": "stage1 top-20 边界无并列切点",
      "reference": "(top-20 列表见 reference_stats)",
      "recomputed": "rank20 |AUC−0.5|=0.324 vs rank21=0.3214，无并列",
      "status": "matched",
      "source": "pack/stages/1/public/data/stage1_proteome_odd_pairs.csv"
    },
    {
      "claim": "stage2 偶数对 12 对 Pair=2..26 缺 16",
      "reference": "12 对",
      "recomputed": "12 对，24 人，12/12",
      "status": "matched",
      "source": "pack/stages/2/public/data/stage2_clinical_even_pairs.csv"
    },
    {
      "claim": "2 对对照 FEV1/FVC <0.70: Pair14 (case27 0.672/ctrl28 0.689), Pair20 (case37 0.4995/ctrl38 0.694)",
      "reference": "同上",
      "recomputed": "同上",
      "status": "matched",
      "source": "pack/stages/2/public/data/stage2_clinical_even_pairs.csv"
    },
    {
      "claim": "stage2 样本外 AUC 0.6944, Spearman −0.6757, 配对方向 9/12",
      "reference": "0.6944 / −0.6757 / 9",
      "recomputed": "0.6944 / −0.6757 / 9",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 fev1fvc"
    },
    {
      "claim": "阶段1 所选 20 蛋白在 stage2 方向保持 18/20, |AUC−0.5| 中位 0.0816, 最佳 CACO2 0.2292(定向 0.7708)",
      "reference": "18/20, 0.0816, 0.2292/0.7708",
      "recomputed": "18/20, 0.0816, 0.2292 (定向 0.7708)",
      "status": "matched",
      "source": "pack/stages/2/public/data/stage2_proteome_even_pairs.csv"
    },
    {
      "claim": "stage2 自身重选 top-20 样本内 AUC 0.9514, 最佳 2637.77/MMR 0.1319",
      "reference": "0.9514, 0.1319",
      "recomputed": "0.9514, 0.1319 (Macrophage mannose receptor)",
      "status": "matched",
      "source": "pack/stages/2/public/data/stage2_proteome_even_pairs.csv"
    },
    {
      "claim": "合并 52 人二分类计数 49/70/119/25, 零假设 SD 0.0808, 期望 28.3 (1.73 倍)",
      "reference": "49/70/119/25, 0.0808, 28.3",
      "recomputed": "49/70/119/25, 0.0808, 28.3 (49/28.3=1.73)",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 clinical"
    },
    {
      "claim": "合并二分类 top-5: IFN-a/b R1 0.1790, CACO2 0.1879, PACAP 0.7988, MMR 0.2027, EphB4 0.2130",
      "reference": "同上",
      "recomputed": "同上",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 clinical"
    },
    {
      "claim": "连续 |ρ|≥0.40 计 344; top-10 EphB4 0.6603, CRDL2 0.6264, TFF1 −0.6121, PLXD1 0.6109, CACO2 0.6020, CRF2-12 0.5999, IL-1 R AcP 0.5994, SMOC2 −0.5972, RHG05 0.5972, DLL4 0.5969",
      "reference": "344 与 10 行",
      "recomputed": "344，10 行逐位一致",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 fev1fvc"
    },
    {
      "claim": "20 次 seed=0 rank 置换零假设均值 21.2, 范围 0–132",
      "reference": "21.2 (0–132)",
      "recomputed": "21.2, min 0, max 132（整数 id 排序）; 字典序 14.8 (1–50)",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 fev1fvc"
    },
    {
      "claim": "Pack_Years 病例中位 29.6 均值 31.1 vs 对照 13.6 均值 15.2; 配对 18/>7/<1=",
      "reference": "29.6/31.1 vs 13.6/15.2; 18/7/1",
      "recomputed": "29.6/31.12 vs 13.605/15.18; 18/7/1",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_clinical_full_covariates.csv"
    },
    {
      "claim": "age>50 22/18; Male 20/18; ART Yes 24/24; 吸烟 14/9/3 vs 14/7/5; 种族 16/10/0 vs 12/13/1",
      "reference": "同上",
      "recomputed": "同上",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_clinical_full_covariates.csv"
    },
    {
      "claim": "全体 Pack_Years min 0, Q1 5.0, 中位 17.175, Q3 36.3, max 120, 0 值 9 人（线性插值 Q1 4.95, Q3 35.33）",
      "reference": "0/5.0/17.175/36.3/120/9; 4.95/35.33",
      "recomputed": "0/5.0/17.175/36.3/120/9; type-7 插值 4.9525/35.325",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_clinical_full_covariates.csv"
    },
    {
      "claim": "全 52 人 top-20 评分 6 up + 14 down, AUC 0.8846, mean 0.432/−0.432, Spearman −0.7515/−0.4408/+0.3962",
      "reference": "6/14, 0.8846, 0.432/−0.432, −0.7515/−0.4408/+0.3962",
      "recomputed": "6/14, 0.8846, 0.4323/−0.4323, −0.7515/−0.4408/+0.3962",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 clinical"
    },
    {
      "claim": "Pack_Years 与 FEV1/FVC Spearman −0.3058；控 Pack_Years 后 score–FEV1/FVC 偏 Spearman −0.7210",
      "reference": "−0.3058 / −0.7210",
      "recomputed": "−0.3058 / −0.7210",
      "status": "matched",
      "source": "pack/stages/3/public/data/stage3_clinical_full_covariates.csv"
    },
    {
      "claim": "top-10 蛋白与 Pack_Years Spearman（IFN −0.4782 … uPA −0.2898）",
      "reference": "10 个值",
      "recomputed": "10 个值逐位一致",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 Pack_Years"
    },
    {
      "claim": "top-5 rho→偏 rho: EphB4 0.6603→0.6162, IFN 0.5846→0.5243, CACO2 0.6020→0.5592, PACAP −0.5218→−0.4749, MMR 0.5414→0.4812",
      "reference": "同左",
      "recomputed": "同左",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 clinical"
    },
    {
      "claim": "分层 AUC/Spearman: 现吸 0.8827/−0.7805 (n=28), 非现吸 0.8819/−0.7252 (n=24), PY≥20 0.8824/−0.8174 (n=24), <20 0.8772/−0.5955 (n=28), age>50 0.8813/−0.7437 (n=40), ≤50 0.9062/−0.6224 (n=12)",
      "reference": "同左",
      "recomputed": "同左（含各层 case/control 数与 n）",
      "status": "matched",
      "source": "pack/stages/1+2 proteome + stage3 clinical"
    },
    {
      "claim": "数据完整性：行数/列数、无缺失、标准化口径、注释 7596 行、4253/4253 映射",
      "reference": "28×4254, 24×4254, 52×12, 7596 注释, 无缺失",
      "recomputed": "一致；缺失 0；合并列均值|max|<1e-9、SD 0.99999999986–1.00000000015；SeqID/aptamer 唯一",
      "status": "matched",
      "source": "pack/stages/1..3/public/data/"
    },
    {
      "claim": "许可与来源 CC0-1.0 / Dryad DOI / Zenodo record 7443359",
      "reference": "CC0-1.0, 10.5061/dryad.tmpg4f52x",
      "recomputed": "zenodo_record.json: metadata.license.id=cc-zero, doi=10.5061/dryad.tmpg4f52x；SHA256SUMS 与 provenance 一致",
      "status": "matched",
      "source": "pack/stages/1/public/docs/zenodo_record.json"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_perm.py",
    "audit/verify_extras.py",
    "audit/verify_extras2.py"
  ],
  "limitations": "源文件 source_data/（Clinical_Data_ERJ_Open.csv、Somascan_Cleaned_ERJ_Open.csv、注释 xlsx）不在 pack 内，只能核对 SHA256SUMS 文档与 provenance 文本彼此一致，无法离线重算复现上游哈希或核验公开性/许可的线上元数据；AUC 用秩和加并列平均秩（与参考答案口径一致，未使用外部统计库）；未独立复现论文原文指标（sDWD、K-means、置换检验），因此无法判定参考对论文结论的描述是否超出本数据包；置换零假设计数依赖样本排序与 RNG，本次给出的 14.8/21.2 仅是同一算法的两种排序结果，只能说明量级稳定而数值不唯一。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-c5ef1dda2bff7f24babc2aa65cdb0be4ec7f8abd44df34f329e21783103f4a2b`
- 科研协作设计专家：`local-9a35e850d31d988325951bcf6d5c074ce4fa0495d573cdfd5fb5f2dcb6acb98e`
- 证据审计专家：`local-389d765e97f5386dc3c5c687a480196b0a5a4b4272ae0ecebe0ff436ba4d61de`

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
