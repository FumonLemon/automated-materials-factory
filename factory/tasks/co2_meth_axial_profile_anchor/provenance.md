# 来源记录（provenance）

## 数据与论文

- 数据：Zenodo record 17358086（concept 17358085），标题
  *Experimental data for the publication: Measuring spatiotemporal concentration and temperature
  profiles in a tubular fixed-bed reactor for CO₂ methanation*；发布 2026-01-05；revision 4；
  1 个 zip（`Datasets.zip`，131,144 B，内含 9 个制表符 txt）。
- DOI：https://doi.org/10.5281/zenodo.17358086；记录页：https://zenodo.org/records/17358086
- 许可：CC-BY-4.0（`zenodo_record.json` → `metadata.license.id = "cc-by-4.0"`，2027-01-01 核对）。
- 作者：Küchen, Gerrit（ORCID 0009-0003-0482-4947）；Turek, Thomas（ORCID 0000-0002-7415-1966），
  Clausthal University of Technology。
- 绑定：`metadata.related_identifiers` → `relation = isSupplementTo`，
  `identifier = 10.1002/cctc.202501636`，`resource_type = publication-article`。
- 相关论文：Küchen, G., & Turek, T. (2026). *Measuring Spatiotemporal Concentration and
  Temperature Profiles in a Tubular Fixed-Bed Reactor for CO2 Methanation*. ChemCatChem.
  DOI 10.1002/cctc.202501636。
- 文件校验：`Datasets.zip` SHA256 =
  `a584257d4caecb93128a3619d88a27d612bf5e1bfb457353c4de2208259f766c`，
  与 `source_data/SHA256SUMS.txt` 一致；Zenodo 记录的 md5 = `ee5beaeb170108e8aa6870b4f240be02`。

## 派生说明（public 数据如何从源文件来）

- 源包内 9 个文件：`Exp1–4_Steady_State.txt`（各 23 行）、`Exp1–4_Dynamic.txt`
  （660/659/660/660 行）、`Figure5_Effect_Flushing_Time.txt`（81 行）。
- 派生脚本：`evidence/architect_datasets.py`（只用标准库 `zipfile`/`csv`）。直接从
  `source_data/Datasets.zip` 读成员文本，制表符切分、去首尾空白、写出 CSV（`\n` 行尾）。
  **只做分隔符替换（`\t` → `,`）与空白修剪，无取整、无插值、无平滑、无列名重命名、无行增删。**
  已逐行逐格核对：9 个 CSV 的表头与数据行和 zip 内原始 txt 完全一致。
- 阶段递进释放：
  - 阶段 1：`Exp1_Steady_State.csv`。
  - 阶段 2：新增 `Exp2–4_Steady_State.csv` 与 `experiment_conditions.csv`。
  - 阶段 3：新增 `Exp1–4_Dynamic.csv` 与 `Figure5_Effect_Flushing_Time.csv`。
  - 未提前释放的 3 个稳态与 4 个动态文件只在对应阶段首次出现。
- `experiment_conditions.csv` 是**元数据转录**，不是源 txt 的列：取自 `zenodo_record.json`
  → `metadata.description` 里 "List of experiments" 表格（Exp1 T_in=593 K, flow=5.1 L/h；
  Exp2 633 K / 5.1 L/h；Exp3 673 K / 5.1 L/h；Exp4 633 K / 10.1 L/h）。表中
  `catalyst = Ni-Al2O3`、`gas_analysis = mass spectrometry` 同来自 description 正文。
- `data_notes*.md`（3 份）为本次新写的说明文件，只描述列定义、单位、网格与已知缺口，
  不含任何须由做题者算出的数值结论。

## 源数据未包含（因此题面标为缺失，不得编造）

进料配比（只能从稳态 z=0 读数反推）、催化剂装量与粒径、床层长度/直径/空隙率、压力与压降、
单点/单次扫描耗时（动态无时间戳）、误差棒或重复测量数、Fig5 对应的实验号/进料/测温点位置、
热损失标定。归档内无独立 README；但作者提交的 Zenodo 记录中给出了实验条件表。

## 质量已知问题（原样保留，不做修补）

- 摩尔分数总和 ∑y 不严格为 1（0.9799–1.0052），必须用 N2 内标归一才闭合。
- `Exp2_Dynamic.txt` 缺 cycle 55 的 z=1.00 出口行，且为 13 列（无 `T_dev`）。
- `Exp1/Exp3/Exp4_Dynamic.txt` 末尾多一个空行（数据行仍为 660）。
- Exp3 的 CO 出口低于入口（Δr_CO < 0），使 CH4 选择性算得 102.6%——源数据的测量噪声。

## 复算与校验

- `evidence/analyze.py`：源 txt 口径的头条统计。
- `evidence/reference_recompute.py`：**只读** `task_candidate/stages/*/public/data/*.csv`
  复算 `private/reference.md` 与 `acceptance.md` 里的全部数值（标准库，已跑通）。
- `evidence/architect_datasets.py`：上述 public CSV 的生成脚本。
- 任务包内没有任何更私自来源的数据；`private/` 不进入科学家视图（见 `taskpack.leak_check`）。

## 引用要求

报告须注明数据源 Zenodo record 17358086、DOI 10.5281/zenodo.17358086、论文 DOI
10.1002/cctc.202501636、许可 CC-BY-4.0；不得把数据声称为本任务原创；结论为数据支持的
工程推断，不替代论文/SI 中的装置与操作细节。
