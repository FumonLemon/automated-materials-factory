# 阶段 2 新增数据说明

新增 `porosity_summary.csv`，来自同一 PSP 表的孔隙/表面列，按 `set_id` 与阶段 1 表连接。

- `porosity_avizo_pct_mean/sd`：Avizo 图像孔隙率（%）
- `porosity_archimedes_pct_mean/sd`：阿基米德法孔隙率（%）
- `pore_count_total`：Avizo 孔总数
- `pore_equiv_diam_um_mean/sd`：孔等效直径（µm）
- `pore_sphericity_mean/sd`：孔球形度
- `surface_roughness_avg_um`、`surface_roughness_rms_um`：XCT 表面粗糙度（µm）

注意：`porosity_avizo_pct_mean` 有 7 组缺失（set 19、22–27），分析时明确说明缺失处理；Avizo 与 Archimedes 是两种测量口径，不可简单当作同一列。

两个口径的核对提示（具体结论请自行从数据验证，不要照抄说明）：

- 缺失值并非均匀分布：请检查这 7 个缺失 set 的 LED / P / V 是否有结构，判断是否近似随机缺失，并讨论删除这些组后比较高孔隙/低孔隙时可能怎样失真。
- `porosity_archimedes_pct_mean` 的 `sd` 列在 35 组里几乎不随均值变化，统计口径可疑；请核对后再决定是否用于误差传播或加权，并注明该列口径需以原表为准。
