# 阶段 3 数据说明

来源同阶段 1：Zenodo 6875087 `Dataset` 表全 43 列，897 行，单元格值原样保留。

## 文件

`hypertension_children_stage3.csv` — 897 行 × 43 列 = 阶段 2 的 30 列 + 以下 13 列：

| 列 | 含义 |
| --- | --- |
| `SBP_US` / `DBP_US` | 美国参考标准下收缩压 / 舒张压各自的分级类别（1–4） |
| `SBP_GE` / `DBP_GE` | 德国（GE）参考标准下收缩压 / 舒张压分级类别（1–4） |
| `SBP_Global` / `DBP_Global` | Global 参考标准下收缩压 / 舒张压分级类别（1–4） |
| `SBP_KB` / `DBP_KB` | KaziBantu 参考标准下收缩压 / 舒张压分级类别（1–4） |
| `Prehypertension_US` | 美国参考标准「血压升高/前高血压」二分类（1 = 是，0 = 否） |
| `Prehypertension_KB` | KaziBantu 参考标准「血压升高/前高血压」二分类（1 = 是，0 = 否） |
| `zhaz` | 身高年龄 z 分数（height-for-age z-score） |
| `zbmi` | BMI 相关 z 分数（源 Codebook 标为 "Weight-for-age z-score"，见下） |
| `zwaz` | 体重/BMI 相关 z 分数（源 Codebook 标为 "BMI-for-age z-score"，见下） |

## 说明

- 源 Codebook 对 `zbmi` 与 `zwaz` 的文字描述疑似互换（`zbmi` 标为 weight-for-age，`zwaz` 标为 BMI-for-age）；请结合数值分布与字段命名判断，不要盲信文字标签。
- `zwaz` 中存在大量哨兵值 `999.99` 表示缺失；任何统计前必须识别并按缺失处理，不得把 999.99 计入均值/相关。
- `Prehypertension_KB` 与 `BP_KB>=2` 的对应关系可能存在个别不一致行；`Prehypertension_US` 与 `BP_US` 高度一致。请自行核对后选择可靠口径。
- `SBP_*` / `DBP_*` 与合并分类 `BP_*` 的关系：收缩压、舒张压各自达到高血压级别（3/4）时构成「单纯收缩压」「单纯舒张压」或「两者均高」亚型。
- 仅用于方法学/统计练习，不构成个体临床建议。
