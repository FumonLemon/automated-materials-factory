# 阶段 1 公开数据说明

来源：TomoBreast 前瞻队列公开去标识化数据（Zenodo 5919956，CC-BY-4.0；对应 Cancers 2022;14(24):6241）。原始制表符文件已转成 CSV，数值与缺失值未改动（缺失值原为 `NA`，转 CSV 后为空单元格）。

## baseline.csv（123 行 × 23 列，每行 1 例乳腺癌女性）

| 列 | 含义 |
| --- | --- |
| Nr | 病例号（去标识化） |
| Age | 随机化时年龄（年） |
| RTdose | 放疗剂量方案（Gy）：42 = 低分次无 boost，仅全乳切除者（23/23）；50 = 常规无 boost，几乎全乳切除者（20/21）；51 = 低分次同步整合 boost；66 = 常规序贯 boost |
| AllocTomo | 是否分配断层放疗（1=是） |
| KPS | 基线功能状态（缺失 5 例） |
| Weight / Height | 体重（kg）/ 身高（cm） |
| Detection | 1=筛查发现，2=症状发现，9=未知（本文件部分缺失） |
| Smoker | 0=不吸烟，1=吸烟，2=已戒 |
| Mastectomy / AxillaryDissection | 1=是 |
| chemosched | 0=无，1=放疗后序贯，2=放疗前已完成，3=同期 |
| hormonetherapy | 0=无，1=他莫昔芬，2=来曲唑，3=戈舍瑞林，4=他莫昔芬+戈舍瑞林，5=原始读本未定义编码（1 例） |
| trastuzumab / NodalRT | 1=是 |
| Laterality | 1=右，2=左，3=双侧 |
| StageI / StageIIA / StageIIB | 分期指示（1=是） |
| ER / PR / neu / her2 | 受体/标志物编码（ER/PR 含小数值如 0.1，非严格二分类） |

## longitudinal_to_2017.csv（3,835 行 × 30 列，截至 2017 年的纵向测量）

| 列 | 含义 |
| --- | --- |
| Nr | 病例号 |
| Time | 距随机化天数，负值 = 随机前 |
| Year | 观测年份 |
| KPS / Weight | 功能状态 / 体重 |
| Died / LocalRec / Metast / NewPrim | 二值事件标记（0/1） |
| fAEBreast / fAEHeart / fAELung / fAEOther | 乳腺/心脏/肺/其他不良事件自由评分（1–5，5 = 无事件，越高越好） |
| LVEF2 | 射血分数（%） |
| MacIver | 估计心脏应变 |
| FVC / FEV1 / PEF / VC / TLC / RV / FRC / Raw / sRaw / DLCO / VA / PF | 肺功能原始单位测量 |
| fDY / fFA / fPA | 呼吸困难/疲乏/疼痛自由评分（0–100） |

`source_readme.txt` 为数据作者原始变量说明（公开文件，未改动）。
注意：纵向表含随机前（`Time<0`）记录与少量同一 `Nr+Time` 重复行，未见合并。缺失值以空单元格表示，按变量/按年的缺失模式不均衡，需在报告中说明处理口径。
