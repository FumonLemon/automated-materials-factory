阶段 2：加入同日匹配的痰检信息，检验咳嗽下降是否与痰菌转阴同步。

新增公开数据：`data/coughsperday_stage2.csv`（809 行 × 18 列，完整日级表，增加 `sputum_day`、`mods2`、`aur2`、`dias_mods`、`modsconversion`、`aurconversion`）。阶段 1 文件仍可使用。跨表/同日比较一律按 `target_day` 匹配，不要按精确 `cough_day == sputum_day` 重算。

要求：
1. 按 `mods2` 分层（POSITIVO / NEGATIVO / Indeterminado / 无痰检）比较 `cough_rate` 的 n、均值、中位与 >0.7 比例。
2. 早期窗口（`target_day <= 7`）重复上述比较：特别关注培养已阴性者的咳嗽率与样本量，判断“咳嗽下降是否简单跟随痰菌转阴”。
3. 在培养阳性样本中计算 `dias_mods`（报阳天数，越长=菌量越低）与 `cough_rate` 的 Spearman（全阳性样本与 ≤7 天窗口分别做），检验菌量-咳嗽单调关系。
4. 导出每例首次 `modsconversion==1`、`aurconversion==1`、`coughconversion==1` 的 `target_day`（转阴天可能落在 60 天右删失）；比较咳嗽转阴天与培养转阴天：同时有的例数、更早/同日/更晚计数、中位差与 Spearman。
5. 在阶段 1 定义的 `coughconversion` 与逐行 `low_cough` 口径不一致时，说明本阶段为何统一采用 `*conversion` 标志，并保留敏感性说明。

产物：`submission/report.md`（阶段 2 部分）与 `evidence/` 新增汇总表/代码。
