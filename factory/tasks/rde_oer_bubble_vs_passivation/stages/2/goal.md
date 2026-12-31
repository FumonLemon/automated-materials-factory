阶段 2：加入溶解数据。公开 `dissolution_metrics.csv`（4 个条件块 × GC/Au/Ti：`dissolved_ir_pct` 与 `sicpms_over_sgal`，来自 `Fig.2B/C/E/F/H/I/K/L`）与 `data_contract.md`；阶段 1 的 CSV 仍在工作区。

任务：
1. 按 `block` 把 `dissolution_metrics.csv` 与阶段 1 的 `chrono_summary.csv` 通过 `chrono_panel` 合并，得到 12 行 (block, substrate, E_end, dissolved_ir_pct, sicpms_over_sgal) 表；说明块↔panel 配对是按图号顺序的推断，且四块之间的条件未公开。
2. 检查两个溶解指标与终点电位是否同向：在每个 block 内给出 `dissolved_ir_pct` 与 `sicpms_over_sgal` 的最大/最小基底；统计 Ti、Au、GC 各自在 4 个 block 的取值范围与均值；指出是否存在反例（如某一指标并非 Ti 最高）。
3. 用 12 行做描述性相关（Pearson 与 Spearman 均报告）：`dissolved_ir_pct` vs E_end、`sicpms_over_sgal` vs E_end；说明该相关系数主要来自基底分组（Ti 同时高电位与高 SICPMS/Sgal），不是独立重复实验的推断统计。
4. 把结果与阶段 1 的候选假设逐一对照：如果“催化剂 Ir 溶解导致电位飙升”成立，哪个基底应溶解最多、哪个电位最高？数据是否一致？哪个假设被削弱/排除，哪个仍未被本阶段数据检验？明确指出 `SICPMS/Sgal` 的含义与单位在数据集中未定义，不能当作腐蚀速率或溶解量的替代量。
5. 写下下一批最有判别力的数据是什么（例如：表面氧含量随时间、无气泡滞留的几何对照、基底自身的腐蚀产物/溶解金属），以及它们各能区分什么。

更新 `submission/report.md`（保留阶段 1 内容并补充本阶段结论）与 `evidence/` 汇总表和代码。不得把 12 行描述性相关说成统计显著或因果；不得给 `SICPMS/Sgal` 编定义。
