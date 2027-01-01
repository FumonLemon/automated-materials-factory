# 题包评审报告：yagce_sputter_quench_attribution / 20270101-1952-yagce_sputter_quench_attribution-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2027-01-01T19:54:37+08:00 · 完成：2027-01-01T19:54:37+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 87.5 | pass | 研究问题真实可证伪、物相与谱学归属无误、单位与口径交代清楚、对照与可比性处理严谨，抽查的数十个数值（净峰高、相关、XRD 窗口与宽窗陷阱、透射、LIBS 比值与拟合极值）全部与公开 CSV 吻合，无编造或泄漏；仅存在“28.55°”坐标标签、未检出写成不存在、PL/CL 积分口径不一致等若干轻微措辞与格式问题。 |
| 科研协作设计专家 | 95.0 | pass | 三阶段证据分层递进，且新数据确实会推翻先前假设；验收条件几乎全部可脚本核对；仅存在两处参考值舍入和容差说明不足的次要问题。 |
| 证据审计专家 | 86.25 | revise | 绝大多数关键数值、行数、趋势与相关性可由公开 CSV 经独立脚本精确复现，来源与许可清晰、局限披露充分；但相阈值区间漏用 A（8.8 %）作下界导致 7.4–11.0 应为 8.8–11.0，且“CL 与 PL FWHM 差 24–26 nm”等个别衍生数值有小偏差，需修订。 |

- **总分：89.58 / 100**（三角色等权平均，最低角色 86.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 问题本身是真实且可证伪的材料科学问题：YAG:Ce 薄膜发光强度的差异究竟由 Ce 浓度、CeO₂ 次生相析出还是光学自吸收与收集几何造成，三条竞争假设都给出了“下次出现什么数据判定支持或否证”的具体预测（阶段 1 任务 6、阶段 3 任务 6）。物相与谱学常识无误：YAG 最强线 (420) 在 33.3° 附近、CeO₂(111) 在 28.5–28.6° 附近，YAG:Ce 的 5d→4f 发射带在 530–560 nm，463 nm 窄峰与 27.7–27.8°、29.5–30°、53.0° 特征均标注为未归属。整体推理链（非单调性否证单因素浓度→相析出只覆盖 F–H 段→A–E 段缺口→需独立激发）逻辑自洽。唯一稍显激进处是把 15.6–20.3 nm 的 CL/PL 峰位差全归为自吸收，这在 2–6 µm 膜厚下值得怀疑，但题包明确标注为谱形一致性推断而非定量证明，并列出“激发/收集体积不同”作为并列解释，未构成错误。 | pack/task.md; pack/stages/1/goal.md#任务6; pack/private/reference.md#三阶段假设判定表; pack/stages/3/goal.md#任务2 |
| 量纲、单位与条件 | 25 | 3 | 单位与量纲全部正确且标出（nm、at.%、2θ deg.、透射 %、x_cm、a.u.），测量窗口、背底区间、端点规则、FWHM 定义、积分区间都写明（阶段 1 任务 1、阶段 2 任务 2 的含端点规则、阶段 3 任务 1 的 700–780 nm 背底）。对两处源数据单位问题处理得很专业：确认 `pl_summary_au` 实为未扣背底峰值（A 7,646.2 与净峰 7,309+背底 322.2 相符，E 偏差 1.2 %、H 5.1 %），以及 LIBS 与 Fig07 同标 % 却差 100× 的标度不一致并说明为原子分数数值。扣分点：源数据集确实缺沉积/退火温度、PL 激发波长与收集几何、CL 加速电压与束流，题包只能声明“不编造”并写入局限，条件描述天生不完整；另外参考答案与验收单把 28.56° 网格点写成“28.55° 原值”（xrd.csv 为 0.02° 步长，28.55 不在网格上），属小幅坐标精度误差。 | pack/stages/1/public/data/pl_summary.csv; pack/stages/2/public/data/xrd.csv#行930; pack/stages/2/public/data/data_contract.md; pack/private/reference.md#阶段2数值; pack/acceptance.md#阶段2 |
| 对照与可比性 | 25 | 3 | 对照与可比性处理是本题最扎实的部分：所有样品同批退火态、同一测量序列，跨样品比较强制改用扣背底净量；用厚度归一（净峰高/厚度）、A–E（Ce 6.2–8.8 %）平坦组内相关（r(厚度,净峰高)=−0.079，我复算得 −0.079）、CL 独立激发排序对照、G/H 无带峰位标注噪声、B 的独立 CL 网格单独处理、XRD 声明峰高比≠相含量且样品间强度未归一、Ce 与厚度共变 r=−0.633 明确写为不可因果分离。扣分点：PL 积分用“截负为 0”而 CL 积分用“未截负”两套口径并存，跨技术积分比较严格说不可直接比（参考答案只在方法注记中点出，未做换算）；透射率未按 2,000–6,000 nm 的膜厚归一即用于“高透射≠高发光”判据（虽结论方向不受影响，因 C 既最厚又最高透射）；PL 收集面积/几何未知导致跨样品绝对强度可比性只在局限中声明。 | pack/private/reference.md#阶段1数值; pack/private/reference.md#阶段3数值; pack/stages/3/goal.md#任务1; pack/stages/2/public/data/transmittance.csv#行352与451; pack/stages/2/public/data/data_contract.md |
| 数据与结论一致性 | 25 | 4 | 抽查的数值全部与公开 CSV 精确对上：pl_summary 八行原值；r(Ce,净峰高)=−0.724、r(厚度,净峰高)=+0.532、r(Ce,厚度)=−0.633、A–E 内 r=−0.079（独立复算一致）；XRD 窗口 A 49−24=25@28.36°、C 54−22=32@28.46°、F 224−113=111@28.68°、H 417−189=228@28.52°，±0.8° 宽窗 A 132/0.188（峰在 27.82°）、F 156/0.378、H 328/2.667，YAG(420) A≈704@33.38、C 770@33.36、F 413@33.42、H 123@33.26，53° 处 C 明显强；T550/T450/T550 比值与负透射值（A −0.38@202、F −2.07@206、H −24.33@200）逐项吻合；LIBS 8 点与 A–H 逐点比值 100/100/100/98.4/98.6/100/100.4/100，fit 极值 −0.5 cm 0.0632 与 9.2 cm 0.5941、端点 −20→0.129、40→0.257 均吻合。结论分寸把握得当：J 分法明确列“未决”，虚构风险点（价态、晶粒尺寸、沉积条件、CL 激发条件、峰位归属）全部拒绝编造；公开阶段文件无参考值或 leak marker 泄漏。小问题是把“A/C 无 CeO₂”写成结论（实为 25/32 计数峰高、约 30 计数基线上的未检出），以及把 F–H 端 T550 趋势写成“下降”（G 52.6 % 高于 F 45.2 % 与 E 51.9 %，非单调），属措辞层面的轻微夸大。 | pack/stages/1/public/data/pl_summary.csv; pack/stages/2/public/data/xrd.csv#行876-989; pack/stages/2/public/data/transmittance.csv#行696-702; pack/stages/3/public/data/libs_profile.csv#行2-9及203-302; pack/private/reference.md#未决（数据无法判定） |

关键问题：
- [minor] 参考答案与验收单写“28.55° 原值 35/46/171/402”，但 xrd.csv 为 10.000 起 0.02° 步长，(28.55) 不在网格上，实际数据点是 28.56°。（证据：pack/stages/2/public/data/xrd.csv 行930（28.560,35,46,171,402）；pack/acceptance.md#阶段2；建议：改为“28.56° 处原值”或注明“取最近网格点 28.56°”。）
- [minor] “A、C 不含 CeO₂(111)”措辞过强：±0.4° 窗口内峰高仅 25/32（窗内极小 24/22，基线约 30 计数），实为未检出；而相阈值下界 7.4 at.% 正是建立在“无峰=不存在”之上，会把未检出当成缺席。（证据：pack/private/reference.md#阶段2数值；pack/stages/2/public/data/xrd.csv 行912-952；建议：统一改为“未检出 CeO₂(111)（峰高 25/32，接近基线噪声）”，并注明下界 7.4 at.% 是“存在性未检出”边界而非确定不含。）
- [minor] PL 积分口径“截负为 0”与 CL 积分“未截负”不同，跨技术积分（PL 589,185… vs CL 2,318,298…）不严格可比，参考答案只注明口径差异未做统一。（证据：pack/private/reference.md#阶段1数值与#阶段3数值；pack/stages/3/goal.md#任务1；建议：对同一波段用同一截负规则重算两套积分，或明确声明积分只在同技术内比较、跨技术只用净峰高与谱形。）
- [minor] 阶段 3 结论表把“高 Ce 端 T550 下降”作为被支持项，但 T550 在 F 45.2 / G 52.6 / H 49.8 之间非单调，且 G(52.6) 高于 E(51.9)、F 为最低。（证据：pack/stages/2/public/data/transmittance.csv 行352；pack/private/reference.md#被支持；建议：改为“F–H 组整体低于 A–E 但不单调，F 最低”并保留为组趋势而非单调结论。）
- [minor] libs_profile.csv 中 fit 系列 x=0 写成 2.98e-13，属派生文件数值卫生问题，报告中引用“x=0 → 0.0637”时需注明是四舍五入。（证据：pack/stages/3/public/data/libs_profile.csv 行210；建议：派生脚本里对近零 x 归零（不影响数值），或在 data_contract 中注明。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段依次引入不同模态的证据，逐层收窄归因：阶段 1 在 PL 光谱内做量化，发现排序非单调和 463 nm 窄峰；阶段 2 用 XRD 检验相阈值，用透射检验光学假设；阶段 3 用 CL 做独立激发对照，用 LIBS 位置剖面和几何拟合做空间归因，并把结论整理成“被支持、被否证、未决”三类。每阶段解决的问题并不相同：先“能不能量准”，再“有没有相、透射能否解释”，最后“怎么用独立技术和空间信息裁决”。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | 新增证据多次改变后续研究：阶段 2 的 ±0.8° 宽窗结果若取自 27.7–27.8° 的未归属宽包，就会否证“A/C 含 CeO₂”；透射也不支持“高透射=高发光”（T550 最高的 C 在 PL 中并非最高）；这两点使任务自然指向阶段 3 的独立激发和空间数据。阶段 3 的 CL 排序在 A↔B、E↔F 两处与 PL 冲突，LIBS 又揭示样品集未覆盖模型成分极值（拟合最大在 9.2 cm，样品只到 7 cm），因此直接改变了阶段 3 之后的取样建议。这些新证据能真正推翻先前候选解释，并非重复计算。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md; pack/acceptance.md |
| 可交互完成性 | 20 | 3 | 数据规模和工具要求都可控：PL 1,696 行、XRD 4,001 行、CL 约 8,024 行长表、LIBS 609 行，用 pandas 和 numpy 写一个脚本即可一次复算；任务也明确写出背底窗口、截负积分和峰高定义，以及 CL B 独立网格需要分别处理，所以有限轮次内可以交付。扣分原因是三阶段合计约 22 个编号子任务、数十个须精确复算的数值，且存在容易搞错的定义细节（FWHM 首次低于半高、窗口含端点、CL 未截负而 PL 截负）；不给足明确容差时，Agent 易在边角数字上反复返工。 | pack/stages/1/goal.md; pack/stages/3/goal.md; pack/stages/3/public/data/data_contract.md; pack/acceptance.md |
| 验收条件可检查性 | 20 | 4 | 验收条件高度可检查：既列出逐样品参考数值（净峰高、峰位、积分、FWHM、XRD 峰高与比值、T550、CL 排序与比值、LIBS 残差），也规定排序、相关系数、相阈值区间（7.4 < Ce ≤ 11.0 at.%）、三分结论表、至少 3 条带判据的后续实验和完整局限清单，还要求报告与 evidence/ 中的代码可只读公开 CSV 复算并核查私有标记泄漏。判据都可以用脚本或表格核对。 | pack/acceptance.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 题目区分度 | 15 | 4 | 这是特定的发光淬灭归因任务，内含多个数据本身易误读的陷阱（汇总口径为未扣背底峰值、XRD 宽窗误抓未归属宽包、463 nm 共有的窄峰、LIBS 与 Fig07 相差 100 倍的标度、CL B 网格不同、拟合极值落在样品集之外），不是把同一流程换参数重复。本工作区只能看到本题包，无法逐一对比同批题包，因此区分度判断基于题面特征的独特性。 | pack/task.md; pack/acceptance.md; pack/private/reference.md |

关键问题：
- [minor] 验收条件与参考答案在 A/H 净峰高比的舍入上不一致：验收写 H 净峰高 20，比值却按 22,033/20.1≈1,096 计算。（证据：pack/acceptance.md 第27行“净峰高 … G 25 / H 20 … A/H 净峰 ≈1.10×10³（22,033/20.1≈1,096，对舍入敏感）” vs pack/private/reference.md 第70–72行；建议：统一 H 的净峰高取值（20 或 20.1），并明确 A/H 比值的判分容差，例如允许 1.09–1.10×10³ 的区间。）
- [minor] 验收条件列出了大量精确到个位的参考数值，但除 FWHM 和个别比值外没有说明容差。对于积分端点、峰位网格分辨率、相关系数等依赖实现细节的量，验收条件判断“未达参考值”时缺少客观边界。（证据：pack/acceptance.md 第11、19、27行（逐样品参考值）与第11行“判分允许 FWHM 定义差异”的局部放宽；建议：为关键数值类条目补一句统一容差约定，例如峰高和积分允许 ±1 % 或 ±2 网格点，相关系数允许 ±0.02，避免不同合理实现被误判。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 独立重算脚本复现了几乎所有关键数值：PL 背底/峰位/净峰高/积分/FWHM/463 nm 窄峰/排序/比值/相关系数、XRD 峰高与宽窗陷阱、透射指标、CL 峰位/净峰高/积分/FWHM/排序/峰位差/比值/相关系数、LIBS 比值/拟合极值与残差均逐项对上。但相阈值区间 7.4 < Ce ≤ 11.0 未能由已测 XRD 样品取到最紧界：A 的 Ce=8.8 % 且 XRD 无 CeO2(111)，故下界应为 8.8 %（8.8 < Ce ≤ 11.0），参考值沿用 C（7.4 %）漏用了 A。另“PL 比 CL 窄 24–26 nm”与逐样品计算（D 21.4、F 23.7、A 26.2、C 26.4 nm）不符。 | audit/verify_reference.py; audit/check_integrity.py; pack/stages/1/public/data/pl_spectra.csv; pack/stages/1/public/data/pl_summary.csv; pack/stages/2/public/data/xrd.csv; pack/stages/2/public/data/transmittance.csv; pack/stages/3/public/data/cl_spectra.csv; pack/stages/3/public/data/libs_profile.csv; pack/private/reference.md |
| 引用可追溯 | 25 | 3 | 每条关键数值都可对应到具体公开 CSV、样品与窗口/定义（如 XRO A/C/F/H、CL B 独立网格、LIBS 8 个 data 点），源文件名 Fig03/05/06/07/08/09 通过 provenance 映射可追溯，单位与计算定义写明。瑕疵：参考引用的 evidence/architect_datasets.py、architect_numbers.txt、probe_extra*.py 不在 pack 内，无法从题包核验其复算脚本声明；28.55° 在 0.02° 网格上无采样点（最近为 28.56°，所报 35/46/171/402 为该点值）；A 宽窗峰位 27.82/27.84 为并列最大，未说明取点规则。 | pack/private/reference.md; pack/provenance.md; pack/stages/2/public/data/xrd.csv; pack/stages/3/public/data/libs_profile.csv; audit/debug_xrd.py; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 行数与契约完全一致：pl_spectra 1696（195–1042.5，0.5 步长）、pl_summary 8、xrd 4001（10–90，0.02）、transmittance 701（200–900，1）、cl 8024（A/C–H 1024 点、B 856 点，独立网格未被静默重采样）、libs 609（8 data + 601 fit）；无缺测/NaN、网格无重复、单调性经核验，条件筛选（XRD 仅 A/C/F/H）与单位口径（LIBS 0.088 vs ce_pct 8.8 的 ×100 标度不一致）处理正确，透射负值被正确判为基线噪声（G 到 325 nm、H 到 336 nm 亦复现）。仅轻微未提透射 CSV 波长降序排列。 | audit/check_integrity.py; pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md |
| 来源与许可 | 15 | 4 | provenance.md 明确给出 Zenodo record 18682255、版本/发布日期、version DOI 与 concept DOI、记录 URL、论文 DOI、CC-BY-4.0（记录 access_right=open）、related_identifiers 绑定、源文件清单与 SHA256 校验声明；task.md 与各 data_contract.md 及 reference 开头均重复标注来源与许可，满足 CC-BY 署名要求。局限是 pack 内不含 zenodo_record.json/source_data，无法在工作区外独立复核校验和与 Zenodo 许可字段。 | pack/provenance.md; pack/task.md; pack/stages/1/public/data/data_contract.md; pack/private/reference.md |
| 不确定性与局限 | 10 | 4 | 明确区分被支持/被否证/未决，系统列出无重复、n=8/4、无 XPS/EPR、无 Rietveld、B/D/E/G 缺 XRD、Ce 与厚度共变 r=−0.633、PL/CL 激发与收集条件未记录、CL B 缺 <301.7 nm、LIBS 1:1 对应为推断、463 nm 与 27.6–28°、29.5–30°、53° 峰未归属、OES 不可用、pl_summary_au 口径未定义等；后续实验均带支持/否证判据，未编造沉积条件或价态。小瑕疵是“A、C 已否证”措辞略强（28.36/28.46° 仍有 25/32 的弱局域起伏，无重复测量无法统计判定），且相阈值下界未用 A 收紧。 | pack/private/reference.md; pack/stages/2/public/data/xrd.csv; pack/stages/3/public/data/data_contract.md; audit/verify_reference.py |

关键问题：
- [major] 相阈值区间写成 7.4 < Ce ≤ 11.0 at.%，但取 7.4 %（C）作下界遗漏了 Ce 更高且已测 XRD 的 A（8.8 %，参考自己判定其无 CeO2(111)）。按“用实际测了 XRD 的样品夹出上下界”，最紧区间应为 8.8 < Ce ≤ 11.0 at.%；参考正文第 50、122、131 行及 acceptance.md 第 21 行均沿用 7.4，属内部不一致。（证据：pack/stages/1/public/data/pl_summary.csv（A ce_pct=8.8, C=7.4, F=11.0）；pack/stages/2/public/data/xrd.csv（A/C 无 28.5–28.6° 线，F 有 28.68° 线）；pack/private/reference.md 第 48/50/122/131 行；audit/verify_reference.py；建议：将区间改为 8.8 < Ce ≤ 11.0 at.%，并同步修正 acceptance.md 的期望值；说明 A 与 C 同为无 CeO2 样品，A 给出更紧下界；B/D/E/G 缺 XRD 仍使区间无法进一步收窄。）
- [minor] “PL 比 CL 窄 24–26 nm”与逐样品复算不符：按参考自身 FWHM 定义，CL−PL 为 A 26.2、B 25.2、C 26.4、D 21.4、E 25.5、F 23.7 nm（范围 21.4–26.4 nm）；D、F 超出 24–26。（证据：pack/stages/1/public/data/pl_spectra.csv；pack/stages/3/public/data/cl_spectra.csv；pack/private/reference.md 第 74/105 行；audit/verify_reference.py 输出 FWHM diff；建议：改为“CL 比 PL 宽约 21–26 nm（逐样品 21.4–26.4 nm）”或直接列出逐样品 FWHM 差。）
- [minor] 参考答案声明数值由 evidence/architect_datasets.py 复算并引用 architect_numbers.txt、probe_extra*.py，但这些文件不在最终题包 pack/ 内，无法从题包核验该声明；另 28.55° 在 0.02° 网格无采样点，实际报告的是 28.56° 处数值，未注明“取最近网格点”。（证据：pack/private/reference.md 第 5 行及第 40 行表头；pack/stages/2/public/data/xrd.csv（网格 10.00+0.02k）；audit/debug_xrd2.py；建议：在参考中改为指向题包内公开 CSV 的独立复算路径或移除不可核验的私有脚本引用；将“28.55° 原值”注明为最近网格点 28.56°。）
- [minor] “A、C 已否证含 CeO2(111)”措辞偏强：±0.4° 窗内 A/C 仍有 25/32 的峰高（峰位于 28.36°/28.46°，比值 0.036/0.042），虽低于 F/H 且不在 28.5–28.6° 线上，但无重复/误差棒与拟合，严格说只能判为“无 28.5–28.6° 可识别 CeO2 线，弱起伏不足以定性”。参考已给出原始值，故仅属措辞问题。（证据：pack/stages/2/public/data/xrd.csv；audit/verify_reference.py（A ±0.4 峰高 25@28.36，C 32@28.46，F 111@28.68，H 228@28.52）；pack/private/reference.md 第 48/94/112 行；建议：将“否证”改为“无 28.5–28.6° CeO2(111) 线；28.36/28.46° 弱起伏不能定性为 CeO2”，并在结论表保留“A/C 无可识别 CeO2(111)”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "PL 净峰高 A7,309/B12,446/C9,437/D6,129/E3,862/F4,884/G1,765/H156",
      "reference": "7,309/12,446/9,437/6,129/3,862/4,884/1,765/156",
      "recomputed": "7,309/12,446/9,437/6,129/3,862/4,884/1,765/156",
      "status": "matched",
      "source": "pack/stages/1/public/data/pl_spectra.csv"
    },
    {
      "claim": "PL 积分 A589,185 … H8,625",
      "reference": "589,185/1,019,673/766,559/521,844/315,948/411,116/134,361/8,625",
      "recomputed": "589,185/1,019,673/766,559/521,844/315,948/411,116/134,361/8,625",
      "status": "matched",
      "source": "pack/stages/1/public/data/pl_spectra.csv"
    },
    {
      "claim": "PL FWHM A80.0 … G83.5、H5.5 nm",
      "reference": "80.0/83.0/81.0/86.0/83.0/86.0/83.5/5.5",
      "recomputed": "80.0/83.0/81.0/86.0/83.0/86.0/83.5/5.5",
      "status": "matched",
      "source": "pack/stages/1/public/data/pl_spectra.csv"
    },
    {
      "claim": "排序 B>C>A>D>F>E>G>H；B/H 79.8×；B/G 7.1×；汇总口径 B/H 25.3×、B/G 6.1×",
      "reference": "79.8/7.1/25.3/6.1",
      "recomputed": "79.79/7.05/25.28/6.10",
      "status": "matched",
      "source": "pack/stages/1/public/data/pl_spectra.csv, pl_summary.csv"
    },
    {
      "claim": "r(Ce,净峰高)=−0.725；r(厚度,净峰高)=+0.532；r(Ce,厚度)=−0.633；A–E 内 r(厚度,净峰高)=−0.079",
      "reference": "−0.725/+0.532/−0.633/−0.079",
      "recomputed": "−0.725/+0.532/−0.633/−0.079",
      "status": "matched",
      "source": "pack/stages/1/public/data/pl_spectra.csv, pl_summary.csv"
    },
    {
      "claim": "pl_summary_au 为未扣背底峰值，A–G 偏差≤1.2%、H 5.1%；与净峰高差 2.1–18%",
      "reference": "≤1.2%/5.1%/2.1–18%",
      "recomputed": "0.00–1.16%/5.06%/2.10–17.96%",
      "status": "matched",
      "source": "pack/stages/1/public/data/pl_spectra.csv, pl_summary.csv"
    },
    {
      "claim": "463 nm 窄峰 8 样品皆有，净高 538–1,399，半高跨度 460.0–465.5 nm、宽 4.0–5.5 nm",
      "reference": "538–1,399；460.0–465.5；4.0–5.5",
      "recomputed": "538–1,399；460.0–465.5；4.0–5.5",
      "status": "matched",
      "source": "pack/stages/1/public/data/pl_spectra.csv"
    },
    {
      "claim": "朴素 400–700 nm 寻峰仅 H 选中 463 nm",
      "reference": "仅 H 为 463.0 nm",
      "recomputed": "A–G 选中 546.0–548.5 nm，H 选中 463.0 nm",
      "status": "matched",
      "source": "pack/stages/1/public/data/pl_spectra.csv"
    },
    {
      "claim": "XRD YAG(420) 峰高 A704/C770/F413/H123；CeO2 ±0.4 峰高 A25/C32/F111/H228；比值 0.036/0.042/0.269/1.854",
      "reference": "704/770/413/123；25/32/111/228；0.036/0.042/0.269/1.854",
      "recomputed": "704/770/413/123；25/32/111/228；0.036/0.042/0.269/1.854",
      "status": "matched",
      "source": "pack/stages/2/public/data/xrd.csv"
    },
    {
      "claim": "±0.8 宽窗 A132(0.188, 27.82°)/C162(0.210, 27.80°)/F156/H328；28.55 原值 35/46/171/402；53° 峰 C773 vs A112/F67/H29",
      "reference": "132/162/156/328；35/46/171/402；773/112/67/29",
      "recomputed": "132/162/156/328；35/46/171/402（最近网格 28.56°）；773/112/67/29",
      "status": "matched",
      "source": "pack/stages/2/public/data/xrd.csv"
    },
    {
      "claim": "A/C 在 28.5–28.9° 局部极小 24/22；27.6–28.0 宽包 162/184/151/128（峰高 66/90/68/46）；29.5–30 宽包 230/241/155/104（峰高 143/150/72/44）",
      "reference": "24/22；162/184/151/128；66/90/68/46；230/241/155/104；143/150/72/44",
      "recomputed": "24/22；162/184/151/128；66/90/68/46；230/241/155/104；143/150/72/44",
      "status": "matched",
      "source": "pack/stages/2/public/data/xrd.csv"
    },
    {
      "claim": "相阈值 7.4 < Ce ≤ 11.0 at.%",
      "reference": "7.4 < Ce ≤ 11.0",
      "recomputed": "最紧应为 8.8 < Ce ≤ 11.0（A=8.8% 无 CeO2，F=11.0% 有 CeO2；C=7.4% 不是最高无 CeO2 样品）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/pl_summary.csv, pack/stages/2/public/data/xrd.csv"
    },
    {
      "claim": "透射 T550 A60.9/B60.0/C63.9/D63.0/E51.9/F45.2/G52.6/H49.8/quartz92.9；T450/T550 0.884…0.783；m700 A66.3…D72.0；与石英差 29.0–47.7",
      "reference": "同上",
      "recomputed": "全部一致（T550 60.9/60.0/63.9/63.0/51.9/45.2/52.6/49.8/92.9；比值 0.884/0.843/0.818/0.828/0.815/0.783/0.867/0.841；m700 66.3/65.5/69.8/72.0/62.9/56.0/61.8/57.5；差 29.0–47.7）",
      "status": "matched",
      "source": "pack/stages/2/public/data/transmittance.csv"
    },
    {
      "claim": "r(Ce,T550)=−0.487；非物理负值 A−0.4@202/F−2.1@206/G−1.7@210/H−24.3@200，G/H 负值延伸到 325/336",
      "reference": "−0.487；−0.4/−2.1/−1.7/−24.3；325/336",
      "recomputed": "−0.487；−0.4@202/−2.1@206/−1.7@210/−24.3@200；G 最大负值波长 325、H 336",
      "status": "matched",
      "source": "pack/stages/2/public/data/transmittance.csv"
    },
    {
      "claim": "CL 净峰高 A22,033/B17,242/C9,381/D4,310/E4,193/F2,287/G25/H20；积分 A2,318,298…H1,339；排序 A>B>C>D>E>F>G>H",
      "reference": "22,033/17,242/9,381/4,310/4,193/2,287/25/20；排序 A…H",
      "recomputed": "22,033/17,242/9,381/4,310/4,193/2,287/25/20；积分 2,318,299/1,841,899/999,189/460,408/449,947/247,088/786/1,339；排序一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/cl_spectra.csv"
    },
    {
      "claim": "CL 峰位 A531.9…F528.4、G502.8/H574.2；A/H≈1.10×10³、积分 1,731×",
      "reference": "531.9/529.7/529.0/530.7/527.2/528.4/502.8/574.2；1.10×10³/1,731×",
      "recomputed": "同上；1,094.6×/1,731.2×",
      "status": "matched",
      "source": "pack/stages/3/public/data/cl_spectra.csv"
    },
    {
      "claim": "CL 峰位差 −15.6…−20.3 nm；CL/PL 比 3.01…0.47；CL FWHM 106.2/108.2/107.4/109.7 nm",
      "reference": "−15.6…−20.3；3.01…0.47；106.2/108.2/107.4/109.7",
      "recomputed": "−15.6/−16.3/−17.5/−17.8/−20.3/−19.1；3.01/1.39/0.99/0.70/1.09/0.47；106.2/108.2/107.4/109.7",
      "status": "matched",
      "source": "pack/stages/3/public/data/cl_spectra.csv"
    },
    {
      "claim": "PL 比 CL 窄 24–26 nm",
      "reference": "24–26 nm",
      "recomputed": "逐样品 26.2/25.2/26.4/21.4/25.5/23.7 nm（21.4–26.4 nm）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/pl_spectra.csv, pack/stages/3/public/data/cl_spectra.csv"
    },
    {
      "claim": "r(Ce,CL 积分)=−0.510；r(厚度,CL 积分)=+0.106；A–E 内=−0.807",
      "reference": "−0.510/+0.106/−0.807",
      "recomputed": "−0.510/+0.106/−0.807",
      "status": "matched",
      "source": "pack/stages/3/public/data/cl_spectra.csv, pack/stages/1/public/data/pl_summary.csv"
    },
    {
      "claim": "LIBS 比值 100/100/100/98.4/98.6/100/100.4/100，常数因子 100，最大偏差 1.6%",
      "reference": "同上",
      "recomputed": "100.0/100.0/100.0/98.4/98.6/100.0/100.4/100.0，最大偏差 1.6%",
      "status": "matched",
      "source": "pack/stages/3/public/data/libs_profile.csv, pack/stages/1/public/data/pl_summary.csv"
    },
    {
      "claim": "拟合最小 x=−0.5 R=0.0632；最大 x=9.2 R=0.5941；x=−20/0/7/20/40 处 0.1290/0.0637/0.4878/0.3559/0.2572；最大残差 0.0041@−3 cm",
      "reference": "同上",
      "recomputed": "全部一致；残差 −0.0003/−0.0040/+0.0041/−0.0006/+0.0013/−0.0018/−0.0008/−0.0028",
      "status": "matched",
      "source": "pack/stages/3/public/data/libs_profile.csv"
    },
    {
      "claim": "各文件行数/网格：pl_spectra 1696、xrd 4001、transmittance 701、cl 8024（B 856）、libs 609",
      "reference": "同 provenance/data_contract",
      "recomputed": "1696/4001/701/8024（B 856）/609，无缺测、网格唯一、范围与步长一致",
      "status": "matched",
      "source": "pack/stages/*/public/data/*.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_details.py",
    "audit/check_integrity.py",
    "audit/debug_xrd.py",
    "audit/debug_xrd2.py"
  ],
  "limitations": "仅使用 pack/ 内公开 CSV 与元数据；无法访问源数据集 source_data/、Zenodo 记录页或 zenodo_record.json，故许可字段、SHA256 校验与源文件一一对应只能按 provenance.md 文本采信，未能外部核验；FWHM 取“向两侧首次低于半高的网格点”的定义，与参考一致；CL 的 G/H 无谱带，其 FWHM/峰位无物理意义；PL/CL 激发条件、LIBS 定标细节在数据集中缺失，无法核验相关推断；XRD 的 A/C 弱起伏与 27.82/27.84 并列最大值等边界判定仍带解释性。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-9e24f7a4362a9f3bf3ccde91acde5707bb23ed5400d5106d4706bbe99192b4be`
- 科研协作设计专家：`local-10abdd180f409889505fdb9d83c3c0c392ebcf27821c831be7d7e6ede7d074f8`
- 证据审计专家：`local-167bd683b76915ce5671e93c5e4bd8b65876d08bab36375969a04fd02e594f7b`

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
