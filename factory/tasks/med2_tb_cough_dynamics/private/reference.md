# 参考答案（仅模拟科学家/评审可见）

TB_COUGH_PRIVATE_REF_Q4X7M2

所有数值均可仅由 `stages/*/public/data/` 的 CSV 复算（参考脚本：`private/verify_reference.py`，输出 `private/verify_output.json`）。

## 阶段 1（`coughsperday_stage1.csv`：809 行 × 12 列，64 例）

- 覆盖：809 行，64 例；`cough_rate` 有效 661 行，`NA` 148 行。
- `totalhours`（有效咳嗽行 n=661）：min 1，max 24，median 21；<24 h 486 行，≤12 h 173 行，恰为 24 h 仅 175 行。记录时长差异大，不能默认每次记录都是整天。
- `low_cough` 口径：661/661 行与 `cough_rate <= 0.7` 完全一致（阈值 0.7 无例外）。
- 治疗日轨迹（`cough_rate`，coughs/h；n、均值、中位）：
  - day 0：26，7.647，4.386
  - day 3：60，4.586，1.640
  - day 7：56，2.089，1.142
  - day 14：53，1.923，1.000
  - day 21：36，1.140，0.079
  - day 30：32，1.452，0.362
  - day 45：9，2.379，1.000
  - day 60：23，2.196，0.235
  - 第 0 天 → 14 天均值下降约 75%。第 45/60 天均值回升但 n 仅 9/23，且晚期记录时长更短/完整 24 h 比例更低，属随访选择与口径效应，不能解读为咳嗽反弹。
- 相关：`target_day` 与 `cough_rate` Spearman = −0.372（n=661）；`target_day` 与 `totalhours` Spearman = −0.193；`totalhours` 与 `cough_rate` Spearman = 0.178。
- 咳嗽转阴定义差异（关键陷阱）：
  - 作者 `coughconversion` 首个 ==1：n=27，中位 30 天，范围 3–60；
  - 按逐行 `low_cough == 1` 首次出现：n=50，中位 4 天，范围 0–60；
  - 按两次连续 `low_cough == 1` 的第一次：n=38，中位 3.5 天，范围 0–30。
  - `coughconversion` 与 first-low 定义在 42/64 例上不一致；24 例没有 `coughconversion` 标记却有 `low_cough == 1` 行。作者标志明显不等于逐行阈值复算，必须显式报告。

## 阶段 2（`coughsperday_stage2.csv`：809 行 × 18 列）

- 痰检覆盖：`mods2` 空（无痰检）383 行；POSITIVO 252 行、NEGATIVO 132 行、Indeterminado 42 行；其中有有效 `cough_rate` 的分别为阳性 173、阴性 77、不确定 28。
- 培养分层咳嗽率（coughs/h）：
  - POSITIVO：n=173，均值 3.707，中位 1.714，>0.7 比例 0.676；
  - NEGATIVO：n=77，均值 1.516，中位 0.125，>0.7 比例 0.338；
  - Indeterminado：n=28，均值 1.417。
  - 总体培养阳性日咳嗽率约为阴性日的 2.4 倍（均值）。
- 早期窗口 `target_day <= 7`：
  - POSITIVO：n=117，均值 4.493，中位 2.458，>0.7 比例 0.701；
  - NEGATIVO：n=7，均值 4.134，中位 2.250，>0.7 比例 0.714。
  - 早期已培养阴性者的咳嗽率与阳性者几乎相同（均值 4.13 vs 4.49）且样本极少 n=7——咳嗽下降不是简单跟随痰菌转阴。
- 菌量-咳嗽：阳性样本中 `dias_mods` 与 `cough_rate` 的 Spearman：全阳性样本（n=173）= −0.176；≤7 天窗口（n=117）= −0.062。无实质单调关联。
- 转阴天（每例首个 flag==1 的 `target_day`，`*conversion` 每例单调 0→1）：
  - `modsconversion`：n=53，中位 30，范围 3–77（77 超过 60 天匹配窗，来自 >60 天行）；
  - `aurconversion`：n=51，中位 21，范围 0–77；
  - `coughconversion`：n=27，中位 30，范围 3–60。
- 咳嗽 vs 培养转阴（同时有两者 n=20）：咳嗽更早 5 例、同日 6 例、更晚 9 例；中位差（培养−咳嗽）= 0 天；两转阴天 Spearman = 0.125（几乎无相关）。→ 不同步/脱耦。
- `coughconversion` 口径沿用阶段 1 说明：若改用逐行 first-low（n=50，中位 4 天）会系统性把咳嗽转阴提前，跨指标比较必须固定口径并做敏感性说明。

## 阶段 3（`participants.csv` 64×10；`24hour.csv` 6408×10）

- `24hour.csv`：6408 行 = 55 例、267 次记录 × 24 小时；每记录恰 24 行；`target_day` −2…60，`treatment_day` −2…60；`validationdiscovery`：discovery 4272 行、validation 2136 行。
- 昼夜节律（按 `hour_of_day_num % 24` 聚合，n=267/小时）：
  - 峰值 14 点：均值 2.296 epochs/h（coughs/h 4.738）；
  - 低谷 22 点：均值 0.554 epochs/h（coughs/h 1.240）；
  - 峰谷差 1.742 epochs/h（约 4.1 倍）；
  - 13 点 1.858、14 点 2.296（1–2 PM 与论文 2.4 量级一致）；1 点 1.064、2 点 0.914（1–2 AM 与论文 1.1 一致）。所有小时中位 `epochs_per_hour` 均为 0，若仅报中位数节律消失。
  - 编码陷阱：`hour_of_day_num` 32 的 `hour_of_day` 文字标签写作 “7-8 AM”（应为 8–9 AM），与 31 重复；按 `% 24` 聚合才正确。
- 治疗期分层（`epochs_per_hour` 均值）：treatment_day 0–3：64 次记录 / 1536 小时，2.613；4–14：171 次 / 4104 小时，1.300；15+：29 次 / 696 小时，0.191。小时级数据同样显示治疗下咳嗽显著下降。
- 稳健性 A（完整 24 h 限制，阶段 2 表的 `totalhours == 24` 行 175 行）：
  - POSITIVO：n=44，`cough_rate` 均值 3.816（中位 2.062，>0.7 0.750）；`epoch_rate` 均值 1.743；
  - NEGATIVO：n=8，`cough_rate` 均值 1.281（中位 0.229，>0.7 0.375）；`epoch_rate` 均值 0.641。
  - 阳性仍明显高于阴性，方向不变。
- 稳健性 B（24 小时记录与同日 `epoch_rate` 核对）：267 次记录全部匹配，日均值平均绝对差 0.0225。按同日 `mods2` 分层（epochs/h）：POSITIVO n=69 均值 1.748，>0.7 比例 0.638；NEGATIVO n=11 均值 0.602，>0.7 比例 0.364。独立小时级样本复现“阳性>阴性”。
- 晚期记录时长（`totalhours`）：day21 n=36 均值 15.64 h（完整 24 h 比例 0.06）；day30 n=32 15.81（0.03）；day45 n=9 12.89（0.00）；day60 n=23 14.91（0.09）。晚期均值受短记录与随访选择影响。
- `participants.csv`：64 行；age 中位 32（18–78）；男 44 / 女 20；prior_TB yes 19 / no 44 / NA 1；首次涂片 0:19、666:5、1:19、2:8、3:13；医院 57 / 7；`ingresmes` NA 9；`day0cough` 仅 26/64 有值，中位 2.364（范围 0.0001–11.10）；`day0cough` 与 age 的 Spearman = −0.222（n=26，功效低）。注意 `day0cough` 单位是 epochs/h，而 `cough_rate` 是 coughs/h，不能直接比较或相减。

## 核心结论与局限

- 结论：治疗下咳嗽率在 14 天内大幅下降，且培养阳性日咳嗽率高于阴性日；但早期已转阴者咳嗽仍高（n=7，均值 4.13 vs 4.49）、菌量指标 `dias_mods` 与咳嗽无单调关联、咳嗽转阴与培养转阴几乎不相关（ρ=0.125，20 例中仅 6 例同日）。因此咳嗽下降与痰菌转阴是**部分脱耦**的，咳嗽不能作为个体痰菌转阴的可靠替代指标；咳嗽监测提供独立的传播风险维度。该结论在限定完整 24 h 记录与独立 24 小时数据后方向不变。
- 局限：单队列 n=64、两家秘鲁医院、HIV 阴性药物敏感 TB 成人；第 45/60 天样本量小且记录短；`coughconversion` 口径不透明且与 `low_cough` 不一致；右删失（60 天上限）；无接触者数据不能估计传播率；无因果机制；`day0cough` 缺失 38/64；观察性数据不能给个体临床建议或跨中心外推。

TB_COUGH_PRIVATE_REF_Q4X7M2
