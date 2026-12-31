# 题包评审报告：exnoac_txa_timing / 20261231-2201-exnoac_txa_timing-r2

- 轮次：r2 · 状态：`approved` · 决定：`HUMAN_REVIEW`
- Rubric：1.0 · 创建：2026-12-31T22:03:01+08:00 · 完成：2026-12-31T22:03:01+08:00
- 人工决定：`approve` · approved_for_roll：`True`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 93.75 | pass | 题包的科学问题真实可证伪，干预/时点/单位条件完整，主要数值与公开数据自洽且结论克制；仅存在未做交互检验和残余混杂的次要方法学局限。 |
| 科研协作设计专家 | 96.25 | pass | 三阶段从总体阴性到时点/手术负荷效应修饰再到校正与决策，递进自然且新证据确实翻转结论；数据自足、验收数值可复算，仅终点清单与 MH 加权口径有轻微表述缺口。 |
| 证据审计专家 | 96.25 | pass | 参考答案的全部数据锚点（计数、RR/CI、Fisher p、MH 分层 RR、Holm/Bonferroni 校正、相关性、样本量）均可由三个公开 CSV 独立复算且完全吻合，数据完整性与局限性披露充分，仅存在原始文件校验和许可元数据无法在包内独立验证的小瑕疵。 |

- **总分：95.42 / 100**（三角色等权平均，最低角色 93.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 4 | 研究问题来自真实随机双盲安慰剂对照试验，检验出血时点与拔牙数量是否修饰 TXA 漱口效应，生物学上合理且可证伪；题包明确将亚组结果定位为探索性，并说明未做交互检验、试验因无效分析提前终止等限制，未见明显学科错误。 | pack/task.md#L1-L9; pack/stages/2/goal.md#L5-L10; pack/private/reference.md#L29-L33; pack/private/reference.md#L62-L68 |
| 量纲、单位与条件 | 25 | 4 | 干预条件完整：10% TXA、1 g/10 mL、拔牙前即刻 1 次、术后次日起每日 3 次连用 3 天、每次含漱 1 分钟吐出；随访 7 天，早期 day 0–1、延迟 day 2–7，年龄、拔牙数、VAS 0–10、NOAC 剂量字符串及牙位/手术变量含义均有说明，量纲与时间窗清楚。 | pack/task.md#L3-L5; pack/stages/2/public/data/README.md#L14-L24; pack/stages/3/public/data/README.md#L21-L24 |
| 对照与可比性 | 25 | 3 | 随机双盲、匹配安慰剂、相同随访和结局定义使主要对照可比较，且报告了性别和拔牙数不平衡并做 MH 分层；但基线年龄差异及术中措施未进入多变量模型，MH 仅覆盖性别/拔牙数，参考答案也承认仍有残余混杂，因此可比性处理基本合格但未完全。 | pack/task.md#L3; pack/private/reference.md#L31-L32; pack/private/reference.md#L39; pack/private/reference.md#L66 |
| 数据与结论一致性 | 25 | 4 | 关键锚点与公开数据及汇总关系自洽：主要终点 28/106 vs 32/112、延迟出血 7/106 vs 17/112、NOAC 分层事件合计 5 vs 16、CHADS-VASc 分层合计 5 vs 16、MH 延迟 RR 约 0.403；结论始终保持‘总体阴性、亚组仅假设生成’，未把校正后不显著或非口腔出血等次要终点写成疗效或机制结论，并给出样本量方向与局限。 | pack/private/reference.md#L9-L12; pack/private/reference.md#L16-L39; pack/private/reference.md#L40-L60; pack/acceptance.md#L19-L35 |

关键问题：
- [minor] 效应修饰判断主要依赖各分层内 Fisher 检验，未实际做治疗×分层交互检验；标题中‘由出血时点与拔牙数量决定’的因果/决定措辞强于当前数据能支持的程度，虽然正文和验收已注明探索性。（证据：pack/task.md#L1; pack/acceptance.md#L25; pack/private/reference.md#L29-L33；建议：将标题或结论改为‘是否与出血时点/拔牙数量相关’，并在代码中补充治疗×分层交互项；若因事件数少不做，明确标注为假设生成。）
- [minor] 基线性别和拔牙数不平衡仅通过 MH 分层处理，年龄及 Stitches/Hemostatics/L-PRF 等术中措施未做多变量校正，仍可能存在残余混杂。（证据：pack/private/reference.md#L39; pack/private/reference.md#L66; pack/stages/3/public/data/README.md#L14-L15；建议：增加基线表并按年龄、合并症和术中措施做敏感性分析或多变量模型，或在结论中更明确限定为未校正的粗分层探索结果。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 三阶段是真正的研究递进，并非把同一问题换参数重算：阶段 1 先确认主要终点阴性并以随机化基线平衡收口，阶段 2 用新增的出血时点与拔牙数把「总体无效」拆成「早期无效 + 多牙延迟方向相反」的效应修饰问题，阶段 3 再引入 NOAC 种类、CHADS-VASc 与安全性终点，用 MH 分层与三族多重比较把阶段 2 的探索信号降级为假设。每阶段的产出都是下一阶段的前提（阶段 2 明确要求「下一步还需要哪些变量来排除混杂与多重比较」，阶段 3 恰好补上这些变量）。 | pack/task.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 新证据能改变下一步 | 25 | 4 | 新资料确实能翻转或修正结论：阶段 1 仅得总体 RR 0.925、p≈0.763 的阴性结论；阶段 2 加入时点后暴露早期几乎相同（23.6% vs 24.1%）而延迟下降（6.6% vs 15.2%，p≈0.052），且 ≥2 颗牙延迟 5/61 vs 16/57（p≈0.0072）与 1 颗牙方向相反（2/45 vs 1/55），同时发现拔牙数（3.06 vs 2.63）与性别基线不平衡，直接改变下阶段问题；阶段 3 再加入 NOAC 分层（无单一驱动且均不显著）、CHADS-VASc 分层与 MH 校正，使 0.0072 的多牙信号在 Holm 校正后变为 adj p≈0.065、并按拔牙数与性别联合分层后 RR≈0.39，结论从「可能有效」收敛到「确证阴性 + 探索性假设」。 | pack/private/reference.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md |
| 可交互完成性 | 20 | 4 | 数据规模小且自洽（218 行；阶段 1 6 列、阶段 2 8 列、阶段 3 31 列，行数与分组数一致：TXA 106 / Placebo 112），所需变量全部有对应列，包括 13 个 yes/no 终点的原始列与 4 个 NOAC 剂量字符串列；README 明确了缺失值、字符串剂量、早期与延迟可同时为 1、no. 与人次口径差异、以及 Non-oral 只有复合列无法拆分等坑点，避免了无法收敛的追问。交付物（分组汇总 CSV、分层 2×2、校正表、analysis.py）一个脚本即可产出，轮次内可完成。 | pack/stages/3/public/data/README.md; pack/stages/2/public/data/README.md; pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv; pack/stages/3/goal.md |
| 验收条件可检查性 | 20 | 4 | 验收条件基本是可机器或人工逐条核对的硬指标：给出三阶段计数与分母（28/106 vs 32/112、25/106 vs 27/112、5/61 vs 16/57 等）、RR/CI、Fisher p、相关系数（+0.22 / −0.09 / 0.07）、MH RR（延迟≈0.40、口腔≈0.88 / 0.94 / 0.90）、三族 Bonferroni 阈值（0.00385 / 0.00556 / 0.00833）与 Holm 最小 adj p（0.44 / 0.065 / 0.11）、安全性终点及再次干预缺失分母 105，并对结构产物（≥3 张证据 CSV、可复现代码、禁止提前使用未来阶段变量）与结论措辞（确证/探索区分、不给个体临床建议、futility 提前终止等局限）各有要求。少数数值只写「约」，未给容差，属可接受级瑕疵。 | pack/acceptance.md; pack/stages/3/public/data/README.md |
| 题目区分度 | 15 | 3 | 题目本身高度具体（EXTRACT-NOAC 拔牙 TXA 漱口的时点分离 + 手术负荷效应修饰 + 多重比较下的信号衰减），不是通用回归或数据清洗题，且「阴性主要终点 → 亚组信号 → 校正后消失 → 确证研究样本量」的决策链路有辨识度。但其分析骨架仍是「公开 RCT 的二次探索性亚组分析 + 分层 MH + Holm」，与同批若存在其他临床试验二次分析包可能在方法模板上近似；区分度主要来自数据与具体假设而非任务类型。 | pack/task.md; pack/provenance.md; pack/stages/3/goal.md |

关键问题：
- [minor] 阶段 3 的 A 族「13 个终点」未在 goal.md 或 acceptance.md 中逐条列出终点名称，需研究者自行从 31 列中筛出 yes/no 结局列；阶段 3 也未明确 B 族亚组的具体分层定义（仅在 goal 第 3 条以括号给出），存在与验收表口径对不齐的风险。（证据：pack/stages/3/goal.md 第 3 条 vs pack/acceptance.md 阶段 3 第 4 条；pack/private/reference.md 列出 13 个终点清单；建议：在 stages/3/goal.md 中显式列出 A 族 13 个终点列名与 B 族 9 个亚组的分层定义，或注明「终点集合以 stage3 CSV 中全部 yes/no 结局列为准」。）
- [minor] MH 分层 RR 的加权方式未在题面规定，参考答案注明使用按层样本量加权（分层加权），否则 4 层性别×拔牙数联合分层的 RR 可能复现不出 0.39/0.90。（证据：pack/private/reference.md「按层样本量加权，不是未加权」vs pack/stages/3/goal.md 第 2 条仅写「Mantel–Haenszel（或等价分层）方法」；建议：在 stage 3 goal 中补充「MH RR 采用标准分层加权（可报告加权与未加权两种）」，或在 acceptance 中给出允许区间。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 4 | 我用 audit/verify_reference.py 从三个公开 CSV 独立重算了参考答案中的锚点，全部吻合：阶段1 主要终点 28/106 vs 32/112、RR 0.925 (0.600–1.424)、Fisher p=0.7629；事件次数 46 vs 85（46/85=0.541，均值 0.434 vs 0.759，比值 0.572）；性别 F 25/106 vs 48/112（p=0.0027）；年龄均值 74.79 vs 72.70；早期和延迟均出血 16 例；阶段2 全部 10 个 2x2 表的计数、RR、CI、p 逐一吻合（含 0/14 vs 7/18 p=0.0105、2/45 vs 1/55 p=0.5867）；拔牙均值 3.057 vs 2.634、≥2 颗 61/106 vs 57/112；r(teeth,VAS)=0.071、r(teeth,oral)=0.221、r(VAS,oral)=-0.087、VAS=0 仅 2 例且均出血；阶段3 四个 NOAC 分层与两个 CHADS-VASc 分层计数/p 全吻合，NOAC 四层分母合计 61/106 vs 57/112，误用全队列 Rivaroxaban 5/38 vs 10/40 也吻合；MH 分层 RR（拔牙数 0.403/0.883，性别 0.403/0.935，联合 0.390/0.899）吻合；13 个终点表全部计数与 p 吻合；Holm 三族及合并 28 检验最小 adj p（0.4377/0.0647/0.1085/0.2013）与 Bonferroni 阈值（0.00385/0.00556/0.00833）吻合；样本量 58/组（0.281 vs 0.082，α=0.05，80% power）吻合。 | pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv; pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv; pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv; audit/verify_reference.py |
| 引用可追溯 | 25 | 4 | 每个关键数字都能对应到阶段文件、具体列名与人群条件（如“在 ≥2 颗牙层内延迟出血”“≥2 颗牙层内按 CHADS-VASc ≤3/≥4 分层”“分母 106/112 或 105/112”），并明确指出分母差异（再次干预 TXA=105，因 1 例缺失）。参考答案区分了由本包可复算的数值与论文报告值（RR 0.92/P=0.72、rate ratio 0.57、futility 终止），后者标注为外部来源；未发现悬空引用或无法对应到数据的锚点。 | pack/private/reference.md:5; pack/private/reference.md:37; pack/private/reference.md:40-58; pack/stages/3/public/data/README.md:21; audit/verify_reference.py |
| 数据完整性 | 20 | 4 | 三阶段 CSV 均 218 行、列数分别为 6/8/31，与 provenance/README 一致；分组 106/112 与 README 一致；随访全部为 7 天；年龄 25–93、拔牙数 1–19、VAS 0–9 与 README 范围一致；stage1/2/3 逐行 Study Arm 对齐（无错位/重复）；early OR delayed 恒等于 oral（0 例矛盾），早期和延迟均出血 16 例与参考答案一致；唯一缺失为 1 例 TXA 的 Re-interventions 列（空值），与 README 的“分母 105”说明一致；NOAC 四列每例恰有一个非 0 值（0 例异常），剂量列为字符串已在 README 说明；无重复行。 | pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv; pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv; pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv; pack/provenance.md:13-16; pack/stages/3/public/data/README.md:21; audit/verify_reference.py |
| 来源与许可 | 15 | 3 | provenance 明确列出论文 DOI（10.1371/journal.pmed.1003601）、数据 DOI（10.5281/zenodo.4621031，concept 10.5281/zenodo.4621030）、发布日期、标题与许可 CC-BY-4.0，并给出作者/期刊/归属信息，基本满足 CC-BY 署名要求；派生规则（按列子集派生、行数不变）与隐私说明清楚。扣分点在于这些元数据无法仅凭题包独立验证：source_data/EXTRACTNOAC_FAS.xlsx 与 zenodo_record.json 未随包提供，SHA-256 校验值无法复算，CC-BY-4.0 只是声明而非可核对证据（Zenodo record 中的 license 字段不在包内）。 | pack/provenance.md:4-11; pack/stages/1/public/data/README.md:3; audit/verify_reference.py |
| 不确定性与局限 | 10 | 4 | 参考答案主动说明：主要终点阴性且数据不支持结论；亚组/次要终点为探索性、未校正、事件数少；未做多变量模型、仅做 MH 分层敏感性分析，不能排除残余混杂；未做交互检验的功效限制；VAS 不是拔牙数的好替代（r=0.071），不应作机制证据；非口腔出血只能看复合列、无法拆分成分，且明确说这些成分不能由本包复算；无纤溶标志物、时点分离仅为机制假设；NOAC 剂量为字符串未做剂量-反应；试验因 futility 提前终止、7 天随访；明确不给个体临床建议，并给出确证试验方向与每组约 58 例的样本量估算。 | pack/private/reference.md:29-33; pack/private/reference.md:59-69; pack/acceptance.md:25; audit/verify_reference.py |

关键问题：
- [minor] provenance 中的原始文件校验信息（source_data/EXTRACTNOAC_FAS.xlsx 与 zenodo_record.json 的 SHA-256、Zenodo metadata.license.id）无法在题包内独立核实，因这些文件未随包提供。（证据：pack/provenance.md:6,9-11；pack/ 目录仅含 public CSV、README、goal 与文档；建议：在 provenance 或包内附带 source_data/SHA256SUMS 与 zenodo_record.json 的相关字段摘录（许可、DOI、related_identifiers），或注明校验值仅在构建目录可核。）
- [minor] 少数引用值来自论文而非本包数据（RR 0.92/0.60–1.42、P=0.72、rate ratio 0.57/0.31–1.05、futility 提前终止），无法由公开 CSV 复算，仅能作为外部文献引用核对。（证据：pack/private/reference.md:9-10,64；公开 CSV 无模型校正后的 p 或 futility 字段；建议：在参考答案中把这些数值统一标注为“论文报告值，不可由本包 CSV 复算”，并给出论文表/段位置（如 Table 2、摘要 Limitations），避免与可复算锚点混排。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "主要终点 TXA 28/106 vs Placebo 32/112，RR 0.925 (0.600–1.424)，Fisher p=0.7629",
      "reference": "28/106 vs 32/112, RR 0.925, p=0.7629",
      "recomputed": "28/106 vs 32/112, RR 0.925 (0.600–1.424), p=0.7629",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "事件次数 46 vs 85；人均 0.434 vs 0.759；比值 0.541 与 0.572",
      "reference": "46/85, 0.434/0.759",
      "recomputed": "46 vs 85; 0.434 vs 0.759; 46/85=0.541; 0.572",
      "status": "matched",
      "source": "pack/stages/1/public/data/EXTRACTNOAC_FAS_stage1.csv"
    },
    {
      "claim": "女性 25/106 vs 48/112，p=0.0027",
      "reference": "25/106 vs 48/112, p=0.0027",
      "recomputed": "25/106 vs 48/112, p=0.0027",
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
      "claim": "16 例患者早期和延迟均出血",
      "reference": "16",
      "recomputed": "16",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "早期 25/106 vs 27/112，RR 0.978 (0.609–1.573)，p=1.0000",
      "reference": "25/106 vs 27/112, p=1.0000",
      "recomputed": "25/106 vs 27/112, RR 0.978 (0.609–1.573), p=1.0000",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟 7/106 vs 17/112，RR 0.435 (0.188–1.007)，p=0.0520",
      "reference": "7/106 vs 17/112, p=0.0520",
      "recomputed": "7/106 vs 17/112, RR 0.435 (0.188–1.007), p=0.0520",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "≥2 颗牙延迟 5/61 vs 16/57，RR 0.292，p=0.0072",
      "reference": "5/61 vs 16/57, p=0.0072",
      "recomputed": "5/61 vs 16/57, RR 0.292 (0.114–0.745), p=0.0072",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "1 颗牙延迟 2/45 vs 1/55，RR 2.444，p=0.5867",
      "reference": "2/45 vs 1/55, p=0.5867",
      "recomputed": "2/45 vs 1/55, RR 2.444 (0.229–26.094), p=0.5867",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "2 颗牙延迟 0/14 vs 7/18，p=0.0105",
      "reference": "0/14 vs 7/18, p=0.0105",
      "recomputed": "0/14 vs 7/18, p=0.0105",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "≥3 颗牙延迟 5/47 vs 9/39，RR 0.461，p=0.1485",
      "reference": "5/47 vs 9/39, p=0.1485",
      "recomputed": "5/47 vs 9/39, RR 0.461 (0.168–1.262), p=0.1485",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "≥2 颗牙口腔出血 19/61 vs 24/57，RR 0.740，p=0.2532",
      "reference": "19/61 vs 24/57, p=0.2532",
      "recomputed": "19/61 vs 24/57, RR 0.740 (0.457–1.197), p=0.2532",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "≥2 颗牙早期出血 17/61 vs 20/57，RR 0.794，p=0.4322",
      "reference": "17/61 vs 20/57, p=0.4322",
      "recomputed": "17/61 vs 20/57, RR 0.794 (0.465–1.358), p=0.4322",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "延迟 VAS≥4 4/60 vs 10/65，p=0.1595；VAS≤3 3/46 vs 7/47，p=0.3161",
      "reference": "4/60 vs 10/65 p=0.1595; 3/46 vs 7/47 p=0.3161",
      "recomputed": "4/60 vs 10/65 RR 0.433 p=0.1595; 3/46 vs 7/47 RR 0.438 p=0.3161",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "拔牙数均值 3.06 vs 2.63；≥2 颗 61/106 vs 57/112",
      "reference": "3.06 vs 2.63; 61/106 vs 57/112",
      "recomputed": "3.057 vs 2.634; 61/106 vs 57/112",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "r(teeth,VAS)=0.071, r(teeth,oral)=+0.221, r(VAS,oral)=-0.087; VAS=0 仅 2 例均出血",
      "reference": "0.071 / +0.221 / -0.087; 2 例",
      "recomputed": "0.0710 / +0.2212 / -0.0867; 2 例均出血",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "NOAC 分层（≥2 颗牙延迟）Rivaroxaban 4/21 vs 9/22 p=0.1854；Apixaban 1/16 vs 5/17 p=0.1748；Edoxaban 0/14 vs 2/11 p=0.1833；Dabigatran 0/10 vs 0/7 p=1.0；合计 61/106 vs 57/112",
      "reference": "计数与 p 如上",
      "recomputed": "4/21 vs 9/22 RR 0.466 p=0.1854; 1/16 vs 5/17 RR 0.212 p=0.1748; 0/14 vs 2/11 p=0.1833; 0/10 vs 0/7 p=1.0; 分母 61/106 vs 57/112",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "全队列 Rivaroxaban 5/38 vs 10/40（反例）",
      "reference": "5/38 vs 10/40",
      "recomputed": "5/38 vs 10/40",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "CHADS-VASc ≤3 2/25 vs 9/24 RR 0.213 p=0.0181；≥4 3/36 vs 7/33 RR 0.393 p=0.1767",
      "reference": "如上",
      "recomputed": "2/25 vs 9/24 RR 0.213 p=0.0181; 3/36 vs 7/33 RR 0.393 p=0.1767",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "MH 分层 RR：拔牙数 0.403/0.883；性别 0.403/0.935；性别×拔牙数 0.39/0.90",
      "reference": "0.403/0.883; 0.403/0.935; 0.39/0.90",
      "recomputed": "0.4031/0.8826; 0.4032/0.9351; 0.3901/0.8993",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "性别分层延迟：女 1/25 vs 6/48；男 6/81 vs 11/64",
      "reference": "1/25 vs 6/48; 6/81 vs 11/64",
      "recomputed": "1/25 vs 6/48; 6/81 vs 11/64",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "13 个终点计数、RR 与 Fisher p（表）",
      "reference": "表列 13 行",
      "recomputed": "13 行全部逐项吻合（含 4/105 vs 10/112，p=0.1685）",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "Holm 校正：A 族最小 adj p=0.4377，B 族 0.0647，C 族 0.1085，合并 28 检验 0.2013；阈值 0.00385/0.00556/0.00833",
      "reference": "如上",
      "recomputed": "0.43773 / 0.06471 / 0.10846 / 0.20131；阈值 0.00385 / 0.00556 / 0.00833",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv, pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "确证试验样本量每组约 58 例（0.281 vs 0.082，α=0.05 双侧，80% power）",
      "reference": "58/组，共约 116",
      "recomputed": "58/组",
      "status": "matched",
      "source": "pack/stages/2/public/data/EXTRACTNOAC_FAS_stage2.csv"
    },
    {
      "claim": "严重出血 1 例、血栓 1 例、临床相关 14 例",
      "reference": "1 / 1 / 14",
      "recomputed": "1 / 1 / 14",
      "status": "matched",
      "source": "pack/stages/3/public/data/EXTRACTNOAC_FAS_stage3.csv"
    },
    {
      "claim": "论文报告 RR 0.92 (0.60–1.42)、P=0.72、rate ratio 0.57 (0.31–1.05)、futility 提前终止",
      "reference": "论文值",
      "recomputed": "无法从题包复算（仅能确认数据方向与 0.572 一致）",
      "status": "unchecked",
      "source": "pack/private/reference.md:9-10,64"
    },
    {
      "claim": "CC-BY-4.0 许可与 source_data SHA-256 校验值",
      "reference": "CC-BY-4.0；两个 SHA-256",
      "recomputed": "无法核实，source_data 与 zenodo_record.json 不在题包内",
      "status": "unchecked",
      "source": "pack/provenance.md:6,9-11"
    }
  ],
  "scripts": [
    "audit/verify_reference.py"
  ],
  "limitations": "环境无 scipy，Fisher 精确检验使用自实现的超几何双侧检验（与 scipy 结果一致性由与参考答案 p 值吻合间接验证，误差 <0.0001）；未使用网络，因此论文报告的数值、Zenodo 元数据与 CC-BY 许可、原始 xlsx 的 SHA-256 均无法独立核实；未重跑课题组的 build_public_data.py（不在包内），仅核对 public CSV 内部一致性与行列数。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-6d8bacde7138d2b82993d219e312c68d74d04cc8ba0712015fb89f30fb6544fe`
- 科研协作设计专家：`local-8312c6d7378bf4fc8a41b007f03302d572f0cecbb75c5012d25e5f0293cb223a`
- 证据审计专家：`local-40a098e19f8e8748e263cceab0a79a8505230ceb7279ce6cc1b950a5436ac3f0`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 人工决定

- 决定：`approve`
- 备注：用户 2026-12-31 对话明确全部批准
- 时间：2026-12-31T22:57:59+08:00

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
