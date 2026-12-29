可检查验收条件（路径相对任务工作区）：

1. 文件存在性：
   - work/al2618/stage1/data_dictionary.md、trend_summary.csv、repeat_scatter.csv、notes/stage1_observations.md、figures/hardness_vs_logtime_by_temp.png
   - work/al2618/stage2/hypotheses.md、hypothesis_tests.csv、analysis_stage2.py、notes/stage2_findings.md
   - work/al2618/stage3/robustness.csv、reproducibility.log、final_report.md、evidence_table.csv、decision.md

2. 数据与证据：
   - data_dictionary.md 覆盖 Average / Individual values / Individual values creep 三张表，字段含单位与缺失说明；缺失单元列出数量或明确写 PLACEHOLDER。
   - repeat_scatter.csv 含 mean、sd、range、n 四列，n 为单值时 sd/range 标 NA 并统计此类条件数量。
   - hypotheses.md 至少含 H1（温度–时间软化关系）、H2（平台）、H3（蠕变加速软化）三条，每条有操作化指标、检验方法、判定规则。
   - hypothesis_tests.csv 每行含 hypothesis_id、test、statistic、p_value_or_ci、n、conclusion∈{支持,不支持,证据不足}；H3 若同条件不重叠，结论必须为「证据不足」或明确标注比较为非配对描述性。
   - evidence_table.csv 每行含 conclusion_id、source_sheet、filter、metric、value、robust(bool)；报告 final_report.md 中所有具体数值须能在 evidence_table.csv 找到同值行，否则为 PLACEHOLDER。

3. 代码可复现：analysis_stage2.py 在干净环境可执行（无硬编码绝对路径，依赖列在文件头或 requirements 注释中）；reproducibility.log 记录 Python 版本、关键库版本、运行命令与随机种子（若有抽样/置换）。

4. 结论与局限：final_report.md 包含背景、数据、方法、结果、结论、局限（至少 3 条）与后续实验建议；decision.md 给出材料选型判断或明确「数据不足以支撑」，不允许只给模糊表述。

5. 诚实性检查（人工/脚本抽查）：不得出现未标 PLACEHOLDER 的凭空数值；至少一条假设被报告为「证据不足」或在 robustness.csv 中显示结论对敏感性检验不稳健。

6. 溯源：provenance.md 含数据 DOI/URL、访问日期、下载文件名与（如可得）校验和，以及「许可待核对」字样。
