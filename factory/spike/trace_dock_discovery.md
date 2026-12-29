# M1.2 Trace Dock 识别 Hermes 会话 — PASS

- 安装情况：`@pjlab/trace-dock@0.2.5`，`~/.local/bin/trace-dock`。
- Token：已存入 macOS Keychain（`trace-dock-token`），脚本只在本机读取并送入隐藏提示，不打印、不写日志。
- 实际流程（测试工作区 `factory/spike/resume_ws`）：
  1. `trace-dock --hermes-home ~/.hermes` → 服务地址默认 `https://47.116.163.225` → Enter；
  2. Token（隐藏输入）→ 身份验证通过 → 确认本人 → Enter；
  3. 选择采集工具 → 选 `Hermes Agent`（列表第 7 项）；
  4. 发现 **14 个主会话**，其中 14 个可选；选“选择部分”；
  5. `/` 搜索 `resume_ws` → 筛选出 1 条：
     - workspace `/Users…sume_ws`
     - 轨迹大小 `17.5 KiB`
     - 处理方式 **`snapshot`**
     - 轨迹状态 **`normal`**
  6. 停在会话选择页 → Ctrl+C 退出，**未进入上传确认、未上传**。
- 结论：Trace Dock 能识别 M1.1 的 Hermes 会话；该 workspace 判定为 `snapshot`。
- 备注：列表中的会话 ID 显示为截断的 `default-bdc0e00…`；用 workspace 路径可唯一定位到 `resume_ws` 会话。
