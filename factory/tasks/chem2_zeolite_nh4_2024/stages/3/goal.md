阶段 3：验证与决策。

新增公开数据（在 `data/`，前两阶段数据仍累积可用）：
- `recovery_mass_balance.csv`：8 个再生/回收实验的固相 BBF（g N/kg 湿重与干重）、N 回收量、理论总 N、两种“回收率”定义（`recovery_pct_from_total`、`recovery_pct_from_removed`）与 `loss_pct`，覆盖 HRAS 系列与合成水系列的 1A、2A (LFD)、3A(1A)、A-R-A 方法。
- `icp_cations_sms1_9.csv`：ICP 测得的 Ca、Mg、Na、K 浓度（mg/L，已按 Metadata 稀释倍数换算；含 `dilution_factor` 列），SMS 1–3 为 HRAS 进水（R1–R3）、SMS 4–6 为 HRAS 出水（= 沸石柱进水，R1–R3）、SMS 7–9 为柱出水 Z1/Z2/Z4。

任务：
1. 检查 recovery 表中两种回收率分母定义是否可比：分别汇总 from-total 与 from-removed 的范围，指出 >100% 或负损失的行并说明其对“完全再生”结论的影响。
2. 评估 KCl 再生质量平衡闭合度（A-R-A：回收量/理论总 N；干基 BBF 复算）；判断“交换位点可逆”的证据强度与边界。
3. 计算 HRAS 进水→HRAS 出水、以及 HRAS 出水（柱进水 SMS 4–6）→柱出水（SMS 7–9）的 Ca、Mg、Na、K 均值变化；换算柱出水中 K+ 增加的 meq/L，与进水 NH4+-N（C0≈13.8 mg N/L，三柱均值 13.77）的 meq/L 比较，并检查 Na/Ca/Mg 的释放当量，判断“K+ 释放即 NH4+ 交换的完整证据”能否成立。
4. 综合三阶段给出机制结论（容量 vs 传质、容量上限利用率、基质归因边界、再生可逆性）并列出必须声明的数据局限。

产物：`submission/report.md` 完整三阶段结论、`evidence/stage3_metrics.csv`（回收率对照、电荷核算、阳离子变化）、可复现代码。
