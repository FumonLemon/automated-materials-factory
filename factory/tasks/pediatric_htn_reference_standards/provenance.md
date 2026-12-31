# 溯源（Provenance）

- source_id：`med_hypertension_children_2022`
- 主论文：Arnaiz P, Müller I, Seelig H, Gerber M, Bosma J, Dolley D, Adams L, Degen J, et al. *Practice Change Needed for the Identification of Pediatric Hypertension in Marginalized Populations: An Example From South Africa*. Frontiers in Pediatrics, 2022-05-11. DOI: https://doi.org/10.3389/fped.2022.877431
- 数据集：Zenodo record 6875087，DOI https://doi.org/10.5281/zenodo.6875087（concept DOI 10.5281/zenodo.6875086），发布 2022-07-21，标题 *Dataset for the identification of hypertension in school-aged children from Gqeberha, South Africa*。
- 数据许可：CC-BY-4.0（`source_data/zenodo_record.json` 的 `metadata.license.id`）。
- 论文-数据绑定：Zenodo `related_identifiers` 含 `isSupplementTo` → DOI `10.3389/fped.2022.877431`；数据描述明确为四套参考人群（美国、德国、global、研究人群）的血压百分位与分类，数据规模 897 名 8–16 岁 Gqeberha 学校儿童，与论文 Methods/结果一致。
- 原始文件与校验（与 `source_data/SHA256SUMS` 一致）：
  - `source_data/20220721_Hypertension_Final data table_Zenodo.xlsx`，251,225 B，SHA-256 `fe1b010f6445acbd15fa4f9fd7b9794abf3112cc0e81ab8ac268f822c1df8440`
  - `source_data/zenodo_record.json`，5,966 B，SHA-256 `9a8288588aec8020d66f60ee6da0b41e207ce72c11855a7c54b416080d638eaa`
- 派生说明：
  - 所有 public CSV 由 `build_public_data.py` 从源工作簿 `Dataset` 表（897 行 × 43 列）按列子集生成，单元格值原样保留（未改数、未清洗、未插补），行数 897 不变，`source_data/` 未修改。
  - 阶段 1：12 列（ID、Gender、Age、Weight、Height、BMI、3 次 SysBP/DiaBP 读数）；不含派生均值与参考分类。
  - 阶段 2：30 列（追加 `sysbp`/`diabp`、四套参考标准的百分位/分类 `SysPerc_*`/`DiaPerc_*`/Global 百分位/`BP_*`、`Hypertension_US`/`Hypertension_KB`）。
  - 阶段 3：43 列全表（追加 `SBP_*`/`DBP_*`、`Prehypertension_US`/`Prehypertension_KB`、`zhaz`/`zbmi`/`zwaz`）。
  - 复算脚本：`verify_reference.py`（读取 public CSV 复算 reference 中锚点，不随题包分发）。
  - 构建脚本：`build_public_data.py`（纯 Python 标准库 zipfile + ElementTree + csv）。
- 隐私：数据为 Zenodo 描述的 anonymized, unique identification numbers 数据；仅含匿名编号、性别、年龄、身高体重、血压测量与派生分类，无姓名、学校名、家庭信息或联系方式；公开 CC-BY-4.0，未做再识别。
- 用途限制：不构成个体临床建议；横断面数据不能做因果推断；亚型/分层结果为描述性/探索性。
