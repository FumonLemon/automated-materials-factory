# 来源记录

- 数据：Zenodo record 13925474，*Dataset used to write journal article (Post-treatment of high-rate activated sludge effluent via zeolite adsorption and recovery of ammonium-nitrogen as alternative fertilising products)*
- DOI：https://doi.org/10.5281/zenodo.13925474；记录页：https://zenodo.org/records/13925474
- 许可：CC-BY-4.0（Zenodo `metadata.license.id = cc-by-4.0`；`source_data/zenodo_record.json` 复核）；SHA-256 按 `source_data/SHA256SUMS.txt` 校验。
- 论文：Moreno Sayavedra, S., Dockx, L., Sigurnjak, I., Akyol, Ç., & Meers, E. (2024). *Post-treatment of high-rate activated sludge effluent via zeolite adsorption and recovery of ammonium-nitrogen as alternative fertilising products*. Bioresource Technology. DOI: https://doi.org/10.1016/j.biortech.2024.130837
- 绑定说明：Zenodo `related_identifiers` 为 `isSupplementTo` → 10.1016/j.biortech.2024.130837；记录描述写明数据是论文所用数据集。数据发布 2024-10-13，12 个文件（11 xlsx + 1 SpreadsheetML ICP XML）。
- 数据内容：合成 HRAS 废水四个流速的沸石柱突破曲线（R1–R4 平行）、第二套 40 BV/h 突破曲线（R1–R3）、1 M KCl 饱和提取对照、多个再生/回收方法的质量平衡（1A、2A LFD、3A(1A)、A-R-A）与 ICP 阳离子（Ca/Mg/Na/K）。

## 公开数据派生说明

全部由 `build_task_data.py` 从 `source_data/` 真实抽取、未改动原始数值（仅按表头截断格式化空列/模型区，并按列合并为长表、显示精度 4 位小数）：

| 公开文件 | 源文件 / sheet | 派生操作 |
| --- | --- | --- |
| `stages/1/public/data/synth_breakthrough_curves.csv` | `SynthWW_Breakthrough Model_Zeolites_R0-3_Mod.xlsx` `5/10/25/40 BVh` | 解析 `Veff`/`NH4+-N` 四柱列块，按 `flow_bv_per_h, replicate, veff_bv, nh4_n_effluent_mg_l` 展开；每流速柱按列顺序重新编号 R1–R4（源表列头 R0–R3）；5/10/25 BV/h 的 R4 柱源表缺 0 BV 行，补 `(0, C0)`（C0 取自 conditions） |
| `stages/1/public/data/synth_breakthrough_conditions.csv` | 同上 | 取每柱 C0（0 BV 行浓度）、沸石质量、床体积 10 mL、`Q (mL/min)` |
| `stages/2/public/data/hras_series_breakthrough_curves.csv` | `HRASWW_Breakthrough Model_Zeolites_R1-3.xlsx` `R1-3` | 只取 `Veff`/`NH4+-N` 数据区（其后 Thomas/Adams-Bohart/Yoon-Nelson 模型区不取） |
| `stages/2/public/data/hras_series_breakthrough_conditions.csv` | 同上 | C0、质量 10.2 g、床 10 mL、流量 6.7 mL/min 与工作簿 `Wastewater` 单元格原值 |
| `stages/2/public/data/maxsat_kcl_extraction.csv` | `SynthWW_Breakthrough Model_LFD Max Sat-Control_Zeolites_R1-3.xlsx` `BBF` | 取 1 M KCl Extraction 三个样 Z1–Z3 质量、KCl 体积、稀释、原始浓度、湿重/干重 mg N/g、含水率 |
| `stages/3/public/data/recovery_mass_balance.csv` | 6 个 `*Recovery*.xlsx` 的 `Mass Balance`/`BBF`/`RE & BBF`/`BBFs` 的 Average 行 | 汇总 8 行固相 BBF、N 回收量、理论总 N、from-total/from-removed 两种回收率与 loss；空单元格保留空 |
| `stages/3/public/data/icp_cations_sms1_9.csv` | `ICP analysis-Treated wastewater-Adsorption Outputs.xml` `Chosen` + `Metadata` | 按 SpreadsheetML 列位置（处理 `ss:Index` 跳空单元格）取 `Chosen` 第 2 行表头中的 Ca 315.887 / Mg 280.270 / Na 589.592 / K 766.490（首个 Radial 列区块）的 ExtCal.Average，乘以 `Metadata` 稀释倍数（Volumetric flask / Sample V × Dilution）；`Chosen` 样品编号 1–9 按 Metadata 映射为 SMS 1–9 |

## 未纳入公开数据的部分及原因

- `SynthWW_Recovery*` 与 `HRASWW_Recovery*` 的 `Cations` sheet 多数为 `#REF!`，可用阳离子只在 ICP XML 的 `Chosen` 表（并按 `Metadata` 稀释倍数换算）；未另造 cation 数据。
- `Chosen` 表存在同名波长列的重复区块，本包固定使用与 `Averages` 表一致的首个 Radial 列区块（Ca 315.887、Mg 280.270、Na 589.592、K 766.490）；`Chosen` 行含 `ss:Index` 跳空单元格，解析时必须按列位置定位。
- 各 Recovery 工作簿的 `Metadata`、公式区与 `#REF!` 单元格不公开（原始 xlsx 仍保留在 `source_data/` 供追溯）。
- 第二套 40 BV/h 曲线的模型拟合区（Thomas/Adams-Bohart/Yoon-Nelson）不公开，避免被当作实验数据。
- 实验条件中的 pH、温度、具体再生操作细节数据文件未完整记录，不编造；验收只要求报告可复算的公开字段。
- 阶段 1 装柱 `Mass (g)=10.2 g` 未注湿基/干基（`maxsat_kcl_extraction.csv` 的提取质量则明确按湿基处理），包内不替源数据假设，报告须声明基并给两套利用率。
- 阶段 1 的 5/10/25 BV/h R4 柱源表缺 0 BV 行，包内已用 conditions 的 C0 补 `(0, C0)` 后积分（并在 stage1 README 说明）。

## 引用要求

报告需注明数据来源（Zenodo 13925474）、论文 DOI（10.1016/j.biortech.2024.130837）与 CC-BY-4.0 许可；不得把数据声称为本任务原创；不得把未公开/缺失的样品标签或实验条件写成数据表事实。
