# 溯源（Provenance）

- source_id：`med_altitude_neocytolysis_2022`
- 主论文：Klein M, Kaestner L, Bogdanova AY, Minetti G, Rudloff S, Lundby C, Makhro A, Seiler E, et al. *Absence of neocytolysis in humans returning from a 3-week high-altitude sojourn*. Acta Physiologica, 2021-03-17, 232:e13647. DOI: https://doi.org/10.1111/apha.13647
- 数据集：Zenodo record 5832507，DOI https://doi.org/10.5281/zenodo.5832507，发布 2022-01-10。
- 数据许可：CC-BY-4.0（`source_data/zenodo_record.json` 的 `metadata.license.id`）。
- 论文-数据绑定：Zenodo `related_identifiers` 含 `isPartOf` → 10.1111/apha.13647；数据集描述直接写 “This dataset refers to the article ... Acta Physiologica. 2021;232:e13647” 并给出 DOI；数据中的 12 名受试者、Jungfraujoch 3450 m、19 天暴露与论文一致。
- 原始文件与校验：
  - `source_data/JFJ_data.xlsx`，1,236,687 B，SHA-256 `8b415653111e895022cddc4c1798ef7128c03f39bd60d538f8e58efbd434e1ea`
  - `source_data/zenodo_record.json`，4,311 B，SHA-256 `c78c2b7dd773b76ebb9d24944964044eef210389b6fbe4797d8a7b24dd676826`
  - 与 `source_data/SHA256SUMS` 一致。
- 派生说明：
  - 所有 public CSV 由 `build_public_data.py`（构建期脚本，不随题包分发）从 `JFJ_data.xlsx` 的 `data` 表派生：仅取 `ID` 含 `AVG` 的 95 行（每样本日 3 个技术重复的均值行；`Hb` 仅 AVG 行有值），按阶段列子集输出，单元格值未修改，`source_data/` 未修改。
  - 阶段 1：`JFJ_stage1.csv`，9 列（受试者、day2、studyday、ID、人口学、Hb、Hctc）。
  - 阶段 2：`JFJ_stage2.csv`，12 列（追加 Reticount、CD71、AnnexinV）。
  - 阶段 3：`JFJ_stage3.csv`，20 列（追加 GSH、GSSG、GSH_TOT、MBBR_f、EMA_f、FS、Sphericity、water）。
  - `JFJ_osmoscan` 曲线表与渗透/变形衍生指标（O_hyper/O_min/Area 等）因无 pre 基线且 day 编码映射未在 `info` 表给出，未纳入公开阶段数据。
  - 复算口径：预注册的 `AVG` 行未加权；配对检验以每名受试者自身 pre 日均值作基线，双侧精确 Wilcoxon 符号秩（n≤12 全枚举）。`Hb`、`GSH`、`GSSG`、`GSH_TOT` 仅 pre12/pre15.5 有值；`Reticount`/`CD71`/`AnnexinV` 仅 pre12/pre13 有值。
- 隐私：12 名健康成年男性志愿者，数据仅含受试者代码（`01AN`–`12SR`）、年龄/身高/体重与实验测量，无姓名、联系方式、地址、病历号；公开 CC-BY-4.0 科研数据；未做再识别，仅用于方法学/统计练习。
- 用途限制：不构成个体临床建议；机制结论不能脱离论文的同位素 cohort 标记/建模证据。
