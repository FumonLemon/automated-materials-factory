# 来源记录

- 数据：Zenodo record 15300306，标题含论文 DOI 10.1038/s41929-025-01370-1；发布 2025-04-29；6 个 xlsx（约 1.62 MB）。
- DOI：https://doi.org/10.5281/zenodo.15300306；记录页：https://zenodo.org/records/15300306
- 许可：CC-BY-4.0（2027-01-01 通过 Zenodo record metadata 核对）。
- 绑定：Zenodo `related_identifiers` → `relation=isSupplementTo`，`identifier=10.1038/s41929-025-01370-1`。
- 相关论文：Ou, Y., Liu, L., Seemakurthi, R. R., You, F., Ma, H., Pérez-Ramírez, J., López, N., & Yeo, B. S. (2025). *Controlling hydrocarbon chain growth and degree of branching in CO2 electroreduction on fluorine-doped nickel catalysts*. Nature Catalysis. DOI 10.1038/s41929-025-01370-1。
- 文件校验：源 xlsx 的 SHA256 与 `source_data/SHA256SUMS.txt` 一致（见该文件）。
- 派生说明：`stages/*/public/data/*.csv` 由 `evidence/extract_public.py`（openpyxl，read-only）从 `source_data/Source Data_Fig. 2–7.xlsx` 对应 sheet 逐格导出，仅做数值格式化与列名重命名，未改变数值；不修改 `source_data/`。原始表头含合并单元格/空行/并列块，脚本按块定位。
- 复算脚本：`evidence/analyze.py`（统计核对）、`evidence/compute_reference.py`（参考答案数值）。
- 引用要求：报告中注明数据来源与许可；不得把数据声称为本任务原创；结论为数据支持的机制推断，不替代论文/SI 的材料与操作细节。
