阶段 2：假设与研究。

新增公开数据（在 `data/`，阶段 1 数据仍累积可用）：
- `hras_series_breakthrough_curves.csv` + `hras_series_breakthrough_conditions.csv`：第二套沸石柱突破曲线（40 BV/h，C0≈13.6–13.9 mg N/L，3 根平行柱 R1–R3）。注意 conditions 中的 `wastewater_label_in_workbook` 字段为工作簿自身填写的废水标识。
- `maxsat_kcl_extraction.csv`：1 M KCl 饱和提取对照（3 个样 Z1–Z3），含提取液 NH4+-N 原始浓度、按湿重/干重折算的 mg N/g 沸石与沸石含水率。

任务：
1. 用与阶段 1 相同的积分/插值方法，计算这套 40 BV/h 曲线的逐柱 q 与 BT10；与阶段 1 的 40 BV/h 合成水曲线对比（q 比值）。
2. 计算 1 M KCl 可提取的饱和容量（干重 g/kg DW 与湿重 g/kg FW），并计算阶段 1 动态容量对饱和容量的利用率（%）；源表只写装柱 `Mass (g)=10.2 g`，未标湿基/干基，报告须声明假设并同时给出干基（vs 10.68 g/kg DW）与湿基（vs 8.29 g/kg FW）两套换算，不得混用；同时说明该利用率只作 KCl 可提取库的粗略量级参照（KCl 进液约 1320 mg N/L，pH/温度/接触时间未记录，与阶段 1 的 C0≈24.6 mg/L 动态实验不可比）。
3. 判断：动态单次吸附离交换容量上限有多远？第二套曲线的容量下降能否直接归因为“真实污水基质效应”？请显式检查进水 C0 与工作簿废水标注是否与阶段 1 可比。

产物：`submission/report.md` 增补、`evidence/stage2_metrics.csv`（新增曲线逐柱 q/BT10、饱和容量、利用率、与阶段 1 的对比）、可复现代码。
