# 架构图（Excalidraw）

本目录放三张 Excalidraw 可编辑图，对应这套科研 Agent 流水线的三个视角：

| 文件 | 内容 | 适合回答的问题 |
|---|---|---|
| `01-系统架构图.excalidraw` | 题源 → Forge → 候选题包 → 三角色评审 → 人工 approve → Roll → 校验/交付 | 系统由哪些层和角色组成？哪些自动、哪些人工？ |
| `02-单次Run时序图.excalidraw` | 模拟科学家 / Orchestrator / 科研助手之间的多轮交互、阶段 1→2→3 释放、Validator 收尾 | 一次 run 到底怎样跑？ASK/ADVANCE/STOP 怎么流转？ |
| `03-对象生命周期图.excalidraw` | 题源 → 中间产物 → 候选题包 → Review → 正式题包 → Run → Workspace / 2 sessions → Receipt | 题源、题包、评审、Run、session、receipt 谁产生谁？ |

## 打开方式

- **Obsidian**：安装并启用 Excalidraw 插件后，直接点击 `.excalidraw` 文件打开编辑。
- **浏览器**：把 `.excalidraw` 文件拖到 [excalidraw.com](https://excalidraw.com) 即可查看和修改。

## 图例（三张图通用）

- 蓝：题源 / Source
- 紫：控制角色 / Orchestrator / Run
- 黄：候选 / 模拟科学家 / 人工判断
- 橙：评审 / 输出 / Receipt
- 绿：正式题包 / 科研助手 / 人工通过
- 青：证据 / 校验 / Workspace
- 白：候选问题 / 边界说明
