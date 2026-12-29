# 04 M3 单题完整 Roll

日期：2026-12-29

## 完成内容

- **题包格式与 `_smoke` 测试题**：合成铝合金时效数据，三阶段公开资料、`private/reference.md`、`acceptance.md`、`provenance.md`、`task.json`（`not_for_upload: true` + leak marker）。`bin/factory validate-task _smoke` PASS。
- **阶段管理与隔离**：`TaskPack.copy_public()` 累积复制公开资料；private/acceptance 永不进入 workspace；科学家只读视图每个阶段重建（0555/0444）；`leak_check()` 检查私有文件名与 marker。
- **科学家上下文与决策**：每轮拼装阶段目标、验收条件、参考答、公开资料、上轮回复、文件变化、轮次；解析 `ASK/ADVANCE/STOP`；非空/禁语/重复（difflib ≥0.95）/marker 泄漏校验，不合规最多重写 1 次；researcher 只接收科学家消息。
- **真实 Hermes 后端**：`hermes_agents.py`；researcher 通过 `hermes chat --resume` 维持同一 session；scientist 用 `-t file` 只读视图；session id 从 stderr 解析。
- **停止与异常**：默认 `max_turns=40`、per-turn timeout、子进程非零退出摘要、异常置 failed 保留现场；全部阶段完成/`STOP`/`max_turns` 正常收尾。
- **防开卷**：`leak_check` 接入 `factory validate`；隔离决策记录在 `factory/spike/isolation_decision.md`（MVP 目录隔离 + marker 检查，容器为升级路径）。

## 真实跑通

`bin/factory run _smoke --max-turns 5`（默认 hermes 后端）：

- run：`factory/runs/20261229-2006-_smoke`
- 结果：**done**，4 轮、3 阶段、stop_reason=stop
- researcher session：`local-32e32b29...`（同一 session 贯穿 4 轮，4 条 user 消息与 transcript 逐条匹配）
- scientist session：`local-0702c7bd...`
- 产出：`analysis.py`、4 个 `evidence/*.csv`、`submission/report.md`；workspace 含三阶段数据且无泄漏
- `factory validate 20261229-2006-_smoke`：全部 PASS

## 测试

29 个 unittest 全部通过（新增题包隔离、科学家重试、leak check、Hermes 非零退出/超时解析等）。

- 人为 1s 超时：`factory/spike/timeout.log`（`RuntimeError: hermes timed out after 1s`）
- 隔离决策：`factory/spike/isolation_decision.md`
