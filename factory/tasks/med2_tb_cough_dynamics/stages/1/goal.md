阶段 1：只用日级咳嗽表，建立治疗日咳嗽轨迹与“咳嗽转阴”的定义口径。

公开数据：`data/coughsperday_stage1.csv`（809 行 × 12 列，64 例）与 `data/data_dictionary.md`。只看咳嗽相关列，不含痰检。

要求：
1. 说明数据覆盖与缺失：有效 `cough_rate` 行数、`NA` 行数、`totalhours` 分布（注意记录时长并非都是 24 h）。
2. 按 `target_day` 汇总 `cough_rate` 的均值与中位（至少覆盖 0/3/7/14/21/30/45/60 天），并计算 `target_day` 与 `cough_rate` 的 Spearman 相关；明确指出第 45/60 天样本量下降与记录时长变化对解读的影响。
3. `low_cough` 阈值口径核验：逐行核对 `low_cough == 1` 是否等价于 `cough_rate <= 0.7`。
4. 用两种方式定义每例的“咳嗽转阴天”并比较：(a) 数据自带的 `coughconversion` 首次为 1 的 `target_day`；(b) 逐行按 `low_cough == 1` 首次出现的 `target_day`；(c) 可选：两次连续 `low_cough == 1` 中第一次的天数。量化三种定义给出的例数、中位天与不一致例数。

产物：`submission/report.md`（阶段 1 部分）与 `evidence/` 下的汇总表/可复现代码。不要写死数值，全部从公开 CSV 复算。
