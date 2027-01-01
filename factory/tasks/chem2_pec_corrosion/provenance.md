# 数据来源与派生说明（provenance）

## 论文与数据
- 论文：Sharma, P. A. K., Rebstock, J. A., Ko, T.-R., Pollock, E., Feutseu, J., Lam, J. C., Woodward, P. M., & Baker, L. R. (2026). *Carbonate-Enhanced Photoelectrochemical Corrosion Limits the CO2 Reduction Reactivity on CuFeO2 Delafossite Photocathodes*. The Journal of Physical Chemistry C. DOI: https://doi.org/10.1021/acs.jpcc.5c08145
- 数据：Zenodo record 19487564，DOI https://doi.org/10.5281/zenodo.19487564
- 绑定：Zenodo `related_identifiers` 中 `relation=isPublishedIn` → `10.1021/acs.jpcc.5c08145`；creators 与论文作者一致（source_card.md）。
- 许可：CC-BY-4.0（2027-01-01 核对）。
- 数据发布日期：2026-04-09；22 个 xlsx（图号命名），约 1.70 MB；完整性校验 `source_data/SHA256SUMS.txt`（sha256sum -c 全部 OK）。

## 公开 CSV 的派生关系
派生脚本：`architect_datasets.py`（forge 根目录，读取 `source_data/*.xlsx`，只读）。
数值未改动；仅做列重命名、分 sheet 合并为长表、添加 `condition`/`source_file`/`sheet`/`block`/`element` 标识列。未做插值、平滑或取舍（空单元格保留为空）。

| 公开 CSV（阶段） | 来源文件 / sheet | 处理 |
| --- | --- | --- |
| `stages/1/public/data/lsv_purge_co2_n2.csv` | `Figure 1.xlsx` / sheet 1 | 四列改名为带单位列名 |
| `stages/1/public/data/lsv_annealing_controls.csv` | `Figure S2.xlsx` / sheet 1 | 六列改名为带单位列名 |
| `stages/2/public/data/interfacial_ph.csv` | `Figure 7.xlsx` / `a)`,`b)` | 两 sheet 合并，加 `condition` |
| `stages/2/public/data/sers_carbonate_bicarbonate.csv` | `Figure S11.xlsx` / `a)`,`b)` | 两 sheet 合并，加 `condition`；保留原表两列报告比值 |
| `stages/2/public/data/sers_fixed_ph_spectra.csv` | `Figure 6.xlsx` / `a)` | 取前 7 列（波数 + 6 个 pH），列名用原表 `pH xx.xx` |
| `stages/3/public/data/xps_fe2p_cu2p_scans.csv` | `Figure 2.xlsx`, `Figure 4.xlsx`, `Figure 5.xlsx`, `Figure S7.xlsx`, `Figure S10.xlsx`, `Figure S8.xlsx`, `Figure S9.xlsx` | 解析 `BE_*`/`CPS_*`/`Background_*` 列名配对，长表化；保留重复件供去重审计 |
| `stages/3/public/data/gc_h2_samples.csv` | `Figure S6.xlsx` / sheet 1 | 仅取 13 个非空 GC 采样行，重命名列 |

`data_contract.md` 在每个阶段的 `public/data/` 下，说明列名、单位与缺失元数据。

## 未暴露的源数据
- `Figure 2/4/5/S7/S10/S8/S9` 中仅 Fe 的 sheet 全部进入 XPS 长表（含条件块标签）。
- `Figure S6` 的 12011 行连续电化学记录只保留 13 个 GC 采样行（含累计电荷/电流），未给出电极面积。
- 其余 xlsx（XRD `S1/S4`、拉曼 `S3`、UV-vis `S5`、SERS 电位序列 `6b/c/8/S12/S13/S15/S16`、pH 序列 `S13b/d`）未进入本题公开数据；其信息与本题主线重复或仅作表征佐证。
- `Figure S8/S9` 与 `Figure 2/4/5` 数值完全重复；`Figure S13a)` ≡ `Figure 6c)`；`Figure S13b)` ≡ `Figure 7b)` pH(SERS)（evidence_ledger.md 复算）。S8/S9 故意保留在阶段 3 以考查去重。

## 已知局限（沿用 source_card.md）
- 数据集无 README/数据字典：电解液、光照、扫速、电极面积、sheet→条件映射均未公开，不得编造。
- XPS 为原始 CPS，无峰拟合/荷电校正/灵敏度因子，只能同批相对比较。
- GC 采样方式（独立 vs 累积）未说明；CO 无摩尔数。
- S11b 报告比值与面积列不自洽（10/10 行）。
- 单次测量（n=1），除 pH/比值表 10 点外无重复电极/误差棒。
