# 溯源（Provenance）

- source_id：`med_exnoac_txa_2021`
- 主论文：Ockerman A, Miclotte I, Vanhaverbeke M, Vanassche T, Belmans A, Vanhove J, Meyns J, Nadjmi N, et al. *Tranexamic acid and bleeding in patients treated with non-vitamin K oral anticoagulants undergoing dental extraction: The EXTRACT-NOAC randomized clinical trial*. PLoS Medicine, 2021-05-03. DOI: https://doi.org/10.1371/journal.pmed.1003601
- 数据集：Zenodo record 4621031，DOI https://doi.org/10.5281/zenodo.4621031（concept DOI 10.5281/zenodo.4621030），发布 2021-03-19，标题 *EXTRACT-NOAC randomized clinical trial Dataset*。
- 数据许可：CC-BY-4.0（`source_data/zenodo_record.json` 的 `metadata.license.id`）。
- 论文-数据绑定：PLoS Medicine 论文的 Data Availability 明确指向 Zenodo DOI 10.5281/zenodo.4621031；同一 EXTRACT-NOAC 试验、同一团队、218 例完整分析集一致。Zenodo `related_identifiers` 另含 `isSupplementedBy` → 10.1016/j.bjoms.2019.10.297（试验设计论文）。
- 原始文件与校验：
  - `source_data/EXTRACTNOAC_FAS.xlsx`，77,525 B，SHA-256 `80a95d80f48651cb0853b808f1738c735ce9ed160621d0edae88f0611101a865`
  - `source_data/zenodo_record.json`，4,308 B，SHA-256 `ea297e6a52e9a17ce378fc7cd18c1cb4527b6c84ac759fd93d1000d562b88d63`
  - 与 `source_data/SHA256SUMS` 一致。
- 派生说明：
  - 所有 public CSV 由 `build_public_data.py` 从 `EXTRACTNOAC_FAS.xlsx` 的 `Data` 表（218×70）按列子集生成，单元格值原样保留，行数 218 不变，`source_data/` 未修改。
  - 阶段 1：6 列（分组、性别、年龄、随访、主要终点是否/次数）。
  - 阶段 2：8 列（追加拔牙数、VAS、早期/延迟出血）。
  - 阶段 3：31 列（追加 NOAC 种类/剂量、CHADS-VASc、合并症、术中措施、严重度/其他安全终点）。
  - 复算脚本：`verify_reference.py`（读取 public CSV 复算 reference 中锚点）。
- 隐私：数据为论文声明的 deidentified study data，仅含研究编号/随机分组/人口学与临床变量，无姓名、联系方式、地址、病历号；未做再识别，仅用于方法学/统计练习。
- 用途限制：不构成个体临床建议；亚组结果为探索性。
