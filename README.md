# 自动化材料工厂

科研 Agent 多轮轨迹采集自动化项目。

## 结构

- `自动化材料工厂/`：Obsidian 资料库（项目说明、计划、任务清单、汇报）
  - `plan.md`：总体计划
  - `任务清单.md`：分阶段执行清单与验收记录
  - `汇报/`：里程碑汇报
- `factory/`：自动化流水线实现（提示词、编排器、CLI、测试、spike 记录）
  - 详见 `factory/README.md`

## 快速验证

```bash
cd factory
python3 -m unittest discover -s tests -v
```

## 当前进度

M0–M7 全部完成：框架、真实 Hermes 单题 3 阶段 Roll、校验器、人工 lane 模板、选题机器人与真实 pilot 题包（Zenodo 6787085 / CC-BY-4.0）、批量流水线（3 题 workers=2 全通过）及首次试传。后续进入 Phase 5（按平台评分迭代）。

## Git 约定

- 每完成一个里程碑（M3、M4……）或关键修复后提交一次，commit message 写清阶段与范围。
- 不提交 token、私人笔记和运行产物（见 `.gitignore`）。
