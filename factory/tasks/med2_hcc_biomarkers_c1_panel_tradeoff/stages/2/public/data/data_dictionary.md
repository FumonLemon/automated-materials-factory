# 数据说明（阶段 2）

文件：`hcc_stage2.csv`，401 行，21 列，0 缺失。在阶段 1 基础上新增：

| 列名 | 含义 | 说明 |
| --- | --- | --- |
| `PIVKA_delete_range` | PIVKA-II 连续值 | 12–10,000；该列名中的 "delete_range" 为原始导出命名，无删失操作含义 |
| `OPN` | 骨桥蛋白（osteopontin）连续值 | ng/mL |
| `DKK` | DKK-1 连续值 | pg/mL |
| `PIVKA_10` | PIVKA-II > 10 二值标记 | 1 = 阳性 |
| `OPN_100` | OPN > 100 二值标记 | 1 = 阳性 |
| `DKK_500` | DKK-1 > 500 二值标记 | 1 = 阳性 |
| `AFP20ng_PIVKA10` | AFP>20 或 PIVKA>10 | OR 组合 |
| `AFP20ng_OPN100` | AFP>20 或 OPN>100 | OR 组合 |
| `AFP20ng_DKK500` | AFP>20 或 DKK>500 | OR 组合 |
| `PIVKA10_OPN100` | PIVKA>10 或 OPN>100 | OR 组合 |
| `PIVKA10_DKK500` | PIVKA>10 或 DKK>500 | OR 组合 |
| `OPN100_DKK500` | OPN>100 或 DKK>500 | OR 组合 |
| `AFP20ng_PIVKA10_OPN100` | 三者 OR | |
| `AFP20ng_PIVKA10_DKK500` | 三者 OR | |
| `AFP20ng_OPN100_DKK500` | 三者 OR | |
| `PIVKA10_OPN100_DKK500` | 三者 OR | |
| `AFP20ng_PIVKA10_OPN100_DKK500` | 四项 OR | |

所有二值列均由对应连续值按该行阈值严格大于判定（已核对，0 处不一致）。
该表沿用阶段 1 的 `case_id`，行与其一一对应。
