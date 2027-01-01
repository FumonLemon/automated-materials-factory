# 数据说明（阶段 1）

## 文件
- `coughsperday_stage1.csv`：809 行 × 12 列，64 例参与者的「咳嗽记录日」表。
  由原始 `coughsperday.csv` 按列截取得到（只保留咳嗽相关列）；行顺序与原始文件一致，
  数值逐格未改动。`NA` 表示缺失（字符串，不是 0）。

## 列
- `cod_pac_st`：参与者研究编号（64 个不同值；同一编号多行 = 多次记录）。
- `cough_day`：该次咳嗽监测相对治疗开始的天数（可为负；含 `NA`）。
- `target_day`：「匹配日」变量，把不等距的实际监测日对齐到研究设计的访视日：
  0 = 第 −3～0 天中最接近的一次；3 与 7 = ±2 天中最接近的一次；4/21/30/45/60 = ±5 天中最接近的一次；
  −1 −3 −2 1 2 4 5 6 8 9 10 11 12 13 = 精确当天（原始 codebook 定义）。
- `target_day2`、`target_day2_squared`：`(target_day+4)/10` 及其平方（论文模型用自变量），非分析必需。
- `coughs_per_day`：该记录内的咳嗽事件数（coughs）。
- `epochs_per_day`：该记录内的咳嗽发作数（episodes = 以 ≥2 s 间隔切分的咳嗽串）。
- `totalhours`：该次记录的总小时数。**注意：不只是 24 小时**，1～24 小时不等。
- `cough_rate`：`coughs_per_day / totalhours`（咳嗽事件/小时）。
- `epoch_rate`：`epochs_per_day / totalhours`（咳嗽发作/小时）。
- `low_cough`：是否「无咳嗽」——`cough_rate ≤ 0.7` 记为 1，否则 0（`NA` 行同 `cough_rate`）。
- `coughconversion`：论文/数据作者提供的咳嗽转阴指示，单调 0/1：某行起为 1 表示该例在该日
  已达到「咳嗽转阴」。每例的咳嗽转阴天 = 该例第一个 `coughconversion == 1` 的 `target_day`。

## 已知数据特性（需在报告中处理，不要当 bug 忽略）
- 809 行中 `cough_rate` 有效 661 行，148 行为 `NA`（当日无可用咳嗽记录）。
- `epochs_*` 与 `coughs_*` 是两套计数，单位不同，不要混用。
- `target_day` 取值到 60 之后还有少量行（65/68/75/77/88/94/111），这些行的 `cough_rate` 全为 `NA`。
- `coughconversion` 的定义（原始 codebook 文字：两次连续 `cough_rate ≤ 0.7` 记录中的第一次）
  与按 `low_cough` 逐行复算的结果**并不一致**——阶段 1 要求你把两者都算出来并报告差异。
  （作者提供的 `coughconversion` 标记比“首次 low_cough”晚得多，说明其内部计算口径与逐行阈值并不等价；
  以你复算结果为准，不要假设该列可由 `low_cough` 直接推出。）
