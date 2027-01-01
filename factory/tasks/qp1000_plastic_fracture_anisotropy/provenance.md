# 来源与许可（provenance）

## 数据

- 数据集：Zenodo record **14609769**，DOI **10.5281/zenodo.14609769**（https://doi.org/10.5281/zenodo.14609769）。
- 发布：Zenodo 记录创建 2025-01-25，publication_date 2025-01-07，修改 2025-01-28（revision 8）；2 个 CSV：`QP1000_Uniaxial_Biaxial_Strain_Stress_R.csv`（101,024 bytes）与 `QP1000_Uniaxial_Fracture_Displacment_Force.csv`（164,640 bytes）。
- 本地校验：`source_data/SHA256SUMS.txt` 给出两份 CSV 与 `zenodo_record.json` 的 SHA-256（`beb2ae4f…c90130c`、`360d77f3…17da6bb`、`2365957d…23e1d7`）；未修改 `source_data/` 任何文件。
- 许可：**CC-BY-4.0**（Zenodo `metadata.license.id = cc-by-4.0`；允许复制/再分发/改编，需署名）。

## 绑定

- Zenodo `related_identifiers`：`relation=isSupplementTo`，`identifier=10.1016/j.jmrt.2024.05.228`。
- 论文：Li, Zinan; Shen, Fuhui; Liu, Yi; Hartmann, Christoph; Norz, Roman; Münstermann, Sebastian; Volk, Wolfram; Min, Junying; Lian, Junhe (2024). *Anisotropic fracture behavior of the 3rd generation advanced high-strength–Quenching and Partitioning steels: Experiments and simulation.* Journal of Materials Research and Technology 30: 9395–9414. DOI **10.1016/j.jmrt.2024.05.228**。研究论文（OpenAlex type=article），2024 年发表。数据集创建者/生产者为 Li, Zinan（Aalto University），监督者 Lian, Junhe。

## 本任务包的使用与派生

- 派生脚本：`evidence/architect_datasets.py`（只读 `source_data/`，只写 `task_candidate/stages/*/public/data/`）。阶段 1 取原始 R 文件第 0–13 列；阶段 2 取第 14–29 列并删除 4 个全空行、把重复的 `<方向>_True_Pl_Strain` 表头重命名为 `<方向>_R_Strain`；阶段 3 原样转写断裂 CSV。所有数值未改、未插值、未平滑。
- 审计/复算：`evidence/analyze.py`（原始数据审计与全量数值）；`evidence/reference_recompute.py`（仅读阶段公开 CSV，复算参考答案，输出 `evidence/reference_output.txt`）。
- 修改：未修改 `source_data/` 中任何原始文件；未引入任何外部数据、几何尺寸、文献数值或 Q&P 980 数据。
- 草稿状态：`task.json` 中 `not_for_upload: true`；未上传任何外部服务。
