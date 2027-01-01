# 阶段 2 数据说明

新增公开文件（`data/`）：
- `stage2_clinical_even_pairs.csv`：24 行 × 5 列（`id`,`Pair`,`fev1`,`fvc`,`fev1fvc`），对应 12 个偶数匹配对（`Pair` = 2,4,6,8,10,12,14,18,20,22,24,26）。
- `stage2_proteome_even_pairs.csv`：24 行 × 4,254 列（`id` + 4,253 个 `seq.x.y` aptamer），与阶段 1 同一口径（log 变换并按蛋白中心化/标准化、无缺失）。

来源与切分：与阶段 1 相同，均来自 Dryad 10.5061/dryad.tmpg4f52x / Zenodo record 7443359 的原始 `Clinical_Data_ERJ_Open.csv` 与 `Somascan_Cleaned_ERJ_Open.csv`，按 `Pair` 奇偶切分后的互补子集；行内容与数值逐字段复制，未缩放、未插补、未合成。阶段 1（28 人）+ 阶段 2（24 人）= 完整 52 人（26 对），两阶段合计覆盖全部样本、无重复。

字段定义同阶段 1；注释表已在阶段 1 提供（`aptamer_annotation.csv`）。`Pair` 内 `fev1fvc` 较低者为病例的派生规则在偶数对内同样适用；请在偶数对中检查是否有对照的 `fev1fvc` 也低于 0.70。

未包含：7 个协变量列（`art`、`ethnicity`、`age`、`height`、`sex`、`Pack_Years`、`Smoking_Status`）将在阶段 3 完整临床表中释放。
