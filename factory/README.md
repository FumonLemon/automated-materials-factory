# 科研 Agent 多轮轨迹采集 — factory

自动化材料工厂的实现目录。运行数据不要放进 Obsidian 仓库；阶段汇报同步到 `../自动化材料工厂/汇报/`。

## 目录

```text
factory/
├── bin/factory          # CLI: run / list / validate / config
├── config.json          # 角色模型、轮次上限、runs 目录
├── orchestrator.py      # 状态机、scientist 输出解析、run 目录与 manifest
├── prompts/
│   ├── researcher.md    # 科研 Agent 角色提示
│   └── scientist.md     # 模拟科学家角色提示 + JSON 输出协议
├── tasks/_smoke/        # 冒烟题包（M3 完善；仅流程测试，不用于上传）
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
bin/factory run _smoke --max-turns 3 --backend fake
bin/factory validate <run_id|path>
```

> M2 阶段 `run` 只实现 `fake` 后端（不调用模型），用于验证框架；真实 Hermes 后端在 M3.4 接入。

## 测试

```bash
python3 -m unittest discover -s tests -v
```
