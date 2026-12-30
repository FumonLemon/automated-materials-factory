# 科研 Agent 多轮轨迹采集 — factory

自动化材料工厂的实现目录。运行数据不要放进 Obsidian 仓库；阶段汇报同步到 `../自动化材料工厂/汇报/`。

## 目录

```text
factory/
├── bin/factory          # CLI: run / batch / retry / validate / validate-task / draft-task / report / replay / config
├── config.json          # 角色模型、轮次上限、超时、runs 目录
├── orchestrator.py      # 状态机、scientist 输出解析、run 目录与 manifest
├── taskpack.py          # 题包结构、阶段公开资料复制、科学家只读视图、leak 检查
├── hermes_agents.py     # Hermes CLI 的 scientist/researcher 后端
├── runner.py            # 单 run 执行（run / batch / retry 共用）
├── validator.py         # 完整校验器（session/输入/交付物/敏感信息/泄漏/snapshot）
├── report.py            # 运行报告生成与 Obsidian 同步
├── replay.py            # 对话回放导出
├── batch.py             # 批量队列、重试、统计与跨 run 去重
├── draft_task.py        # 选题机器人草稿生成
├── source_radar.py      # 题源雷达：Zenodo/OpenAlex 元数据与硬门槛检查
├── forge_rubric.json    # 题源准入/评分与 Forge 限额
├── forge_runner.py      # Task Forge 最小 runner（analyst/architect/solver/auditor/review）
├── review.py            # 三角色评审：precheck/独立会话/汇总/人工决定/报告
├── review_rubric.json   # 评审 rubric 与门槛（可校准）
├── prompts/
│   ├── researcher.md    # 科研 Agent 角色提示
│   ├── scientist.md     # 模拟科学家角色提示 + JSON 输出协议
│   ├── topic.md         # 选题机器人提示
│   └── review_*.md      # 学科/协作设计/证据审计三个评审提示词
├── tasks/               # _smoke、draft-al2618 与三个真实 al2618 题包
├── templates/           # manual_workspace/ 与 task_template/
├── batches/             # 批量运行清单与 batch_report.md
├── runs/                # 每次 run 独立目录：workspace/ control/ logs/ manifest.json
├── reports/             # 原始报告（摘要同步 Obsidian）
├── spike/               # 技术验证与 dry-run 记录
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
bin/factory batch al2618_hardness al2618_repeatability al2618_hightemp --workers 2 --max-turns 10
bin/factory retry <run_id>
bin/factory draft-task seeds/topic_seed.md --id draft-al2618
bin/factory report <run_id>
bin/factory replay <run_id>                       # 导出对话回放到 Obsidian 汇报/运行记录/
bin/factory review <task_id>                      # 三角色独立评审
bin/factory review-show <review_id>               # 查看评审报告
bin/factory review-decide <review_id> --decision approve|revise|reject --note "..."
bin/factory forge <source_id> --roles analyst,architect   # Task Forge 最小 runner
bin/factory forge <source_id> --roles solver
bin/factory forge <source_id> --roles auditor
bin/factory forge-review <source_id>                      # 候选送三角色评审（副本翻 not_for_upload）
```

> M3 起 `run` 默认使用真实 Hermes 后端（scientist 只读视图 + researcher workspace）；`--backend fake` 仅用于离线测试框架。

## 测试

```bash
python3 -m unittest discover -s tests -v
```
