# M1.4 workspace 路径与 snapshot — PASS

测试工作区：`/Users/lemonfumo/vibe/自动化材料工厂/factory/spike/resume_ws`

按 Trace Dock 文档规则自检：

- 是否等于用户 home：否
- 是否包含 home：否
- 目录名是否匹配训练产物模式：否
- 是否含 ≥2 个独立 git 仓库：否
- 是否大于 30GiB：否（12 bytes）
- 含普通文件：是

**Trace Dock 实测**（`--hermes-home ~/.hermes`，搜索 `resume_ws`）：

- 发现 1 条会话，workspace 路径结尾 `sume_ws`
- 处理方式：`snapshot`
- 轨迹状态：`normal`
- 未上传（停在选择页后 Ctrl+C 退出）

结论：workspace 路径记录正常，policy=`snapshot`。
