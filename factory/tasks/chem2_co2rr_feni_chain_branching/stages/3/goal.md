# 阶段 3：验证与决策——脉冲电位与 H/D 同位素

新增公开数据（`stages/3/public/data/`）：

- `pulse_grid.csv`：Fig. 6a/b，12 个 (tc, ta) 脉冲条件下异丁烷/正丁烷、异丁烯/丁烯、异戊烷/正戊烷、戊烯/戊烯的增加百分比
- `pulse_condition_products.csv`：Fig. 6c/d 对应 12+1 个条件的各产物 PPM 与比值
- `chain_distribution_static_pulsed.csv`：静态 vs 脉冲的产物 PPM、M、PPM×M 与质量分数 Wn
- `pulsed_branching_ratios.csv`：脉冲、脉冲+FAD 50 mM、脉冲+FAD 150 mM 的支化比
- `deuteration_kie.csv`：Fig. 7a/d，多个 set 的 D2O/H2O 产率与 KIE(H2O/D2O)
- `deuteration_fe.csv`：D2O 与 H2O 中各类产物 FE
- `deuteration_chain_distribution.csv`：D2O 与 H2O 的质量分数分布 Wn

任务：

1. 从 `chain_distribution_static_pulsed.csv` 自行拟合 ln(Wn/n) vs n 得到 α（静态 vs 脉冲），并比较脉冲网格中的最优 (tc, ta) 与最大增幅；核对与阶段 1 的 α 量级一致。
2. 比较 static / pulsed / pulsed+FAD150 的支化比，给出倍数；判断脉冲能否在无甲醛添加时独立提高支化。
3. 汇总各产物 KIE(H2O/D2O) 的平均值，指出哪些产物 KIE<1（反 KIE）哪些 >1；计算 D2O 与 H2O 的 C1–C6 烃 FE 总量比。
4. 给出最终机制判别：链增长/支化由 *CO + 不饱和 C1/C2 偶联主导，还是 *CH2 加氢主导？说明反 KIE 的合理含义与替代解释。
5. 写最终 `submission/report.md`（含结论、可证伪点、局限）与 `evidence/` 汇总表。
