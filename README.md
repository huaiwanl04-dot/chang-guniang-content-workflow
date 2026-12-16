# chang-guniang-content-workflow

长姑娘多 AI 协作创作系统。三个核心 Skill 可单独使用，也可串联执行。

## 快速使用

- 写初稿：读取 `AGENTS.md` 和 `skills/note-writing/SKILL.md`。
- 润色表达：读取 `skills/note-voice/SKILL.md`，严格保留母版结构与事实。
- 独立审稿：读取 `skills/note-review/SKILL.md`。
- 完整流程：Writing → Voice → Review。

## 目录

- `skills/`：三个核心可执行 Skill。
- `shared/rules/`：迁移时的项目规则快照及项目总纲。
- `workflows/`：后续扩展的研究、复盘、交接工作流。
- `tests/`：回归测试与验收。

## 知识库边界

Google Drive 继续保存原始产品资料、消费者评论、母版、任务状态和完整案例。本仓库只保存执行规则、Skill、脱敏测试和工程文档。

## 版本

初始迁移基于现有 v0.1 工程历史，并纳入当前已安装的三个 Skill 与 Google Drive 00/01。旧 v0.1 历史不覆盖，后续通过新提交演进。
