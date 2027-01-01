# 溯源与派生说明

## 论文
- Samorodnitsky S, Lock EF, Kruk M, Morris A, Leung JM, Kunisaki KM, Griffin TJ, Wendt CH (2023).
  Lung proteome and metabolome endotype in HIV-associated obstructive lung disease.
  ERJ Open Research 9(2): 00332-2022. DOI: https://doi.org/10.1183/23120541.00332-2022

## 数据
- 原始数据：Dryad DOI https://doi.org/10.5061/dryad.tmpg4f52x（v4, 2022-12-15）
- 镜像：Zenodo record 7443359，DOI https://doi.org/10.5281/zenodo.7443359
- 许可：CC0-1.0（Dryad API 返回 CC0-1.0；Zenodo `metadata.license.id` = cc-zero）
- 文件（`source_data/`，SHA-256 见 `source_data/SHA256SUMS`）：
  - `Clinical_Data_ERJ_Open.csv` — 4,039 B，`64ea57c320be15009c52fd4bb7ae929112ca2c15b9ab3c016717be3deb90af27`
  - `Somascan_Cleaned_ERJ_Open.csv` — 2,809,778 B，`68710c663f2fb9a617742c2ed279985adaabb1b177c28691b98cf6e1e9f6d670`
  - `SomaScan_V4.1_7K_Annotated_Content_2020_External_12.14.20.xlsx` — 440,500 B，`4024957eaf053ad43fab9386b54cb6841ee3fc95b7fc0629a7fcf7f7a5c63152`
  - `README.md` — 2,595 B，`7a497224b601b94a5d7c9ca4b351df5e600e5b5b246f67123d24412968d9427e`
  - `zenodo_record.json` — 8,073 B，`986d175eca5c8774dca70661886ebca4d449082baff9f1a24ae4ff5cee292ea1`
- 绑定证据：Dryad 标题与论文标题逐词一致；Dryad `relatedWorks.primary_article` 即论文 DOI；
  8 位数据创建者与论文作者一致；README 逐列定义 `fev1/fvc/art/Pack_Years` 与 SomaScan 注释，
  26 个匹配对 / 52 人与论文 Methods 一致。

## 派生
- 未修改 `source_data/` 下任何文件；未做任何再识别尝试。
- 三个阶段的公开文件均由同一批源文件逐字段派生（不缩放、不插补、不合成）：
  - stage1：奇数 Pair（1,3,…,27，共 14 对 28 人）临床核心 5 列 + 全部 4,253 个 aptamer（28×4254）+ 注释 CSV（7,596 行，附加 `aptamer` 连接列把 `SeqID` `x-y` 转为 `seq.x.y`）。
  - stage2：偶数 Pair（2,4,…,26，共 12 对 24 人）临床核心 5 列 + 蛋白组 24×4254；与 stage1 合并即完整 52 人。
  - stage3：52 行 × 12 列完整临床表（新增 `art`、`ethnicity`、`age`、`height`、`sex`、`Pack_Years`、`Smoking_Status` 7 列）。
- 统一派生口径：case = 同一 `Pair` 内 `fev1fvc` 较低者；`Pair` 编号 1–27 但缺 16。
- 复算脚本：`task_candidate/evidence/architect_datasets.py`（stdlib，含 assert 自检）；
  复算输出：`task_candidate/evidence/reference_stats.json`、`derived_manifest.json`。
- 数据工程事实：蛋白矩阵列名 `seq.x.y` 与注释表 `SeqID` 的 `x-y` 一一对应（4,253/4,253 可映射）；
  数值已 log 变换并按蛋白中心化/标准化（列均≈0、SD≈1，无缺失）。

## 去标识化
- 源临床表仅含顺序 `id`（1–52）、匹配对编号 `Pair`、肺功能（FEV1/FVC/FEV1/FVC 比值）、ART、自报粗分类种族、
  年龄/身高二分类、性别、吸烟包年与状态；无姓名、病历号、日期、地址或自由文本；年龄/身高在源数据中已分箱。
- 蛋白组为相对荧光单位经 log 变换与标准化，不可反推个体身份；派生表未新增任何个体级信息。
- 仅用于公开科研数据的方法学分析，不提供个体临床建议。
