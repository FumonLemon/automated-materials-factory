# 溯源与派生说明

## 论文
- Jang ES, Jeong S-H, Kim J-W, Choi YS, Leissner P, Bréchot C (2016).
  Diagnostic Performance of Alpha-Fetoprotein, Protein Induced by Vitamin K Absence,
  Osteopontin, Dickkopf-1 and Its Combinations for Hepatocellular Carcinoma.
  PLoS ONE 11(3): e0151069. DOI: https://doi.org/10.1371/journal.pone.0151069

## 数据
- 原始数据：Dryad DOI https://doi.org/10.5061/dryad.3n901（v1, 2016-04-20）
- 镜像：Zenodo record 4952129，DOI https://doi.org/10.5281/zenodo.4952129
- 文件：`source_data/HCC_biomarker_160206_data.xlsx`，102,713 B，
  SHA-256 `b15abef285583662696fdc79e56e79fd5613938d07dbcf46ac83ffc8504d9839`
- `source_data/zenodo_record.json` SHA-256 `cb237597eaad4b7e9aa10f8133aab4168d0f5dbda90943ecec7cd904ff81b5ef`
- 许可：CC0-1.0（Dryad API 返回 CC0-1.0；Zenodo `metadata.license.id` = cc-zero）。
- 绑定证据：Zenodo `related_identifiers` 含 isCitedBy → 10.1371/journal.pone.0151069；
  标题、作者一致；401 例（208 HCC + 193 对照）与论文 Methods 一致；
  复算 AFP AUC 0.7856、敏感度/特异度 62.0%/90.2% 与论文 0.786、62%/90.2% 一致。

## 派生
- 未修改 `source_data/` 下任何文件。
- 三个阶段的 CSV 均由同一 xlsx 派生，行顺序保持原样，`case_id` 为派生行号 P001–P401：
  - stage1：4 列（case_id, HCC_studyGr, AFP_ng_per_ml, AFP_20_ng）
  - stage2：21 列（新增 PIVKA_delete_range, OPN, DKK 连续值，4 个固定切点二值列，6 个两标 OR，
    4 个三标 OR，1 个四标 OR）
  - stage3：58 列（新增 Gender, Age, Etiology, liver_disease, liver_disease_review,
    CTP_Score, CTP_class, MELD；保留全部原始列）
- 所有二值列与连续值逐行一致（0 处不一致，见 evidence/analysis_output.json 的 `all_cutoff_mismatch`）。
- 复算脚本：`evidence/analyze.py`；复算输出：`evidence/analysis_output.json`。

## 去标识化
- 原始表无姓名、病历号、联系方式、地址、采样日期或医院标识；401 行无直接标识符；
  派生表仅添加行号，未加入任何新信息。
