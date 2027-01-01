# 3.4 Ah Li–S 软包电池 10–50 °C 循环老化：shuttle 否证、阻抗分区与高电压平台收缩的判别

- 领域：电池老化 / 电化学（锂硫、软包电池）
- 来源：Zenodo 16527416（DOI 10.5281/zenodo.16527416），论文 Capková et al., *Chemical Engineering Journal* 2025, DOI 10.1016/j.cej.2025.170341；许可 CC-BY-4.0
- 是否可上传：否（草稿；`not_for_upload: true`）

## 研究背景

同一批 3.4 Ah Li–S 软包电池在 10/20/30/40/50 °C（0.1C 充/0.2C 放）以及若干倍率组合（0.1C/0.5C、0.1C/1C、0.2C/0.2C、0.3C/0.2C）下做循环老化，测了归一化容量、高/低电压平台容量与 Coulombic efficiency、shuttle current、10 %/70 % DOD 电阻、EIS 等效电路分量（Re/Rint/Rct/Rdiff，DOD15/DOD70）、dV 峰位置/高度/宽度（Cell1/Cell2），以及若干示例原始曲线。数据集未给 shuttle/resistance/EIS 的单位，未说明 errorbar 定义，0008/0009 无电芯标签；条件块之间可能存在重复测试，需自行核对。

要回答的问题：10–50 °C 之间循环寿命为何非单调？shuttle current 能否解释寿命排序？低温早衰由界面/欧姆/扩散阻抗与高电压平台变化主导，还是 polysulfide shuttle 主导？哪些结论被数据支持、哪些只能标为未决？

## 三阶段

1. 阶段 1 探索与发现：容量/寿命、HV/LV 平台占比、CE 与 shuttle current；检验 shuttle 是否排序寿命，检验温度老化是否单调以及平台占比如何演变。
2. 阶段 2 假设与研究：加入 10/70 % DOD 电阻与 EIS 分量表，把阻抗增量按 Re/Rint/Rct/Rdiff 分区，检验阶段 1 假设、检查倍率差异与数据异常。
3. 阶段 3 验证与决策：加入 Cell1/Cell2 的 dV 峰追踪与示例 EIS/dV-dQ 曲线，比较电芯间分歧与峰位趋势，给出支持/否定/未决结论与后续验证方案。

## 数据释放方式

每个阶段的 `<stage>/public/data/` 只含该阶段可用的派生 CSV（全部由 `evidence/architect_datasets.py` 从 `source_data/` 真实派生，数值逐字保留），并附 `data_contract.md`。早期阶段文件在后续阶段仍可见。禁止编造缺失的单位、重复数、errorbar 定义或实验条件。
