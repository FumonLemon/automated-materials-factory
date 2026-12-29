# M3.6 防开卷 / 隔离决策

日期：2026-12-29

## 已做

- 题包 `private/reference.md`、`acceptance.md` 不进入 `workspace/`；`TaskPack.copy_public()` 只复制 `stages/N/public/*`。
- `task.json` 可配置 `leak_markers`；`taskpack.leak_check()` 检查：
  - workspace 中出现 `reference` / `acceptance` / `private` / `rubric` / `answer_key` 等文件名；
  - workspace 文件内容包含 `leak_markers`（或 fallback 的长参考句）。
- `factory validate <run>` 已包含 `leak_check` 项；单测覆盖干净 workspace、marker 泄漏、文件名泄漏三种 fixture。
- 编排器在科学家输出消息里检测 `leak_markers`，命中则要求重写一次，避免参考答被发进 researcher 会话。
- 真实 `_smoke` run（`20261229-2006-_smoke`）验证：4 轮、3 阶段、workspace 无 marker / 无 private 文件；researcher 会话中未出现 `SMOKE_PRIVATE*` / `acceptance` / `control` 访问。

## MVP 隔离边界

- researcher 仍在同一用户下的本地目录运行，具备 terminal 工具；理论上可主动读 `../control/`。
- 目前用「目录分离 + 不把 control 路径告诉模型 + 题包 marker/泄漏校验」做防开卷；未上容器。
- **决定**：M3 先用目录隔离（够用且零依赖）；若后续发现泄漏、题包含敏感参考答，或要支持外部数据，再改为 Docker/沙箱只挂载 workspace。

> ponytail: 本地目录隔离不是强安全边界；升级路径是容器挂载单 workspace。
