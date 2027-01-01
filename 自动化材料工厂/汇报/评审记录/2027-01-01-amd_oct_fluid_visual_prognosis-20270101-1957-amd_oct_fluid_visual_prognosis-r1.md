# 题包评审报告：amd_oct_fluid_visual_prognosis / 20270101-1957-amd_oct_fluid_visual_prognosis-r1

- 轮次：r1 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T19:58:57+08:00 · 完成：2027-01-01T19:58:57+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 56.25 | revise | 题包框架与阶段 1–2 的统计自洽且克制，但源数据全部 *_change 列实际上是文件相邻行（跨眼）的差分，题包只识别了 va_change 却把 vol_*_change 当作眼内变化使用，使阶段 3 两项核心结论建立在无效变量上，须改派生出眼内相邻访视差后重算。 |
| 科研协作设计专家 | 90.0 | pass | 三阶段递进清晰、新数据能反转结论、交付与验收高度可核查；主要不足是关键数据陷阱在公开文档中被提前剧透而削弱“纠偏”价值，另有验收 /ρ/ 阈值 0.13 与参考答案 0.1314 的小口径不一致。 |
| 证据审计专家 | 92.5 | revise | 参考答案全部关键数值经独立代码从公开 CSV 逐项复现（无一 mismatch），引用与来源许可完整；唯一实质缺陷是 vol_*_change 的定义与公开 README/源 README 不符且参考答案未作披露（首访非 0 923–925/926，匹配相邻访视差仅 0–76/3704），另 inj_num 语义（累计注射次数）说明缺失。 |

- **总分：79.58 / 100**（三角色等权平均，最低角色 56.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 三个阶段的科学问题真实且可证伪：横断面关联与 12 个月增量预测是两回事；基线视力已解释大部分方差；单次访视间隔增量变化在简单线性模型下可能不可预测；并与论文的深度学习模型做对比。这些问题符合 nAMD 抗 VEGF 治疗反应的领域知识。扣分点：一是把 6 个体积都称作“液体体积”（vol_rpe 是 RPE 结构体积，不是液体，这正解释了 ρ 为正，但题包只指出方向相反，未给出结构解释）；二是第三阶段的“单次注射后增量”用“相邻访视 VA 差”近似，又未利用 README.rtf 中 inj_num 表示“累积注射次数，5=12 个月时点”这一信息来解释为何相邻访视约等于每次注射间隔，而且在没有 inj_num 列后，派生的访视序号与注射次数的对应关系只能假设，未充分讨论。 | pack/task.md#L5-L13; pack/stages/3/public/docs/README.rtf#L31（inj_num = cumulative number of injection；5 表示 12 个月时点）; pack/private/reference.md#L122-L125; pack/stages/1/public/data/README.md#L28-L30 |
| 量纲、单位与条件 | 25 | 2 | 单位与条件总体写明（va 为 ETDRS 字母 0–95、体积 mm³、time 为相对首次访视天数、访视中位约 0/28/56/112/364 天、年龄组/性别/眼别、无缺失、6 眼首访 time>0）。但存在可核查的事实错误：公开 README 声称 vol_*_change 是“相对上一次访视的变化（首次访视恒为 0）”，而 amd_oct_full.csv 与 amd_oct_baseline.csv 中首访行绝大多数 vol_*_change 非 0（抽查 20 行，仅第 1 行全 0），且实际等于“该行某体积减去文件中上一行（另一只眼）的体积”，不是相邻访视差。另 vol_intrarethyperreflect 未在原始 README.rtf 中有定义。 | pack/stages/1/public/data/README.md#L30; pack/stages/3/public/data/README.md#L19; pack/stages/1/public/data/amd_oct_baseline.csv#L2（首访 va_change=0，但 L3 起 vol_*_change 均为非 0）; pack/stages/3/public/data/amd_oct_full.csv#L926-L930（第 927 行 change 等于第 927 行与第 926 行的行差） |
| 对照与可比性 | 25 | 2 | 对照处理较规范：明确单中心回顾性、无未治疗对照臂、访视时间不规则、首访不保证为 0、年龄分箱，并明确本数据 OLS 结果不能与论文深度学习 R² 等同。但可比性核心被破坏：阶段 3 任务 3/4 使用的 va_change 与 vol_*_change 在同一行内做跨眼差分（见 amd_oct_full.csv：43ebc42c 眼 visit3 va 58、上一行 va 50、va_change=8；vol_irf 0.0005729、上一行 0.0004042、change=0.0001687），因此“同次访视变化”与“本次体积变化”两个变量都不是同一只眼前后访视的差，与“每次注射间隔内变化”这一对照条件不可比。仅用 vol_* 行派生的阶段 2 Δ–Δ 相关不受此影响。 | pack/stages/3/public/data/amd_oct_full.csv#L1853-L1854; pack/private/reference.md#L94-L118; pack/private/reference.md#L124; pack/provenance.md#L31-L34 |
| 数据与结论一致性 | 25 | 2 | 阶段 1、2 的数字（Spearman、Δ–Δ、模型 A/B）与题包数据口径自洽，结论克制（不因果、不外推、说明线性模型局限）。但阶段 3 两项关键结论建立在被污染的列上：(1) “同次访视内液体/结构减少与视力改善同向（SHRM −0.357 最强）”是从跨眼行差列算出的相关（其量级恰与基线横断面 ρ≈−0.38/+0.13 相仿，是差分噪声的镜像），不能支持同次变化关联；(2) “用 6 个体积变化做简单 OLS 增量变化几乎不可预测（R² 0.006–0.015）”中，自变量仍是跨眼行差，不是该眼的体积变化，故该结论既不能证伪“体积变化可预测增量 VA”的假设，也不能与论文 R² 0.11–0.14 对比。参考答案只对 va_change 做了核对，却把同样污染且更关键的 vol_*_change 当作有效变量，并写“按源 README 为相对上次访视的变化”，属于未经数据验证的错误断言。 | pack/private/reference.md#L94-L118; pack/private/reference.md#L109-L116; pack/stages/3/public/data/amd_oct_full.csv#L928（43ebc42c 眼 visit2 vol_irf 0.0013779，减第 926 行 0.0009409 = 0.0004370 = 该行 vol_irf_change）; pack/stages/3/public/data/amd_oct_full.csv#L930（43ebc42d 眼 visit2 vol_irf 1.7274e-06 减第 927 行 0.00137789 = −0.00137616 = 该行 change） |

关键问题：
- [blocker] 源数据的 va_change 与全部 vol_*_change 是“相减文件相邻两行（跨眼）”，不是眼内相邻访视差；题包只在 va_change 上识别到不一致，却仍用 vol_*_change 作为阶段 3 任务 3（同次变化相关）与任务 4（增量视力变化 OLS 的自变量）的计算依据，导致“同次访视液体减少与视力改善同向”和“简单线性模型无法预测单次间隔增量变化”两项核心结论建立在无效变量上。（证据：pack/stages/3/public/data/amd_oct_full.csv：L928 的 43ebc42c 眼 visit2 记录中 va=73、va_change=28，而上一行（L927，另一只眼）va=45（73−45=28）；vol_irf=0.00137788589、vol_irf_change=0.00043703109，与上一行 0.00094085480 恰好吻合；L1854 处 visit3 同样吻合（58−50=8）。pack/private/reference.md#L94-L118 将这些列当作“本次 6 个 vol_*_change”使用；pack/stages/1/public/data/README.md#L30 与 pack/stages/3/public/data/README.md#L19 将其描述为“相对上一次访视的变化。；建议：第一阶段先在 README.md 更正：_change 列不等于眼内相邻访视差（且首访非 0），不得直接使用。其次把阶段 3 任务 3/4 改为完全用 vol_* 与 va 行相减自行派生：Δvol(k→k+1)=vol(visit k+1)−vol(visit k)，Δva(k→k+1)=va(visit k+1)−va(visit k)，重算相关与 4 个访视对 OLS 后再下结论；若重算后 R² 上升，需相应修改“增量变化不可预测”的结论和与论文 R² 的对比口径。参考文件相应删除基于原 change 列的 ρ 表与解释。）
- [major] 公开 README 存在与数据相反的描述：“vol_*_change …（首次访视恒为 0）”。（证据：pack/stages/1/public/data/README.md#L30；对照 pack/stages/1/public/data/amd_oct_baseline.csv：927 行首访中抽查前 21 行仅第 2 行（原始行 1）全 0，其余行 vol_*_change 均非 0（如 L3 的 0.044445、L18 的 0.633388）。；建议：删除“首次访视恒为 0”，改为“首访非 0，且与文件中相邻行差一致，因此不可解释为相邻访视变化”，并在阶段 3 明确禁止将其当作变化量。）
- [major] 参考答案的体量核对不对称：只验证 va_change 与相邻访视差不一致，未对 vol_*_change 做同样核对，却据此给出“按源 README 为相对上次访视的变化”的正面断言。（证据：pack/private/reference.md#L7、#L50、#L109；pack/provenance.md#L33。；建议：provenance 与 reference 对改列统一核实并记录：核对全部行是否满足 row diff 关系，结论写入已知数据缺口，并作为题包的“数据工程陷阱”之一（与 inj_num 缺失并列）。）
- [minor] 把 6 个体积统称“OCT 液体体积”，其中 vol_rpe 是 RPE（结构）体积而非液体，其正相关（ρ=+0.133）有解剖学解释；参考答案只写“方向相反”未解释，容易让解题者误读为数据错误。vol_intrarethyperreflect 在原始 README.rtf 中无定义。（证据：pack/task.md#L5-L7；pack/private/reference.md#L37-L42；pack/stages/3/public/docs/README.rtf#L33-L51（无 vol_intrarethyperreflect 定义）。；建议：README 中区分为 5 个液体/结构参数 + RPE 体积，并说明 RPE 体积反映结构完整性与液体负相关；对 vol_intrarethyperreflect 标注“源 README 未给出定义，按变量名推断”。）
- [minor] 首访 time 可达 244 天，说明部分“基线”记录距起始治疗已数月，组内治疗暴露史不一致；题包只写“6 眼首访 >0，不能假设为 0”，未讨论其对横断面基线相关可比性与“基线液体”定义的影响。（证据：pack/private/reference.md#L15、#L82、#L124；pack/stages/3/public/data/README.md#L21。；建议：在局限中补充：首访距治疗起始时间异质（0–244 天），部分眼基线并非治疗前状态，可能削弱基线横断面相关与“基线体积”作为预后的解释；可加做排除 time>0 眼的敏感性分析。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段为递进式问题链：阶段 1 横断面相关 → 阶段 2 12 个月增量预测与长期 Δ–Δ → 阶段 3 加入中间访视（治疗反应）与相邻访视增量变化，每阶段有独立新的科研问题（能否预测未来 → 增量价值多大 → 还缺什么信息 → 单次间隔是否可预测），不是换参数重复。阶段 3 复用了阶段 2 的 va1 基线模型但新增 va4 与相邻访视对，属于嵌套推进而非重复。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 3 | 新数据的实质证据确实能翻转判断：阶段 1 横断面 ρ≈−0.38 在阶段 2 长期 Δ–Δ 降到 /ρ/≤0.16，ΔR² 仅 +0.032，迫使下一步转向治疗反应/中间访视；阶段 2 的 0.35 R² 在阶段 3 加入 va4 升至 0.65，而单针增量 R² 仅 0.006–0.015，再迫使讨论口径（论文 0.11–0.14）。扣分点：多个本应“被发现”的陷阱在公开 README/goal 中提前告知（va_change 与相邻访视差不一致并写明“勿直接使用”、inj_num 缺失、首访 time≠0、右偏需 Spearman/log），使“追问/纠偏”的空间被前置剧透。 | pack/stages/2/goal.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 全部数据在 pack 内（926/1,852/4,630 行，22 列），仅需 Spearman/OLS/MAE 的常规统计，纯 Python 标准库或 numpy 即可在有限轮次内算完；派生访视序号的方法已在 README 说明，因变量（va 两行相减）可直接从现成列推出；最终交付（报告+代码+证据 CSV）规模可控。 | pack/stages/3/goal.md; pack/scripts/build_public_data.py; pack/stages/3/public/data/amd_oct_full.csv |
| 验收条件可检查性 | 20 | 4 | 验收逐阶段列出可核查项：行数/唯一 anonid/缺失单元格、具体中位数与 Spearman（如 vol_shrm≈−0.376、vol_rpe≈+0.133）、模型 R²/MAE/ΔR² 数值、样本量 n、访视对 R²≈0.011/0.006/0.013/0.015、数据工程陷阱与论文口径对比，并给出方法容差（并列平均秩、OLS、MAE）与越界/关键错误的扣分口径，可直接对照报告与证据 CSV。仅有一处小数值不一致：验收写“单变量 /ρ/ ≤ 0.13”，参考答案 3→4 的 ped 为 0.1314。 | pack/acceptance.md; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 题包有明确身份：以 Fu et al. 2021 的 Moorfields AMD OCT 液体体积与视力数据，围绕“横断面相关为何不等于预测力”展开三阶段，并内置 va_change 列定义不一致与 inj_num 缺失两个数据工程陷阱、以及单针增量变化的可预测性边界，非简单参数替换。但整体仍是“公开临床表格数据 + 审计/相关/OLS/与论文对比”这一常见形态（评分亦无法与同批题包直接比较），区分度中等偏上。 | pack/task.md; pack/provenance.md; pack/stages/3/public/docs/R_code_for_analysis.R |

关键问题：
- [minor] 关键“发现点”被公开文档提前剧透：阶段 2 goal 与 README 直接写明 va_change 列与相邻访视差不一致且“勿直接使用”，阶段 3 README 直接说明 inj_num 缺失与首访 time>0，阶段 1 README 直接给出“用 Spearman 或 log 变换”。验收却把“发现”并“改正”列为得分点，降低了纠偏与追问的真实性。（证据：pack/stages/2/goal.md 第 8 行；pack/stages/2/public/data/README.md 第 16 行；pack/stages/3/public/data/README.md 第 15、21 行；pack/acceptance.md 第 22、30 行；建议：保留数据揭示后的提示，但把“勿直接使用/不等同”改为中性表述（如“源列定义见 docs/README，建议自行核对与相邻访视差的一致性”），把陷阱的确认留给阶段 3 的文档对照；验收仍按是否自行核对并派生 va 相邻差判分。）
- [minor] 验收阈值的数字与参考答案不一致：验收要求“单变量 |ρ| ≤ 0.13”，参考答案阶段 3 访视对 3→4 的单变量最大 |ρ| 为 0.1314。（证据：pack/acceptance.md 第 33 行；pack/private/reference.md 第 115 行；建议：将阈值改为“≤ 0.14”或写“均 ≤ 0.132，可视为 ≤0.13 量级”。）
- [minor] 阶段 3 任务 3 用源数据 va_change 列（定义未经验证，首访 890/926 非 0）与 vol_*_change 做“同次访视变化”相关，参考答案据此下结论“同次访视内液体减少与视力改善同向”，但未要求在报告中标注该列定义不明的限制，存在把含义不确定的列当作已验证指标解读的风险。（证据：pack/stages/3/goal.md 第 12 行；pack/private/reference.md 第 94、105 行；pack/acceptance.md 第 32 行；建议：在验收中补一条：报告该表时须注明 va_change 列定义与相邻访视差不一致、仅作描述性同次相关，不作预测或因果解读。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 独立 stdlib 脚本从三阶段公开 CSV 重算全部关键数字（阶段 1 的 Spearman/ρ²/分布/样本量、阶段 2 的 Δ 与 3 个 OLS 模型与系数、阶段 3 的 ΔR²/同次变化 Spearman/4 个访视对 OLS 的 R²/MAE/最大/ρ/），全部与参考答案逐项一致到 4 位小数（如 vol_shrm ρ=−0.3764、模型 A R²=0.3502/MAE 10.12、模型 B R²=0.3823/ΔR²+0.0321、B' R²=0.3826、va5~va1+va4 R²=0.6502/MAE 7.01、+体积 R²=0.6559、仅 va4 R²=0.6470、访视对 R² 0.0107/0.0064/0.0133/0.0147），无一处编造或偏差。 | pack/stages/1/public/data/amd_oct_baseline.csv; pack/stages/2/public/data/amd_oct_baseline_12m.csv; pack/stages/3/public/data/amd_oct_full.csv; audit/verify_reference.py |
| 引用可追溯 | 25 | 4 | 每个数字均落到具体阶段文件、列名、子集（visit 1 / visit 1 与 5 / visit 2–5 / 每个访视对）、n 与统计方法（Spearman 并列平均秩、OLS 的 R²=1−SSE/SST、MAE）；数据工程陷阱（inj_num 缺失、va_change 不等于相邻访视差）能对到 docs/R_code_for_analysis.R 第 42/55/60/73/108 行的 inj_num 分组和 README.rtf 的变量定义。 | pack/private/reference.md:7; pack/private/reference.md:82; pack/stages/3/public/docs/R_code_for_analysis.R:42; pack/stages/3/public/docs/README.rtf |
| 数据完整性 | 20 | 3 | 行数/唯一 anonid/缺测/重复/派生规则均与 provenance 一致且可验证：926/1852/4630 行、0 缺失单元格、无重复 (anonid,visit)、每眼恰好 5 行、派生 visit 顺序 100% 符合 time 升序、阶段 1 每行确为 time 最小行、阶段 2 键集是阶段 3 子集；va 0–95、6 眼首访 time>0、time 中位 0/28/56/112/364 全部对上。但存在一处公开文档与数据矛盾的完整性问题：阶段 1 README 称 vol_*_change“首次访视恒为 0”，实测首访 vol_*_change 非 0 的却有 923–925/926 行；且 visit 2–5 的 vol_*_change 只有 0–76/3704 行等于 vol(k)−vol(k−1)（多数为 0 行，如 vol_rpe_change 0/3704），与源 README 的“relative to previous timepoint”定义也不符。参考答案在阶段 3 把 vol_*_change 直接当作“本次（k+1）变化”作自变量，且未像 va_change 那样说明该列不等于相邻访视差。 | audit/verify_reference.py; audit/check_vol_change.py; pack/stages/1/public/data/README.md:30; pack/stages/3/public/docs/README.rtf; pack/provenance.md:33 |
| 来源与许可 | 15 | 4 | DOI（论文 10.1016/j.oret.2021.01.009、Dryad 10.5061/dryad.573n5tb5d v1 2021-02-04、Zenodo 4509402 / 10.5281/zenodo.4509402）、许可（CC0-1.0，Dryad license URL 与 Zenodo cc-zero）、绑定关系（isCitedBy / relatedWorks / README 与 926 眼、qOCT 变量一致）、去标识化范围均明写，满足 CC0 无署名要求；派生脚本与“未修改任何单元格、仅新增 visit 列”规则可核查（build_public_data.py 与实测一致）。 | pack/provenance.md:5; pack/provenance.md:7; pack/provenance.md:22; pack/scripts/build_public_data.py |
| 不确定性与局限 | 10 | 3 | 局限写得扎实：明确横断面相关不等于预测、同次变化相关含共同时间趋势非因果、ΔR²≥0.05 才称实质增量、与论文 R² 0.11–0.14/0.70 的口径差异（深度学习、基线 qOCT、单次注射增量定义不同、无原始 OCT 影像不能复现）、va_change 列与相邻访视差不一致（890/926、89/3704、20/926 均已实测核对）、线性模型对右偏体积可能欠拟合（log1p 复核）、观察性/单中心/无未治疗对照/不可外推。缺口在于：只披露了 va_change 的定义陷阱，未披露 vol_*_change 同样不满足“相邻访视体积差”并在首访大量非 0；也未提示源 README 把 inj_num 定义为“累计注射次数（5=12 个月时点）”而非访视序号，而 visit 是由 time 排序派生的替代量，正是它导致“相邻访视差 ≠ 单次注射后增量”这一关键定义差异。 | pack/private/reference.md:7; pack/private/reference.md:50; pack/private/reference.md:118; pack/private/reference.md:124; pack/stages/3/public/docs/README.rtf |

关键问题：
- [major] 公开数据说明与数据矛盾：阶段 1 README 声明 vol_*_change“首次访视恒为 0”，参考答案/阶段 3 又把 vol_*_change 当“本次（k+1）相对上一次访视的体积变化”用于同次变化 Spearman 与相邻访视 OLS 的自变量，但实测首访非 0 为 923–925/926 行，visit 2–5 中等于 vol(k)−vol(k−1) 的仅 0–76/3704 行（vol_rpe_change 为 0/3704），同时与源 README.rtf“change from previous timepoint”定义不符。参考答案只对 va_change 做了该披露，对 vol_*_change 未作任何说明。（证据：audit/check_vol_change.py 输出：visit1 nonzero {vol_irf_change:923, vol_rpe_change:925, vol_srf_change:924, vol_ped_change:925, vol_shrm_change:925, vol_intrarethyperreflect_change:925}；prev-match 计数 {76,0,27,0,28,4}/3704；pack/stages/1/public/data/README.md:30；pack/private/reference.md:109；建议：删除 stage1 README 中“（首次访视恒为 0）”的表述；在参考答案与阶段 3 README 增设与 va_change 同等的披露：vol_*_change 亦不等同于 vol(k)−vol(k−1)（给出匹配行数），并说明其定义存疑，因此同次变化相关与相邻访视 OLS 的自变量应表述为“源数据自带的 vol_*_change 列”而非“本次变化”，或补充用 vol(k+1)−vol(k) 的稳健性复核。）
- [minor] 未提示 inj_num 的语义。源 README 明确 inj_num = 累计注射次数（5 代表 12 个月时点，非第 5 次注射）；provenance/参考答案只写“inj_num 列缺失、按 time 排序派生 visit”，未说明派生 visit 与论文“单次注射后增量”的口径差距根源于 inj_num 的累计注射含义，使“单针增量 vs 相邻访视差”的对比理由不完整。（证据：pack/stages/3/public/docs/README.rtf（inj_num = cumulative number of injection at time ... 5 does not represent fifth injection, but signifies 12 month timepoint）；pack/provenance.md:31；pack/private/reference.md:124；建议：在 provenance“已知数据缺口”与阶段 3 README 中补充 inj_num 的原始定义（累计注射次数，5=12 个月），并据此说明由 time 派生的 visit 无法还原单次注射间隔，故相邻访视 VA 差只能是粗略近似。）
- [minor] 无法从包内核实的外部数值：论文报告的 R²≈0.70/MAE 7.2 与增量预测 R²≈0.11–0.14 无包内来源文件；许可（CC0-1.0）与 Dryad/Zenodo DOI 仅来自 provenance 记载，审计环境未做网络核验。（证据：pack/private/reference.md:92、118、124；pack/provenance.md:7；建议：可选：在 provenance 附上 Dryad API 字段摘录或 sha256 校验清单，使许可与版本可离线核验。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段 1：926 行、926 唯一 anonid、无缺失单元格、visit 全为 1",
      "reference": "926/926/0/全1",
      "recomputed": "926/926/0/全1",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "年龄组 477/296/130/23；女 541 男 385；右眼 500 左眼 426",
      "reference": "477/296/130/23、541/385、500/426",
      "recomputed": "477/296/130/23、541/385、500/426",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "基线 time 中位 0（0–244），6 眼首访 >0；va 中位 58（Q1 46，Q3 67.75）",
      "reference": "0 (0–244), 6, 58 (46, 67.75)",
      "recomputed": "0.0 (0–244), 6, 58.0 (46.0, 67.75)",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "基线体积中位/最小/最大（vol_irf 0.006293/0/2.8642 等 6 列）",
      "reference": "见表",
      "recomputed": "0.006293/0/2.86422；0.818674/0.528121/1.09574；0.240912/0/5.55701；0.358889/2.70625e-05/13.1116；0.131761/0/5.62795；0.000742/0/0.0965194",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "基线 Spearman：shrm −0.3764、irf −0.3226、rpe +0.1330、ped −0.1271、srf −0.1103、intrarethyperreflect −0.0757；ρ² 最高 0.1417",
      "reference": "同左",
      "recomputed": "−0.3764/−0.3226/+0.1330/−0.1271/−0.1103/−0.0757；ρ² 0.1417",
      "status": "matched",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "阶段 2：1,852 行、visit 1 与 5 各 926、visit5 time 中位 364（300–420）",
      "reference": "1852、364（300–420）",
      "recomputed": "1852、visit1 926/visit5 926、time 中位 364.0（300–420）",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "va 中位 58→65；Δ 中位 +8；增益≥5 为 551 眼、下降≥5 为 165 眼",
      "reference": "58→65、+8、551、165",
      "recomputed": "58.0→65.0、+8.0、551、165",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "va_change 不等于相邻访视差：首访 890/926 非 0；visit2–5 中 89/3704 相等；visit5 仅 20/926 相等",
      "reference": "890/926、89/3704、20/926",
      "recomputed": "890/926、89/3704、20/926",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "Δ–Δ Spearman：shrm −0.1580、srf −0.1432、irf −0.0772、rpe +0.0687、ped −0.0671、intrarethyperreflect −0.0102",
      "reference": "同左",
      "recomputed": "同左（4 位小数一致）",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "模型 A va5~va1：R² 0.3502、MAE 10.12、β=26.20+0.6525·va1",
      "reference": "0.3502 / 10.12 / 26.20, 0.6525",
      "recomputed": "0.3502 / 10.12 / 26.2025, 0.6525",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "模型 B：R² 0.3823、MAE 9.83、ΔR² +0.032；系数 10.88,0.5797,−1.697,25.96,0.7184,−1.018,−3.290,−36.52",
      "reference": "同左",
      "recomputed": "0.3823 / 9.83 / +0.0321 / 10.8833,0.5797,−1.6971,25.9622,0.7184,−1.0179,−3.2904,−36.5218",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "模型 B'（log1p）：R² 0.3826、MAE 9.83",
      "reference": "0.3826 / 9.83",
      "recomputed": "0.3826 / 9.83",
      "status": "matched",
      "source": "pack/stages/2/public/data/amd_oct_baseline_12m.csv"
    },
    {
      "claim": "阶段 3：4,630 行 = 926×5、无缺失、21 列原始列无 inj_num；time 中位 0/28/56/112/364",
      "reference": "同左",
      "recomputed": "4630 行、22 列（含 visit）、无 inj_num、0 缺失、中位 0/28/56/112/364（范围 0–244、20–272、48–308、82–350、300–420）",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "va5~va1+va4：R² 0.6502、MAE 7.01、β=7.590+0.0844·va1+0.8107·va4",
      "reference": "0.6502 / 7.01 / 7.590, 0.0844, 0.8107",
      "recomputed": "0.6502 / 7.01 / 7.5899, 0.0844, 0.8107",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "上式 +6 基线体积 R² 0.6559、MAE 7.01、ΔR² +0.0057；仅 va4 R² 0.6470、MAE 7.07",
      "reference": "0.6559 / 7.01 / +0.0057 / 0.6470 / 7.07",
      "recomputed": "0.6559 / 7.01 / +0.0057 / 0.6470 / 7.07",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "同次变化 Spearman（visit 2–5，3,704 行）：shrm −0.3571、rpe +0.2442、irf −0.2097、ped −0.1678、intrarethyperreflect −0.0328、srf −0.0144",
      "reference": "同左",
      "recomputed": "n=3704；−0.3571/+0.2442/−0.2097/−0.1678/−0.0328/−0.0144",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "相邻访视对 OLS（每对 n=926）：R² 0.0107/0.0064/0.0133/0.0147；MAE 7.37/5.42/4.87/7.20；单变量最大|ρ| 0.0464(irf)/0.0918(srf)/0.1314(ped)/0.0872(irf)",
      "reference": "同左",
      "recomputed": "0.0107/0.0064/0.0133/0.0147；7.37/5.42/4.87/7.20；0.0464(irf)/0.0918(srf)/0.1314(ped)/0.0872(irf)",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "README 称 vol_*_change 首次访视恒为 0",
      "reference": "恒为 0",
      "recomputed": "首访非 0：irf 923、rpe 925、srf 924、ped 925、shrm 925、intrarethyperreflect 925（共 926 行）",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/amd_oct_baseline.csv"
    },
    {
      "claim": "vol_*_change = 相对上一次访视变化（源 README 与 provenance 转述）",
      "reference": "change from previous timepoint",
      "recomputed": "等于 vol(k)−vol(k−1) 的行数：irf 76、rpe 0、srf 27、ped 0、shrm 28、intrarethyperreflect 4（共 3,704 行）",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "派生 visit 与 time 排序一致、每眼 5 行、阶段 1 为最早行、阶段 2 为阶段 3 子集",
      "reference": "派生规则一致",
      "recomputed": "0 例违反 time 升序、0 例行数≠5、0 例阶段 1 非最早行、子集为真、无重复 (anonid,visit)",
      "status": "matched",
      "source": "pack/stages/3/public/data/amd_oct_full.csv"
    },
    {
      "claim": "论文报告 R²≈0.70/MAE 7.2 与 0.11–0.14；CC0-1.0 许可与 Dryad/Zenodo DOI",
      "reference": "论文值与许可",
      "recomputed": "包内无对应文件，未做网络核验",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/check_vol_change.py",
    "audit/check_spread.py"
  ],
  "limitations": "审计仅使用 pack/ 下的公开 CSV 与 docs，未联网核验 Dryad/Zenodo 的版本、许可与论文原值（R² 0.70/MAE 7.2、0.11–0.14 属 unchecked）；Spearman 并列取平均秩、OLS 为正规方程高斯-约当求解（无双精度矩阵库依赖），与 numpy/scipy 实现可能有 1e-12 级差异但不影响 4 位小数；vol_*_change 的“真实定义”无法从包内确定，只能证伪其等于相邻访视差与首访为 0 两条断言；数据完整性中未核查原始 dataframe.csv（包内不公开），派生正确性依赖 build_public_data.py 逻辑与公开文件内部自洽性。"
}
```

## Blockers

- [domain_expert] 源数据的 va_change 与全部 vol_*_change 是“相减文件相邻两行（跨眼）”，不是眼内相邻访视差；题包只在 va_change 上识别到不一致，却仍用 vol_*_change 作为阶段 3 任务 3（同次变化相关）与任务 4（增量视力变化 OLS 的自变量）的计算依据，导致“同次访视液体减少与视力改善同向”和“简单线性模型无法预测单次间隔增量变化”两项核心结论建立在无效变量上。（pack/stages/3/public/data/amd_oct_full.csv：L928 的 43ebc42c 眼 visit2 记录中 va=73、va_change=28，而上一行（L927，另一只眼）va=45（73−45=28）；vol_irf=0.00137788589、vol_irf_change=0.00043703109，与上一行 0.00094085480 恰好吻合；L1854 处 visit3 同样吻合（58−50=8）。pack/private/reference.md#L94-L118 将这些列当作“本次 6 个 vol_*_change”使用；pack/stages/1/public/data/README.md#L30 与 pack/stages/3/public/data/README.md#L19 将其描述为“相对上一次访视的变化。）

## 评审会话

- 学科专家：`local-de4abe9ee94b12b6040750838cf86c82dd203d0ac0f18b6b3139f009806851aa`
- 科研协作设计专家：`local-7d34a816aea6a59ecfa403755106ee2189186ccbb4b2080d47c3e02ca6d02538`
- 证据审计专家：`local-de251e01dfb0e1571ab80f2abe8be9fa3dbe2fb256aad4eddf91d6393f18c783`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
