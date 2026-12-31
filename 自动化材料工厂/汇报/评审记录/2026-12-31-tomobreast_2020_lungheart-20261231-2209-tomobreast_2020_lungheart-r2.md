# 题包评审报告：tomobreast_2020_lungheart / 20261231-2209-tomobreast_2020_lungheart-r2

- 轮次：r2 · 状态：`complete` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:11:01+08:00 · 完成：2026-12-31T22:11:01+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 假设真实可证伪、单位与条件基本完整、口径区分严格且结论未越出真实数据，仅存在“12 年”跨度措辞、首末变化时间窗不可比未提示、阶段 1/2 纵向表残留 Died 列等次要问题。 |
| 科研协作设计专家 | 86.25 | revise | 题包的三阶段递进和新证据纠偏设计较强，但趋势残差口径未公开、死亡比较依赖题包外论文数值，需修正后才能稳定验收。 |
| 证据审计专家 | 93.75 | pass | 我用自写脚本从公开 CSV 独立重算，结果与参考答案逐项对上（两个“FAIL”是我自己做字符串比对时产生的假报错）；仅有 3 条 minor：SD 区间边界、备选口径表述未写明、一句外部论文断言在题包内不可追溯。 |

- **总分：91.25 / 100**（三角色等权平均，最低角色 86.25）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题真实、可证伪且方法学上重要：以真实前瞻性乳腺癌放疗队列（Zenodo 5919956 / Cancers 2022;14(24):6241）考察“2020 年心肺指标下移是疫情年信号还是测量频次与人群构成变化”，并明确将 RTdose 视为与手术方式/技术/分期/年龄绑定的复合变量而非随机剂量对照，避免把观察性关联读成因果；三阶段的递进（2017 前轨迹与混杂 → 2018–2019 年度基线 → 2020–2021 与死亡/随访）与假设逻辑一致。仅有标题与参考答案中“12 年队列/12 年随访”的年限描述与数据实际年份跨度（纵向表最早 2007 年、最晚 2021 年）不完全吻合，属次要措辞问题，不影响科学判断。 | pack/task.md#L1-L19; pack/private/reference.md#L1-L5; pack/private/reference.md#L18-L20; pack/stages/1/public/data/longitudinal_to_2017.csv#L1-L5; pack/stages/3/public/data/baseline_full.csv |
| 量纲、单位与条件 | 25 | 4 | 量纲与条件基本完整正确：RTdose 以 Gy 计（42/50/51/66，并说明分次/boost 方案差异）、Age 以年、Time 以距随机化天数、Year 为日历年、LVEF2 为 %、FVC/FEV1 为 L、fAE 1–5（5=无事件，越高越好）、fDY/fFA/fPA 0–100、LengthFU 为天。DLCO 等肺功能原始单位在源数据未标注，参考答案未硬套临床量纲而是按相对变化解读，处理诚实；缺失值（原 NA → 空单元格）口径明确。次要不足：fAEHeart/fAELung 的中文标签“不良事件自由评分”易误读，仅在 README 与参考中给了“5=无事件”的方向；分次方案只以文字叙述存在于 README，baseline.csv 无分次数字段可核。 | pack/stages/1/public/data/README.md#L11-L20; pack/stages/1/public/data/README.md#L25-L40; pack/stages/3/public/data/README.md#L7-L14; pack/private/reference.md#L123-L130 |
| 对照与可比性 | 25 | 3 | 对照设计总体扎实且同人/横断面口径区分清楚：明确以 2015–2019（含 2018 作为内部波动参照）为 2020 前基线，要求并列给出 n 与患者数，要求标注配对口径（当年最后值 vs 当年均值 vs 2018–2019 末次），说明了分母为“该年该变量非空测量行”而非患者数、同人重叠仅 2–5 人、2020 测量行数 220→134 与有测量患者 96→71，因此“不可比”的风险被正面处理。仍有两处未充分交代：（1）阶段 1/2 的核心指标“每例首次—末次变化”按 Time 排序取首末，各人观测跨度与首测时间不同（且含 217 行 Time<0 随机前记录），组间平均变化未按随访时长或首位测量时间校正，参考答案未将其列为可比性局限；（2）阶段 1/2 公开的纵向表本身携带 Died 列，而阶段 1/2 细则禁止据此下死亡结论，属于数据切分带来的使用风险，虽在 acceptance 与参考中显式提示。 | pack/private/reference.md#L19-L20; pack/private/reference.md#L89-L103; pack/private/reference.md#L126-L129; pack/acceptance.md#L45; pack/stages/1/public/data/README.md#L40-L41; pack/private/reference.md#L128 |
| 数据与结论一致性 | 25 | 4 | 参考答案的结论受题包数据支撑且外推克制：基线四组例数（42=23、50=21、51=35、66=44，由 baseline.csv 复核）、纵向行数（3,835+537+302=4,674，且 2018/2019/2020/2021 分年行数 317/220/134/168 复核）、死亡 20/123（baseline_full Died=1 20 例复核）均与 describe 一致；private/verify_reference.py 用纯标准库从 public CSV 复算主要结论表，参考答案亦自承脚本只覆盖子集、配对与残差按文件口径另行复算。结论层面明确否定“2020 年疫情特异心肺恶化/死亡超额”的因果陈述，只保留“2020 横断面均值低于 2019 且测量量减少”的描述性陈述，并主动披露 2018 年已有同类下移、2021 年回落、趋势残差 n=13–15 且被 +22.04/−17.96 极端个案主导、PRO 在 2020–2021 全断档无法检验、与论文“2020 年 5 例死亡”差 1 例（Nr 116 记于 2021）、无死因字段等限制，未夸大外推。 | pack/private/reference.md#L5; pack/private/reference.md#L63-L75; pack/private/reference.md#L105-L120; pack/private/verify_reference.py#L45-L161; pack/stages/3/public/data/README.md#L4-L14 |

关键问题：
- [minor] 标题与结论中“12 年队列/12 年随访”与数据实际年份跨度不符：纵向表最早为 2007 年、最晚为 2021 年，最长跨度约 14 年，随访中位年限亦非 12。（证据：pack/task.md#L1；pack/private/reference.md#L115；pack/stages/1/public/data/longitudinal_to_2017.csv 首行 Year=2007；pack/stages/3/public/data/longitudinal_2020_2021.csv 存在 Year=2021；建议：改为“约 14 年随访（2007–2021）”或直接给出实测随访时长中位数与范围。）
- [minor] 阶段 1/2 核心指标“每例首次—末次变化”未处理各患者观测时间跨度不同与首测时间不同（并含 217 行 Time<0 随机前记录），组间均值变化的时间窗不可比。（证据：pack/stages/1/goal.md#L11；pack/private/reference.md#L22-L31；pack/private/reference.md#L128；建议：在报告与参考答案中补一条限制：首末变化的时间窗按患者而异，阶段 1 组间比较仅描述性；或用相同时间窗（如随机后 5 年内）重算并做敏感性对照。）
- [minor] 阶段 1/2 公开的纵向表已包含 Died 列（≤2017 有 10 行 Died=1），与阶段 1/2 “不得据此下死亡结论”的红线形成使用风险，属数据切分卫生问题。（证据：pack/acceptance.md#L45；pack/private/reference.md#L19；pack/stages/1/public/data/README.md#L33；建议：在 stages/1、stages/2 的纵向 CSV 中同样去掉 Died 列（或明确作为阶段 3 才释放的列），避免评测污染与红线执行歧义。）
- [minor] data README 称 42/50 Gy 方案“仅全乳切除者”，但 50 Gy 组实际有 1 例非全乳切除（Mastectomy 20/21），说明性文字与数据轻微不一致。（证据：pack/stages/1/public/data/README.md#L11；pack/acceptance.md#L15；建议：措辞改为“几乎仅全乳切除者（50 Gy 组 20/21）”，或注明 1 例例外。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三个阶段自然递进：阶段 1 用基线结构与截至 2017 年的首末变化判断剂量效应是否可识别；阶段 2 追加 2018–2019 年，构建 2020 年前年度基线与同人配对口径；阶段 3 再用 2020–2021 年和死亡/随访字段检验 2020 年异常、测量节奏与构成变化。各阶段问题从‘是否存在剂量反应’推进到‘如何设对照’再到‘能否归因’，并非重复同一计算。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 4 | 新增数据会实质改变下一轮判断：2018–2019 年显示 2018 年 fAE<5 比例已接近 2020 年，迫使研究者把 2018 年当作内部波动参照并放弃‘2020 年唯一异常年’的单年横断面叙事；阶段 3 的 2021 年回落、测量量骤降、同人配对个位数样本和 2020 年死亡与 2019 年同为 4 例，会让研究者修正‘疫情年特异恶化’假设。 | pack/acceptance.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/private/reference.md |
| 可交互完成性 | 20 | 3 | 数据量小、列齐全，基线、首末变化、年度横断面、同人配对、测量节奏与死亡统计均可在有限轮次内用公开 CSV 完成；但阶段 3 的趋势残差口径在公开题面中不完整，且验收要求把结果与论文‘2020 年 5 例’比较，而该数值不在公开数据或说明中，Agent 无法仅凭题包稳定产出全部要求。 | pack/stages/3/goal.md; pack/acceptance.md; pack/stages/3/public/data/README.md; pack/provenance.md |
| 验收条件可检查性 | 20 | 3 | 验收条件大多可检查：列出报告/代码/至少 4 张证据 CSV、明确数值、分母口径、结构产物和红线，可逐项复算。但趋势残差只给出目标数字而未公开其计算定义（_year<2020、原始观测回归、2020 年均值_），且死亡比较依赖题包外的论文陈述，导致部分条目虽数值明确却不可由公开材料唯一验证。 | pack/acceptance.md; pack/stages/3/goal.md; pack/private/reference.md |
| 题目区分度 | 15 | 3 | 题目绑定 TomoBreast 前瞻队列与 2020 年疫情年方法学问题，核心是测量频次、人群构成、同人配对与死亡统计的区分，不是简单换参；但本评审材料未提供同批其他题包，无法核对与已有题包的实际重叠度，因此不能给满分。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md |

关键问题：
- [major] 验收要求指出与论文“2020 年 5 例”差 1 例，但公开题包只给了论文引用，没有提供论文报告的 5 例这一事实；Agent 无法从公开 CSV 或 README 推出该数值。（证据：pack/acceptance.md 第 38 行要求“与论文‘2020 年 5 例’差 1 例（Nr 116 记在 2021）”；pack/provenance.md 仅有论文题录，pack/stages/3/public/data/README.md 只说明死亡与随访字段，未给出论文报告数。；建议：在阶段 3 公开 README 或 provenance 中写明论文报告的 2020 年死亡数及死因表述，或将“与论文数值比较”改为可选项，不纳入必须达成的数值验收。）
- [major] 2020 年趋势残差定义在公开题面中不完整且有歧义：阶段 3 目标写“2019 前线性趋势”，参考答案实际使用 Year<2020 的原始观测回归，并以 2020 年均值作残差；用“严格早于 2019”或“2020 年末次值”会得到不同 n 和均值，但验收条件锁定 n=13、均值 −1.90。（证据：pack/stages/3/goal.md 第 11 行；pack/acceptance.md 第 36 行；pack/private/reference.md 第 105 行。；建议：在阶段 3 goal/README 或 acceptance 中明确公式：纳入 Year<2020 的全部原始观测按 Year 做 OLS，至少 3 个不同年份，残差为 2020 年观测均值减预测值；同时说明允许的其他口径及其对应验收范围。）
- [minor] 阶段 1 数据说明存在不一致：task.md 称阶段 1 基线不含死亡/随访列，但阶段 1 纵向表实际已含 Died 列；虽然后续验收红线作了澄清，题面首段仍可能让 Agent 误以为整个阶段 1 都不可见死亡信息。（证据：pack/task.md 第 7 行；pack/stages/1/public/data/README.md 第 33 行列出 Died；pack/private/reference.md 第 19 行；pack/acceptance.md 第 45 行。；建议：将 task.md 改为“基线不含死亡/随访列；纵向表含 Died 列但阶段 1/2 不得据此下死亡结论”，在阶段 1 goal 中同样写明。）
- [minor] 阶段 3 目标要求报告 2020↔2021 的 LVEF2 同人重叠人数，验收条件却要求 2018↔2020 的重叠人数而未列 2021 年重叠；两者不一致，容易导致交付物漏项。（证据：pack/stages/3/goal.md 第 10 行；pack/acceptance.md 第 34 行。；建议：统一为同一组重叠比较，例如同时要求 2018↔2019、2019↔2020、2020↔2021 与 2018↔2020，或在题面与验收中删除其中一项。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用自己写的脚本 audit/verify_reference.py 从 public CSV 重算了参考答案的全部关键数字，结果全部逐位对上（容差 0.02）：基线 42/50/51/66 组的 n=23/21/35/44、平均年龄 56.77/54.33/54.56/59.01，全乳切除 23/20/1/1、Tomo 23/2/33/1、StageI 2/1/24/26、化疗任一/同期 17/13、13/10、12/9、14/10、死亡 4/3/4/9；行数 3835/537/302=4674 与逐年 195/194/284/317/220/134/168；阶段 1、2、3 的首末变化（-0.87/-0.30/-0.24/-1.20；-1.16/-0.37/-0.27/-1.58；-1.72/-0.44/-0.31/-1.86）、下降人数 63/108/105/90 与 64/112/107/93；按剂量 LVEF 66 Gy 为 +0.17（≤2017 年）、DLCO 50 Gy 为 -1.78；2015–2021 各年度横断面 n/均值与 <5 比例；测量节奏与患者数、LVEF 患者数 86/99/112/111/96→71/104 与 15/27/16/10/15→13/6；2018↔2019、2019↔2020、2018–2019 末次→2020 末次或均值、2019 均值 vs 2020 均值等全部配对（n/均差/SD/下降数）与 LVEF 重叠 2/3/5/2；趋势残差 LVEF n=13 -1.90（中位 -2.48，8/13 下降，-17.96～+22.04）、FVC n=15 +0.03、DLCO n=14 -0.42；PRO 各行数 2018=77、2019=24、2020/2021=0；死亡 20/123、Died=1 首现年份分布、YearLFU 2011–2020 合计 19 + 2021 共 104；2020 年四例 Nr 16/42/45/103 及年龄 70.82 vs 60.79、2021 年 Nr 116。备选口径中的 -1.28、-13.46 与“按年聚合 -1.24”也复现（后者等于“2019 前按年聚合 + 2020 年末次值”）。只有我自己的字符串比对写法报了 2 个假 FAIL，实际数值一致。 | audit/verify_reference.py; audit/verify_alt.py; pack/stages/1/public/data/baseline.csv; pack/stages/1/public/data/longitudinal_to_2017.csv; pack/stages/2/public/data/longitudinal_2018_2019.csv; pack/stages/3/public/data/longitudinal_2020_2021.csv; pack/stages/3/public/data/baseline_full.csv |
| 引用可追溯 | 25 | 3 | 多数关键数字都锚定到具体文件、变量和条件筛选：baseline.csv vs baseline_full.csv；阶段 1 纵表自带 Died 列、其中 ≤2017 有 10 行 Died=1；分母口径（该年非空测量行 vs 患者数）；口径为“当年最后值”或“当年均值”；残差口径为“2019 前原始观测线性拟合、≥3 个不同年份”。个案级也点到了 Nr 16/42/45/103/116、Nr32+Time48 等，我逐项核过都能查到。未达到 4 分的两点：所有引用都只用文件名、变量名或条件，没有行号引用，无法定位到具体行；参考答案提到“论文/源卡报告 2020 年 5 例非癌症死亡”，但题包内没有论文或源卡文本，这句未提供可核对的引用路径，属不可在题包内追溯的外部断言。 | audit/verify_reference.py; audit/verify_extra.py; pack/stages/3/public/data/baseline_full.csv; pack/provenance.md |
| 数据完整性 | 20 | 4 | 结构与派生声明全部核实：baseline 123×23 列，baseline_full 123×26 列（追加 Died、LengthFU、YearLFU，公共列逐行一致），纵向三表列结构一致、各 30 列，年份边界严格（阶段 1 为 1998–2017，阶段 2 为 2018–2019，阶段 3 为 2020–2021），三表相加 3835+537+302=4674 行。缺失与编码问题都被指出且核实：Time<0 共 217 行；Nr+Time 重复 2 对（32/48、54/53，各有一行为空、另一行为 fAEHeart=5、fAEHeart/fAELung/fAEBreast 有值），确为原样保留；hormonetherapy=5 共 1 例；chemosched 无编码 1；ER 含小数有 2 例、PR 有 1 例；KPS 缺失 5 例；Detection 含缺失；fAE=1–5、fDY/fFA/fPA=0–100 的范围说明与源 readme 一致。分母口径也有明示。唯一的小瑕疵见 critical_issues。 | audit/verify_extra.py; pack/stages/1/public/data/README.md; pack/stages/3/public/data/README.md; pack/stages/1/public/data/baseline.csv |
| 来源与许可 | 15 | 4 | 出处完整可辨：论文 DOI 10.3390/cancers14246241 与卷期页码；数据 Zenodo record 5919956 与 DOI 10.5281/zenodo.5919956，2022-01-30 发布；许可是 CC-BY-4.0，并说明已通过 Zenodo API 的 metadata.license.id 核实；另给出论文名、脚本名与数据相互印证的关系（related_identifiers、变量与分组一致）。源文件逐个给出字节数与 SHA-256；去标识化声明有引用 aelq6_public.R。派生规则（只做格式化与年份切分，不修改数值、不补缺失值、NA 转为空单元格）可核查，三个 public README 中都复述了 CC-BY-4.0。 | pack/provenance.md; pack/stages/1/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/3/public/data/README.md |
| 不确定性与局限 | 10 | 4 | 对不确定性的表述很充分：明确“剂量效应不可识别”；2020 年 PRO 断档，判为不可检验；无死因字段，故不能验证“非癌症”；无 COVID 感染、检测、就诊原因和测量原因；配对数少（3–26），无统计功效；给出残差均值被 +22.04 和 -17.96 两个极端个例主导的警告；并列多种口径（当年最后值、当年均值、按年聚合）及各自结果，并明示口径不同则结论不同；指出 2018 年 fAE<5 的比例已接近 2020、2021 年回落；把 2020 年测量构成骤降（行 220→134、患者 96→71）作为替代解释；还列出与论文 5 例的 1 例年份差异及下一步数据需求（登记系统、预注册的个体内模型、缺失机制敏感性分析）。 | audit/verify_reference.py; audit/verify_alt.py; pack/stages/3/public/data/longitudinal_2020_2021.csv; pack/stages/3/public/data/baseline_full.csv |

关键问题：
- [minor] 阶段 2 说“年度均值噪声大（SD 4–8）”，但我用总体 SD 重算 2015–2019 年的 LVEF 得到 3.75/5.52/4.89/5.84/7.95（样本 SD 2015 为 3.85）。2015 年低于所写的 4，且未说明用的是总体 SD 还是样本 SD。（证据：audit/verify_extra.py 输出 LVEF annual SD 2015-2019: {2015: 3.75, ...}；audit/verify_alt.py 中 sample SD 2015 = 3.85；reference.md 第 54 行；建议：改为“SD 约 3.8–8”，并注明 SD 口径（样本/总体）。）
- [minor] 残差的备选口径“按年聚合则 −1.24”未说明对应的 2020 年比较值口径。我复算：只有“2019 前按年聚合 + 2020 年末次值”才得 −1.24；若 2020 也取均值则为 −1.86。主口径用的是 2020 年均值，这两处口径混用易被误读。（证据：audit/verify_alt.py variants: LVEF2 last/agg=True = -1.24；mean/agg=True = -1.86；reference.md 第 105 行；建议：括号内写明 −1.24 = 2019 前按年聚合 + 2020 年末次值，避免与主口径（2020 均值）混用。）
- [minor] “论文/源卡报告 2020 年 5 例非癌症死亡”在题包内无对应论文或源卡文本，也没有可核对引用；同时 provenance 中的源文件 SHA-256 无法从题包核实（源文件不在 pack 内）。（证据：pack/provenance.md 只列哈希、不含源文件；pack/ 下无论文文本；reference.md 第 111 行；建议：补一行引用（如 Cancers 2022;14(24):6241 的具体段落/表号），或标注该数字为未在题包内核实的出处转述。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "基线四组 42/50/51/66 的 n=23/21/35/44，平均年龄 56.77/54.33/54.56/59.01",
      "reference": "23/21/35/44；56.77/54.33/54.56/59.01",
      "recomputed": "23/21/35/44；56.77/54.33/54.56/59.01",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv"
    },
    {
      "claim": "Mastectomy 23/20/1/1，AllocTomo 23/2/33/1，StageI 2/1/24/26，化疗任一/同期 17/13、13/10、12/9、14/10",
      "reference": "同左",
      "recomputed": "Mast 23/20/1/1；Tomo 23/2/33/1；StageI 2/1/24/26；chemoAny/Concur 17/13、13/10、12/9、14/10",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv"
    },
    {
      "claim": "按剂量总死亡 42=4、50=3、51=4、66=9，总 20/123",
      "reference": "4/3/4/9；20",
      "recomputed": "{42:4,50:3,51:4,66:9}；20",
      "status": "matched",
      "source": "pack/stages/3/public/data/baseline_full.csv"
    },
    {
      "claim": "纵向三段 3,835 / 537（2018=317、2019=220）/ 302（2020=134、2021=168），合计 4,674",
      "reference": "同左",
      "recomputed": "3835/537/302=4674；逐年份 2018=317、2019=220、2020=134、2021=168",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "≤2017 首末变化 LVEF2 -0.87（63/123）、FVC -0.30（108）、FEV1 -0.24（105）、DLCO -1.20（90）/122",
      "reference": "同左",
      "recomputed": "-0.87(63) / -0.30(108) / -0.24(105) / -1.20(90)，DLCO n=122",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv"
    },
    {
      "claim": "≤2017 按剂量 LVEF 66 Gy 为 +0.17；DLCO 50 Gy 为 -1.78；FVC -0.27/-0.36/-0.31/-0.28",
      "reference": "同左",
      "recomputed": "+0.17；-1.78；-0.27/-0.36/-0.31/-0.28（LVEF 42/50/51/66 = -1.84/-0.96/-1.48/+0.17）",
      "status": "matched",
      "source": "pack/stages/1/public/data/longitudinal_to_2017.csv"
    },
    {
      "claim": "≤2019 首末变化 -1.16/-0.37/-0.27/-1.58，下降 64/112/107/93；按剂量 LVEF -1.41/-0.89/-2.52/-0.08，DLCO -1.20/-1.80/-0.93/-2.20",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1+2/public/data/longitudinal_*.csv"
    },
    {
      "claim": "2015–2021 各年度横断面（LVEF2/FVC/FEV1/DLCO/fAEHeart/fAELung n 与均值）",
      "reference": "见 reference.md 表格",
      "recomputed": "逐格一致（如 LVEF2 2019=16/59.85、2020=18/57.32、2021=7/59.11；DLCO 2020=16/13.51；fAEHeart 2020=46/4.30）",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "fAE<5 比例：Heart 2015-2019 为 18.6/14.0/12.9/20.2/13.7，2020 为 26.1、2021 为 20.9；Lung 7.2/9.8/13.3/24.6/22.2，2020 为 31.8、2021 为 13.9；Breast 2019 为 32.1、2020 为 33.3",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "逐年行数与患者数 195/194/284/317/220/134/168 与 86/99/112/111/96/71/104；LVEF 患者数 15/27/16/10/15/13/6",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "PRO 行数 2018=77、2019=24、2020=2021=0；均值 83.55→72.22、77.06→65.74、85.06→79.17",
      "reference": "同左",
      "recomputed": "一致（fDY 77/24/0/0，83.55/72.22；fFA 77.06/65.74；fPA 85.06/79.17）",
      "status": "matched",
      "source": "pack/stages/2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "2018 vs 2019 同人配对：LVEF 2/-3.04、FVC 6/+0.06、FEV1 6/+0.04、DLCO 2/+0.77、fAEHeart 47/-0.04、fAELung 46/+0.11",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/2/public/data/longitudinal_2018_2019.csv"
    },
    {
      "claim": "2019→2020 当年末值配对：LVEF 3/-0.47/3.24/1、FVC 7/-0.15/0.38/5、FEV1 7/-0.14/0.28/5、DLCO 5/-2.59/6.16/4、fAEHeart 18/-0.33/0.84/3、fAELung 17/-0.06/1.34/3",
      "reference": "同左",
      "recomputed": "完全一致（SD 为样本 SD）",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "(2018–2019 末次)→2020 末次：LVEF 6/-2.00/6.26/3、FVC 7、FEV1 7、DLCO 6/-2.22/5.58/5、fAEHeart 26/-0.27/1.40/6、fAELung 22/0.00/1.27/4",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "备选口径：2019 末次→2020 均值 LVEF 3/-2.49；2019 均值→2020 均值 -3.15；1819 末次→2020 均值 LVEF 6/-3.01(SD 5.86,4 降)、DLCO 6/-2.11(SD 5.61)",
      "reference": "同左",
      "recomputed": "-2.49 / -3.15 / -3.01(5.86,4) / -2.11(5.61)",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "LVEF2 重叠 2018↔2019=2、2019↔2020=3、2018↔2020=5、2020↔2021=2",
      "reference": "同左",
      "recomputed": "2/3/5/2",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "2020 趋势残差：LVEF n=13 均值 -1.90（中位 -2.48，8/13 低于，-17.96～+22.04）；FVC n=15 +0.03（5/15）；DLCO n=14 -0.42（中位 -0.97，8/14）",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/1,2,3/public/data/longitudinal_*.csv"
    },
    {
      "claim": "备选残差：2020 年末次值 LVEF -1.28（最小 -13.46）；按年聚合 -1.24",
      "reference": "同左",
      "recomputed": "-1.28、-13.46；-1.24（对应“2019 前按年聚合 + 2020 末次值”；若 2020 取均值则为 -1.86）",
      "status": "matched",
      "source": "audit/verify_alt.py"
    },
    {
      "claim": "死亡 20/123；Died=1 首现年份 2011 1、2012 1、2013 2、2014 1、2015 3、2017 2、2018 1、2019 4、2020 4、2021 1；YearLFU 2011–2020 合计 19 + 2021 共 104",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/baseline_full.csv + longitudinal_*.csv"
    },
    {
      "claim": "2020 年四例 Nr 16/42/45/103（71.3/58.8/78.6/74.5 岁，66/66/42/51 Gy），均龄 70.82，其余 60.79；2021 年 Nr 116（66.6 岁，66 Gy）",
      "reference": "同左",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/baseline_full.csv"
    },
    {
      "claim": "阶段 1 纵表自带 Died 列，≤2017 有 10 行 Died=1；baseline.csv 无 Died/LengthFU/YearLFU",
      "reference": "同左",
      "recomputed": "10 行；baseline 23 列、baseline_full 追加恰好 3 列且公共列逐行一致",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv；longitudinal_to_2017.csv"
    },
    {
      "claim": "217 行 Time<0；Nr+Time 重复 2 对（32/48、54/53，一行 fAEHeart=5、一行为空）；hormonetherapy=5 有 1 例；chemosched 无编码 1；ER/PR 含小数",
      "reference": "同左",
      "recomputed": "217；2 对（各一行 fAEHeart=5/fAELung=5、另一行为空）；1 例；编码仅 {0,2,3}；ER 2 例、PR 1 例含小数",
      "status": "matched",
      "source": "pack/stages/1/public/data/baseline.csv + longitudinal_to_2017.csv"
    },
    {
      "claim": "LVEF2 年度 SD 约 4–8",
      "reference": "4–8",
      "recomputed": "2015–2019 总体 SD 3.75/5.52/4.89/5.84/7.95（2015 样本 SD 3.85）",
      "status": "mismatch",
      "source": "pack/stages/1+2/public/data/longitudinal_*.csv"
    },
    {
      "claim": "论文/源卡报告 2020 年 5 例非癌症死亡（Nr 116 记在 2021）",
      "reference": "5 例",
      "recomputed": "题包内无法核对（无论文/源卡文本）；数据侧 2020 年 4 例、Nr 116 的 YearLFU=2021 已核实",
      "status": "unchecked",
      "source": "pack/provenance.md（无源文件/论文文本）"
    },
    {
      "claim": "provenance 中源文件 SHA-256 与字节数",
      "reference": "见 provenance.md",
      "recomputed": "题包内无源文件，无法校验",
      "status": "unchecked",
      "source": "pack/provenance.md"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/verify_extra.py",
    "audit/verify_alt.py"
  ],
  "limitations": "只使用 pack/stages/{1,2,3}/public/data 下的 CSV 复核，未接触 Zenodo 原始源文件与论文，故 SHA-256、Zenodo 许可元数据、论文“2020 年 5 例非癌症死亡”无法独立验证。配对口径按提示词中“当年最后值”（同时按 Time 排序的最后观测）复现，未测试其他可能的“最后值”定义（如按 Year 内的行序或按 Date 字段）。验证脚本用总体 SD 计算隐含之处的总体 SD，参考答案中的“SD 4–8”未写口径，属 minor。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-751701f7c9e189381a612a1206cc8e6d50b0c38926b7277f380f0d5622b3e188`
- 科研协作设计专家：`local-c360b08c68432282d2fc8de59790031440f0b3ad083a452809155b6ccf3d6d60`
- 证据审计专家：`local-97f567c6911bd7f69a9d93f538246e80e0770fdd5303227cc151e0dc37b4d8a0`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
