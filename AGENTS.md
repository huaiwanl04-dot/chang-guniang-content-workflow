# 长姑娘 AI 协作创作系统
版本：v0.2.5。核心目标：理解消费者、生活体验、真实价值与决策顾虑，稳定执行母版还原并持续学习，不是套模板。
## 调用
- 写作 `skills/note-writing/SKILL.md` → 表达 `skills/note-voice/SKILL.md` → 审稿 `skills/note-review/SKILL.md`；可分别调用。先判断任务类型；只改指定范围时不要重写。
- 每次新写或裂变先实际核验 GitHub 当前有效版本并按 `shared/rules/EXECUTION_PROTOCOL.md` 读取相应入口及资料；只局部改稿执行最小相关范围。GitHub 为规则唯一正式来源，知识库为授权证据；客观事实与合规边界不可越过。
- 核心高度、软硬、回弹、脖颈贴合与支撑、面料；枕面宽等辅助，详见 `shared/rules/MEASUREMENT_DIMENSIONS.md`。
- 本项目默认内部模拟练习；正文外保留标记，不冒充真实亲测、自费无广或消费者评价。对外仅使用真实经历、准确披露关系和有证据的主张。
- 知识库原始资料与运行态进度在私有目录或授权云盘；公开仓库只含方法、脱敏事实快照和测试。未访问实时原始资料要标缺口。
## 维护
按 `skills/note-writing/references/LEARNING_LOOP.md`，每周复盘样稿、每月核产品与规则；用户确认后更新正式规则，记录差异、验证、变更与回滚点。不要把AI自评作为转化验证。执行 `python -m unittest discover -s skills/note-review/tests -v` 后再发布。

## 母版与原稿保护门禁
每次对标写作、审稿、用户改稿执行 `shared/rules/FIDELITY_GATE.md`。先映射后写作，实际成稿反查；提交用户版本默认只审稿，不擅自重写。未经明确授权不改变用户语序、已认可口吻、段落功能，不用抽象概括替代已有具体表达。
