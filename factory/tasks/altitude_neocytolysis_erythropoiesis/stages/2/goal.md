# 阶段 2：红细胞生成标志物 vs 破坏/凋亡标志物

公开数据：阶段 1 文件继续可用；新增 `data/JFJ_stage2.csv`（同样 95 行 AVG 行，追加 `Reticount`、`CD71`、`AnnexinV`；三者单位均为 AU，normalized to control；说明见 `data/README.md`）。

任务：

1. 计算 `Reticount`、`CD71`、`AnnexinV` 的 pre / HA / SL 阶段均值与逐日均值轨迹。
2. 沿用阶段 1 的个体 pre 基线，对每名受试者计算各 studyday 相对 pre 的配对变化，报告平均变化、正/负人数与双侧 Wilcoxon 符号秩检验。
3. 明确写出两种机制的竞争预测并逐条对照数据：
   - 若返回后 Hb 下降由新生 cohort 选择性破坏（neocytolysis）驱动，则破坏/凋亡标志（如 AnnexinV）应在 Hb 下降窗口（返回后早期至约 SL11）升高，且与 Hb 下降时间吻合；
   - 若由红细胞生成减少驱动，则生成标志（`Reticount`、`CD71`）应在返回后下降，而 AnnexinV 在 Hb 下降窗口不出现同步升高。
4. 检查时间顺序：生成标志何时下降？AnnexinV 何时升高？它是否与 Hb 回落同步？说明仅凭这三个标志仍缺什么，下一阶段应检验哪些指标。

产物：更新可复现代码与证据 CSV（新增阶段 2 指标轨迹与配对检验表），报告第二阶段小节。所有数字必须可由公开 CSV 复算。
