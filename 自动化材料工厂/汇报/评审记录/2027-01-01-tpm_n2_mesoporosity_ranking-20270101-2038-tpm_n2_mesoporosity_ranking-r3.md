# 题包评审报告：tpm_n2_mesoporosity_ranking / 20270101-2038-tpm_n2_mesoporosity_ranking-r3

- 轮次：r3 · 状态：`complete` · 决定：`REVISE`
- Rubric：1.0 · 创建：2027-01-01T20:40:57+08:00 · 完成：2027-01-01T20:40:57+08:00
- 人工决定：`待定` · approved_for_roll：`False`

## 角色分数

| 角色 | 分数 | verdict | 摘要 |
| --- | ---: | --- | --- |
| 学科专家 | 68.75 | revise | 问题真实且可证伪、单位与主要混杂控制较好，但公开 N2 元数据缺日期/称样、跨硅碳 Gibbs–Thomson 外推和 DFT/BJH 混比削弱了核心结论，需修订后再评。 |
| 科研协作设计专家 | 100.0 | pass | 三阶段递进清晰，新增证据能实质改变研究结论，数据和验收条件充分可复算，题目区分度高；只有两处来源归属与质量口径表述的小瑕疵，不阻碍完成。 |
| 证据审计专家 | 81.25 | pass | 参考答案的关键数值、趋势、行数与版式判断几乎全部可由公开 CSV 独立复现（峰温/热流±0.01、BET±0.1、总焓≤0.2%、相关系数0.9979、质量冲突22/25），仅存在 4 处局部小瑕疵（C1-bjh block=2 类型误述、非公开元数据引用、C2 低温焓小偏差、C1 depth 量级），不影响核心结论。 |

- **总分：83.33 / 100**（三角色等权平均，最低角色 68.75）

### 学科专家（domain_expert）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 研究假设的科学合理性 | 25 | 3 | 核心问题真实且可证伪：限域水熔融低温峰与 N2 介孔峰是否给出同一孔径排序，并系统讨论了主峰不能判孔、无校准常数只能到排序层面等。但把“峰温越低↔孔径越小”直接外推到硅与碳之间，并据此称 C2 打破一致性，未把接触角/界面能/δ 层差异纳入假设；总孔容也被当成小介孔指标，属于领域上的过度外推。 | pack/task.md#研究背景（缺校准常数、接触角、δ层）; pack/stages/1/goal.md#第5条可证伪假设; pack/stages/2/goal.md#第4条跨模态检验; pack/private/reference.md#阶段2跨模态与打破一致性 |
| 量纲、单位与条件 | 25 | 3 | 温度统一用样品温度（Mettler Ts_C、TA temperature_C），热流 mW、焓 mJ、水量 µL、BET m²/g、孔容 cm³/g STP 及 332.5 mJ/µL 换算均正确；2 vs 1 K/min、TA prefreezing、Mettler 无质量、C1 积分窗截断均已说明。但 N2 公开 CSV 缺日期和称样字段，阶段2要求核对的样品条件无法从公开数据完成，条件元数据不完整。 | pack/stages/1/public/data/data_contract.md#字段与已知限制; pack/stages/3/public/data/data_contract.md#字段与口径; pack/stages/2/public/data/data_contract.md#字段与版式; pack/acceptance.md#阶段2第1条 |
| 对照与可比性 | 25 | 3 | 对 5 个含水量不是重复、C1 两 sheet 不是重复、Niko 外来块须排除、Mettler/TA 速率与热历史混杂、只能在同仪器内排序等控制较扎实。但 C2 与 S1–S3 的 DFT/BJH 峰位跨方法比较未声明，C1 日期/称样在公开数据中缺失，C1/C2 微孔 BET 的适用性也未讨论，削弱了跨材料可比性。 | pack/stages/3/public/data/ta_instrument_headers.csv#method 全为 TPM with prefreezing; pack/stages/2/public/data/n2_report_text.csv#Niko 外来块; pack/private/reference.md#阶段2版式与C1两组; pack/stages/2/public/data/n2_psd.csv#C1-dft/C2、C1-bjh、S1 起始孔宽不同 |
| 数据与结论一致性 | 25 | 2 | 多数峰温、焓、PSD 峰位与公开 CSV 中可核对值一致，S1–S3 排序和 C2 弱信号未决的判断有数据支持。但参考答案声称所有数值来自公开 CSV，却给出公开 CSV 没有的 C1 日期/称样（2022-02-02/0.0892 g、2022-06-03/0.0779 g）；又把 DFT 与 BJH 峰位直接并列、把总孔容排序当作互证失败证据，结论有超出数据支持之处。 | pack/private/reference.md#阶段2第1条与表格; pack/stages/2/public/data/n2_report_text.csv#仅含 item/value_text; pack/acceptance.md#阶段2第1条与第4条; pack/stages/2/public/data/n2_psd.csv#C1-dft/C2 0.504 nm 起，S1 2.425 nm 起 |

关键问题：
- [major] 阶段2要求核对 C1-dft 与 C1-bjh 的日期和称样，验收/参考答案据此给出 2022-02-02/0.0892 g 与 2022-06-03/0.0779 g；但公开 N2 CSV 只有 sheet/block/sample_id/row_order/数值列，report_text 也只有 item/value_text，没有日期或质量字段。该要求无法由公开数据复算，且 reference 的“所有数值均来自公开 CSV”不成立。（证据：pack/stages/2/goal.md 第1条；pack/stages/2/public/data/data_contract.md 字段清单；pack/acceptance.md 阶段2第1条；pack/private/reference.md 阶段2第1条；建议：在 n2_report_text.csv 或新增元数据表公开每块 Date/Mass，或在验收中删除日期/称样核对、仅以 sample_id 差异判定不同批次；同时修正 reference 的复算来源声明。）
- [major] 把“低温峰温越低↔孔径越小”直接用于硅与碳之间的比较，并据此称 C2 打破一致性；但 Gibbs–Thomson 关系含接触角/界面能和 δ 层，硅与碳润湿性不同，缺少这些量时跨材料峰温排序不具唯一孔径含义。（证据：pack/task.md 研究背景（缺校准常数、接触角、δ层）；pack/stages/1/goal.md 第5条；pack/stages/2/goal.md 第4条；pack/private/reference.md 阶段2跨模态/打破一致性；建议：把定量/排序互证限定在 S1–S3 同化学系列；对 C1/C2 明确写出“假设 GT 系数与硅相同才可比较”，并将“碳上被打破”改为“在相同常数假设下的不一致，不能排除润湿性/δ差异”，列入不可判定。）
- [major] 跨模态表中 C1-dft/C2 的 PSD 从 0.504 nm 起（DFT 型），C1-bjh 从 3.14 nm 起（BJH），S1–S3 从 2.4–3.1 nm 起，但数据和文档未给出每块的 DFT/BJH 方法字段；参考答案却把 C2 的 5.369 nm 与 S1 的 5.88 nm 直接并列并称 C2 介孔峰最小。DFT 与 BJH 对 N2 数据的峰位可有系统差异，足以改变 5.37/5.88 的次序。（证据：pack/stages/2/public/data/n2_psd.csv（C1-dft/C2 首行 0.504/0.545 nm；C1-bjh 首行 3.1438 nm；S1 首行 2.425 nm）；pack/private/reference.md 阶段2表；pack/acceptance.md 阶段2 PSD/跨模态；建议：在 n2_psd.csv 或数据契约中加 method 列（DFT/BJH 及 kernel），只做同方法比较；把 C2 的“最小介孔峰”改为待定，并补充 DFT/BJH 系统偏差说明。）
- [minor] 把 N2 总孔容 Vmax 排序与 DSC 低温峰温排序不同列为“打破一致性”的证据；Vmax 包含微孔和全部介孔，不是孔径或小介孔数量的单调指标，不能反证峰位排序。（证据：pack/acceptance.md 阶段2第4条；pack/private/reference.md 阶段2“打破一致性的证据”第3条；建议：删除该项作为互证失败证据，改为“总孔容不能推断小介孔排序”的方法学限制；如需检验，使用同一孔径区间的积分孔容/峰面积。）
- [minor] 对 C1/C2 这类在 <2 nm 有强峰的微孔碳，直接在 0.05–0.30 P/P0 做 BET 线性拟合，未做 Rouquerol/一致性判据；微孔填充会使 BET 表观面积偏差，参考答案只把与仪器文字的差异归因于取点/权重，未讨论 BET 适用性。（证据：pack/stages/2/public/data/n2_psd.csv（C1-dft 0.567 nm dV=1.298；C2 0.545 nm dV=0.992）；pack/stages/2/goal.md 第2条；pack/private/reference.md 阶段2 BET 表；建议：对 C1/C2 标注 BET 仅为表观值、不用于主结论；补充 Rouquerol 检查或改用 t-plot/DR；BET 方法一致性对比只保留 S1–S3。）

### 科研协作设计专家（collab_designer）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 三阶段递进 | 20 | 4 | 阶段 1 在单台 Mettler 上核对速率、识别峰、做焓收支并提出可证伪假设；阶段 2 用 N₂ 独立检验假设，暴露 C2 反例与 C1 非重复；阶段 3 用 TA 多含水量和 .001 仪器头检验稳健性、热历史与质量口径，最后归纳为支持、推翻或未决三类结论。问题类型从发现到假设检验再到验证决策，新增证据所属模态也不同，并非同一问题换参数重复。 | pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md; pack/task.md |
| 新证据能改变下一步 | 25 | 4 | N₂ 数据并未简单确认假设：C2 的介孔峰最小，但 Mettler 上未检出低温峰；C1 两份 N₂ 表的样品不同；总孔容排序与 DSC 低温峰排序不一致。这些结果直接引发阶段 2 的追问，并形成阶段 3 的判别性检验。阶段 3 的 TA 在 S1、C2 的全部 5 个含水量下都显示弱低温特征，且 10/12 µL 只是低于阈值，这又推翻阶段 2 的“C2 无小介孔/单条 Mettler 可判无孔”，改判为“弱信号、未决”；prefreezing 方法头还引入了热历史混杂。 | pack/stages/2/goal.md; pack/stages/3/goal.md; pack/acceptance.md; pack/private/reference.md |
| 可交互完成性 | 20 | 4 | 数据规模和字段足以支撑复算：阶段 1 有 5×2,101 行，阶段 2 有 599+689+18 行，阶段 3 有 94,970 行、25 条曲线。窗口、平滑、prominence、基线、积分、BET 取点、PSD 峰位和 depth 口径都在 goal 与 data_contract 中写明；不需要外部论文常数或额外实验即可产出 report.md、evidence CSV 和代码。 | pack/stages/1/public/data/data_contract.md; pack/stages/2/public/data/data_contract.md; pack/stages/3/public/data/data_contract.md; pack/stages/3/goal.md |
| 验收条件可检查性 | 20 | 4 | acceptance.md 给出了可逐项核对的数值、窗口、阈值、容差、分组和必须报告的异常；还明确要求区分“未检出”与“无特征”、报告阈值敏感性和不确定项，并规定 report.md、evidence 汇总 CSV、可复现代码及来源许可。验收条件基本都能对应具体数值或明确条目，而不只是泛泛的讨论。 | pack/acceptance.md; pack/stages/1/goal.md; pack/stages/2/goal.md; pack/stages/3/goal.md |
| 题目区分度 | 15 | 4 | 题目围绕 Zenodo 20133843 的具体 TPM/N₂ 数据和方法学争议展开，核心区分点是跨模态排序互证、C1 两份表不是重复样品、S1–S3 中的外来 Niko 块、TA 多含水量与 prefreezing、.001 与 xlsx 的质量冲突，以及弱峰检出门槛敏感性。这些结构并非通用模板只更换材料或参数就能复制，因此与单模态孔径排序题的区分度高。 | pack/task.md; pack/provenance.md; pack/stages/2/goal.md; pack/stages/3/public/data/data_contract.md |

关键问题：
- [minor] 阶段 1 把 README 的 1 K min⁻¹ 直接当成 Mettler 曲线的记录速率并要求核对，但 task.md 明确说明“README 的 1 K/min 只属 TA .001”，reference 也注明 README 原文不在公开数据内、Mettler 节未给速率。这使“与 README 冲突”的来源归属无法核对，还可能把 TA 的方法参数误归到 Mettler。（证据：pack/stages/1/goal.md:3,7；pack/task.md:20；pack/private/reference.md:11；建议：改为“题源卡/README 中 1 K min⁻¹ 的记载仅对应 TA .001；Mettler 节无速率记录，请用 Ts/Tr 实测核对并报告约 2 K min⁻¹，说明不能把 TA 的 1 K/min 当作 Mettler 的速率”。验收同步改为只核对实测值及其后果，不要求 README 行号或归属。）
- [minor] 阶段 3 把“质量口径冲突”列为实测总焓/理论潜热 >1 的可能来源，但该比值的分子是 mJ，分母是 332.5 mJ µL⁻¹ × 标称水量，样品质量不参与计算；data_contract 也明确 heat_flow_mW 未按质量归一化，勿再除以 dry_mass_mg。质量冲突只影响 J g⁻¹，不能解释 C1 的 >1 比值。（证据：pack/stages/3/goal.md:20；pack/stages/3/public/data/data_contract.md:17；pack/acceptance.md:31；建议：从 >1 的可能来源中删去“质量口径冲突”，改为标称加水量/实际水体积不符、基线或积分窗纳入非水焓、热流标定或曲线截断；质量冲突只保留在 J g⁻¹ 归一化和质量一致性讨论中。）

### 证据审计专家（evidence_auditor）

| 条目 | 权重 | 分数 | 理由 | 证据 |
| --- | ---: | ---: | --- | --- |
| 参考答案数值可复现 | 30 | 3 | 我用独立脚本重算了阶段1的5条升温速率（Ts 1.99–2.00、Tr 2.00 K/min）和全部峰（主峰/低温峰温度与热流±0.01，prominence 一致到0.01）；总焓（差≤0.2%）、低温占比以及主峰排序跨度0.70 K均可复现。阶段2的块结构、BET（各自差≤0.1 m²/g）、V@0.97、Vmax、回滞、PSD峰位、文字块数值、Niko排除和Pearson 0.9979也均可复现。阶段3的25条曲线点数、主峰跨度0.81/1.01/0.62/0.65/1.31 K、低温特征温度/prominence/depth量级、总焓与潜热比值、22/25质量冲突及各组符号范围、仪器差1.56/1.26/0.82 K均在容差内。有少量小偏差：C2 低温焓30.7 mJ（独立28.2，8%，超出其自称的31–36范围，总焓仅差0.15%）；C1 TA低温depth 0.04–0.07 mW vs 独立0.12–0.27 mW（结论仍为无特征）；S1 depth上限0.48 vs 0.47。核心结论不受影响。 | audit/verify_reference.py; audit/out.txt; pack/stages/1/public/data/mettler_dsc.csv; pack/stages/2/public/data/n2_isotherms.csv; pack/stages/3/public/data/ta_dsc_heating.csv |
| 引用可追溯 | 25 | 3 | 绝大多数关键引用可定位到具体文件、sheet/block/sample_id、水量及曲线（如 C1-bjh 两块 6.702/6.249 nm、S1–S3 block=3 Niko 25 点、S1 592.527 等），数值逐条在 CSV 中复现。但有两点不足：(1) 第19行“S1/S2/S3/C1-bjh 的 block=2 只有文字”，与同一句“C1-bjh 有两个 PSD 块”以及数据矛盾——C1-bjh block=2 是 44 点 PSD 块（6.249 nm），并非纯文字。(2) C1 两个 N₂ 样的日期（2022-02-02/2022-06-03）与称样（0.0892/0.0779 g）不在题包任何公开 CSV 中，无法从公开数据追溯（sample_id 不同这一关键点可从 CSV 验证）。 | pack/stages/2/public/data/n2_psd.csv; pack/stages/2/public/data/n2_report_text.csv; pack/stages/2/public/data/n2_isotherms.csv; audit/out.txt |
| 数据完整性 | 20 | 3 | 行数全部核对一致：mettler 10,505、isotherms 599、psd 689（115+115+100+94+110+36+44+25×3）、text 18、ta 94,970、headers 25；ads+des=n+1（如62+41−1=102）、最高点共用端点、不插值取点、BET 0.05–0.30、外来块排除、C1 两样分报、C1 有效窗截断（−40 °C起）、质量口径阈值 /diff/>0.05 均与 data_contract/provenance 一致；缺测处理和负偏差截断有说明。扣分项是 C1-bjh block=2 类型误述（与数据不符），以及声称 C1 TA 低温 depth 0.04–0.07 mW 无法由数据复现（独立最深局部极小0.12–0.27 mW，−19 °C 处≈0.00）。 | pack/stages/2/public/data/n2_psd.csv; pack/stages/3/public/data/ta_dsc_heating.csv; pack/stages/3/public/data/ta_instrument_headers.csv; audit/verify_reference.py |
| 来源与许可 | 15 | 4 | provenance 明确给出 Zenodo record 20133843、DOI 10.5281/zenodo.20133843、发布日期 2026-05-12、许可 CC-BY-4.0（并注明 Zenodo metadata.license.id 核对时间）、论文 DOI 10.1016/j.micromeso.2026.114416、作者与 isSupplementTo 关系、文件清单与 SHA256 校验结论；参考答案开头亦复述两组 DOI 与 CC-BY-4.0。许可与署名信息齐备（且任务包标注 not_for_upload，未外传）。 | pack/provenance.md; pack/private/reference.md; pack/task.md |
| 不确定性与局限 | 10 | 4 | 极其充分：明确指出“未检出”仅相对本题约定阈值、给出 0.25/0.6/1.0 mW 的阈值敏感性表，承认 C2 在 Mettler 仍有 prom 0.52 弱极小、S1/C2 的 10/12 µL 只是低于自适应阈值；声明 n=3 不显著；列出缺失的校准常数/Gibbs–Thomson 系数/接触角/δ 层且拒绝编造；点明仪器+速率+热历史（TA method=TPM with prefreezing）三因素混杂、Mettler 无质量不能给 J g⁻¹、C1 窗截断破坏可比性、C1 焓>1 不可用、C1 两个 N₂ 样不能当重复、C2 弱特征未决；局限清单完整。 | pack/private/reference.md; pack/stages/3/goal.md; pack/stages/3/public/data/ta_instrument_headers.csv |

关键问题：
- [minor] 参考答案第19行称“S1/S2/S3/C1-bjh 的 block=2 只有文字”，但 C1-bjh block=2 实际是 44 点 PSD 块（峰 6.249 nm，cumA 226.64），与同句“C1-bjh 有两个 PSD 块”自相矛盾。（证据：pack/stages/2/public/data/n2_psd.csv: C1-bjh block=2 44 行；audit/out.txt PSD BLOCKS 段；建议：改为“S1/S2/S3 的 block=2 只有文字；C1-bjh 的 block=1/2 均为 PSD+文字块”。）
- [minor] 第19行给出 C1 两 N₂ 样的日期（2022-02-02、2022-06-03）与称样质量（0.0892 g、0.0779 g），均不在题包公开 CSV 中，无法从公开数据追溯。（证据：pack/stages/2/public/data/n2_isotherms.csv 与 n2_psd.csv 仅含 sheet/block/sample_id/数值，无日期与质量列；建议：注明这些字段来自原始 xlsx 元数据而非公开 CSV，或仅保留可由 sample_id 公开核实的两样结论。）
- [minor] C2 低温区积分焓 30.7 mJ（占比0.009）独立重算为 28.2 mJ（0.0079，约−8%），超出参考答案自称的“独立复算 31–36 mJ”范围；总焓 3575.4 vs 3580.6 仅差0.15%。（证据：audit/verify_reference.py 输出 C2: total=3580.6 low=28.2 share=0.0079；建议：把低温焓敏感区间改为约 28–36 mJ（占比 0.008–0.010），并说明差异源于基线/分段口径。）
- [minor] C1 在 TA 的“低温区局部极小 depth 仅 0.04–0.07 mW”不可复现：独立计算 −19 °C 附近 depth≈0.00 mW，低温区最深局部极小 depth 0.12–0.27 mW（基线噪声/漂移）。结论“C1 无特征”仍成立。（证据：audit/probe_c1_depth.py 与 audit/probe_c1.py 输出；建议：改为“低温区无 −19 °C 级特征，局部极小 depth ≤0.27 mW 属基线漂移量级”。）

证据审计验证记录：

```json
{
  "checked_values": [
    {
      "claim": "阶段1升温速率 Ts 1.99–2.00 K/min、Tr 2.00 K/min",
      "reference": "Ts 1.99–2.00；Tr 2.00",
      "recomputed": "Ts 1.9895–1.9996；Tr 2.0000（5条）",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "主峰 C1 2.24/−23.51、C2 2.71/−33.33、S1 2.63/−22.74、S2 2.06/−29.03、S3 2.76/−21.43 °C",
      "reference": "2.24/2.71/2.63/2.06/2.76",
      "recomputed": "2.238/2.707/2.632/2.059/2.763，热流一致到0.01",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "低温峰 S1 −18.01(prom1.44)、S2 −13.95(3.14)、S3 −12.55(5.07)",
      "reference": "−18.01/1.44, −13.95/3.14, −12.55/5.07",
      "recomputed": "−18.006/1.434, −13.952/3.138, −12.546/5.075",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "弱极小 C1 −6.98 prom 0.12 (thr 0.69)；C2 −17.16 prom 0.52 (thr 0.98)",
      "reference": "−6.98/0.12/0.69；−17.16/0.52/0.98",
      "recomputed": "−6.978/0.121/0.690；−17.156/0.523/0.975",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "总焓 C1 2142.6、C2 3575.4、S1 2699.0、S2 2545.6、S3 2559.8 mJ",
      "reference": "2142.6/3575.4/2699.0/2545.6/2559.8",
      "recomputed": "2143.1/3580.6/2698.3/2545.7/2559.9",
      "status": "matched",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "低温焓 C1 133.5、C2 30.7、S1 128.7、S2 158.9、S3 258.5 mJ",
      "reference": "133.5/30.7/128.7/158.9/258.5",
      "recomputed": "131.5/28.2/126.5/159.5/257.3",
      "status": "mismatch",
      "source": "pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "S1/S2/S3 含 block=3 外来 Niko-PCN600 块 25 点、峰 3.512 nm、文字 194.799/1.093/3.512",
      "reference": "25 点，3.512 nm，194.799/1.093/3.512",
      "recomputed": "S1/S2/S3 block3 各25行 sample_id=Niko-PCN600-1-N2-77K_1，峰3.5121 nm，文字194.799/1.093/3.512",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_psd.csv"
    },
    {
      "claim": "BET C1-dft 507.8、C1-bjh 496.1、C2 529.0、S1 586.0、S2 697.5、S3 699.7",
      "reference": "507.8/496.1/529.0/586.0/697.5/699.7",
      "recomputed": "507.9/496.2/529.0/586.0/697.6/699.8",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_isotherms.csv"
    },
    {
      "claim": "V@0.97=521.7/539.8/270.6/409.7/680.1/605.2；Vmax=799.1/803.7/275.2/443.5/727.4/664.8；回滞 6.0/6.4/52.5/88.7/9.5/7.5",
      "reference": "同上",
      "recomputed": "全部一致（吸附支取最接近点，不插值）",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_isotherms.csv"
    },
    {
      "claim": "PSD峰 C1-dft 0.567/6.83、C2 0.545/5.369、S1 5.880、S2 7.032、S3 7.310、C1-bjh 6.702/6.249",
      "reference": "同上",
      "recomputed": "0.567/6.83, 0.545/5.369, 5.88, 7.032, 7.31, 6.7019/6.2491",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_psd.csv"
    },
    {
      "claim": "C1-bjh 文字块 Surface Area 188.093/226.640 等于 PSD 块最大累计面积而非 BET",
      "reference": "188.093/226.640",
      "recomputed": "PSD 块 cumA 最大 188.09/226.64，文字值完全一致；独立 BET=496.2",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_report_text.csv"
    },
    {
      "claim": "Spearman=1.00、Pearson=0.9979（三点）",
      "reference": "1.00 / 0.9979",
      "recomputed": "1.00 / 0.9979",
      "status": "matched",
      "source": "pack/stages/2/public/data/n2_psd.csv"
    },
    {
      "claim": "TA 主峰随水量：C1 1.30/1.24/1.38/1.76/2.05、C2 0.23/0.64/0.62/0.95/1.24、S1 …、S2 …、S3 …",
      "reference": "跨度 0.81/1.01/0.62/0.65/1.31",
      "recomputed": "主峰温度逐条一致（C2 12µL=1.24 为全局极小），跨度 0.81/1.00/0.62/0.65/1.31",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "S1 低温 −19.46/−19.68/−19.56/−19.54/−19.65 prom 0.56/0.50/0.55/0.52/0.50 depth 0.38–0.47；C2 −19.38/−19.32/−19.16/−19.24/−19.27 prom 0.29/0.36/0.34/0.31/0.30 depth 0.15–0.18",
      "reference": "同上",
      "recomputed": "温度/prom 逐条一致；|depth| S1 0.38–0.48、C2 0.15–0.18（符号取决于定义方向）",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "C1 全部无低温特征，depth 仅 0.04–0.07 mW",
      "reference": "0.04–0.07 mW",
      "recomputed": "−19 °C 处 depth≈0.00；低温区最深局部极小 0.12–0.27 mW",
      "status": "mismatch",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "总焓 C1 2372/2450/2835/3963/4448、C2 720/1315/1332/2089/2683、S1 1018/1514/2060/2701/3323、S2 906/1567/1929/2548/3298、S3 884/1543/1958/2593/3097",
      "reference": "同上",
      "recomputed": "2371/2451/2838/3962/4451；715/1312/1329/2086/2681；1014/1512/2057/2701/3322；907/1566/1931/2550/3300；885/1542/1957/2594/3098",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "实测/理论潜热比 C1 1.07–1.78、C2 0.50–0.67、S1 0.76–0.83、S2 0.68–0.83、S3 0.66–0.78",
      "reference": "同上",
      "recomputed": "1.07–1.78、0.50–0.67、0.76–0.83、0.68–0.83、0.67–0.78",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "采样点数 C1 2750/1437/2813/2750/1438；C2 1959/1958/1959/1960/22506；S1 2250/2251/2251/2251/2250；S2 22513/1959/2251/1961/2250；S3 2251/2250/2251/2250/2251",
      "reference": "同上",
      "recomputed": "完全一致",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "|mass_diff_mg|>0.05 为 22/25；C1 +4.24…+6.38；S1–S3 −0.26…−1.48；C2 2 个差 −0.07/−0.10",
      "reference": "22/25 及上述范围",
      "recomputed": "22/25；C1 +4.24…+6.38；S1 −0.26…−0.77、S2 −0.48…−1.39、S3 −0.56…−1.48；C2 仅 −0.10/−0.07",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_instrument_headers.csv"
    },
    {
      "claim": "Q20 平均 vs Mettler：S1 −19.57 vs −18.01(1.56)、S2 −15.21 vs −13.95(1.26)、S3 −13.37 vs −12.55(0.82)；单水量 0.63–1.67 K",
      "reference": "同上",
      "recomputed": "−19.58/1.57、−15.21/1.26、−13.37/0.82；单水量 0.63–1.67 K",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv + pack/stages/1/public/data/mettler_dsc.csv"
    },
    {
      "claim": "TA method 全为 TPM with prefreezing；exotherm UP",
      "reference": "25/25",
      "recomputed": "25/25 TPM with prefreezing，25/25 Exotherm UP",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_instrument_headers.csv"
    },
    {
      "claim": "C1 4/6/10/12 µL 起点约 −40 °C，8 µL 为 −60 °C；其余样品约 −60 °C",
      "reference": "同上",
      "recomputed": "C1: −40.0/−40.0/−60.0/−40.0/−40.0；其余均 −60.0",
      "status": "matched",
      "source": "pack/stages/3/public/data/ta_dsc_heating.csv"
    },
    {
      "claim": "C1-bjh 的 block=2 只有文字",
      "reference": "block=2 文字只有",
      "recomputed": "C1-bjh block=2 是 44 行 PSD（峰 6.249 nm）+3 行文字",
      "status": "mismatch",
      "source": "pack/stages/2/public/data/n2_psd.csv"
    }
  ],
  "scripts": [
    "audit/verify_reference.py",
    "audit/probe_peaks.py",
    "audit/probe_c1.py",
    "audit/probe_c1_depth.py",
    "audit/probe_c2_12.py",
    "audit/probe_scipy.py"
  ],
  "limitations": "只在 pack 公开 CSV 范围内核对（无网络、无 source_data），因此 C1 两 N₂ 样的日期/称样、README 原文、Zenodo 许可与 SHA256 等元数据无法独立核实，只能检查其与 pack 内文本一致。未实现参考答案原脚本的精确 prominence 实现（其 '回升极大' 在密集曲线上对微小抖动更稳健）；本审计用相邻局部极大定义，个别 prominence（如 C1 主峰 20.77 vs 21.03）受平台影响有出入，但不影响峰温、阈值判定与结论。未在统一温度网格上重采样（按原始点计算）；C2 12 µL 主峰的 1.24 °C 检出依赖更稳健的 prominence 定义（全局极小深 −18.98 mW，显然为真实峰）。"
}
```

## Blockers

- 无

## 评审会话

- 学科专家：`local-1c8c05d30ec6632e42fcd03eb972243f81a65270277771ceaf016e893589614f`
- 科研协作设计专家：`local-58a3824ae21467b393e5c29a365f4b9a8b598a59245833e3f862121179388a1c`
- 证据审计专家：`local-72d62920a286f7dc5158d93e2a575d63227d96d924593eb7d7ed793e166d468c`

- 学科专家 模型：deepseek/deepseek-flash
- 科研协作设计专家 模型：deepseek/deepseek-flash
- 证据审计专家 模型：deepseek/deepseek-flash

## 决定口径

- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。
- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。
