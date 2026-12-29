# 科研 Agent 多轮轨迹采集 — factory

自动化材料工厂的实现目录。运行数据不要放进 Obsidian 仓库；阶段汇报同步到 `../自动化材料工厂/汇报/`。

## 目录

```text
factory/
├── bin/factory          # CLI: run / list / validate / validate-task / config
├── config.json          # 角色模型、轮次上限、超时、runs 目录
├── orchestrator.py      # 状态机、scientist 输出解析、run 目录与 manifest
├── taskpack.py          # 题包结构、阶段公开资料复制、科学家只读视图、leak 检查
├── hermes_agents.py     # Hermes CLI 的 scientist/researcher 后端
├── prompts/
│   ├── researcher.md    # 科研 Agent 角色提示
│   └── scientist.md     # 模拟科学家角色提示 + JSON 输出协议
├── tasks/_smoke/        # 冒烟题包（合成数据，不用于上传）
├── runs/                # 每次 run 独立目录：workspace/ control/ logs/ manifest.json
├── reports/             # 原始报告（摘要同步 Obsidian）
├── spike/               # 技术验证记录
└── tests/               # stdlib unittest
```

## manifest.json 必填字段

`run_id`、`task_id`、`status`（`created` / `running` / `validating` / `done` / `failed`）、`stage`、`turns`、`researcher_session_id`、`scientist_session_id`、`models`、`created_at`、`updated_at`、`files`、`validation`、`receipt`。

额外记录：`backend`、`stop_reason`、`error`。

## 命令

```bash
bin/factory config
bin/factory list
bin/factory validate-task _smoke
bin/factory run _smoke --max-turns 5              # 默认 backend=hermes（真实模型）
bin/factory run _smoke --max-turns 3 --backend fake
bin/factory validate <run_id|path>
bin/factory replay <run_id>                       # 导出对话回放到 Obsidian 汇报/对话回放/
```

> M3 起 `run` 默认使用真实 Hermes 后端（scientist 只读视图 + researcher workspace）；`--backend fake` 仅用于离线测试框架。

## 测试

```bash
python3 -m unittest discover -s tests -v
```
