# chang-guniang-content-workflow
面向长姑娘深睡枕的小红书内容创作 Agent Skills。以消费者购买问题为起点、当前指定母版为结构依据、产品事实为边界，连接写作、自然表达与独立审稿。

## 本地调用
三个目录各有标准 SKILL.md（YAML name/description）及必要资源。将整个仓库克隆至本地，以项目目录为工作目录读取 AGENTS.md；可将三个 skill 目录一并放入支持 Agent Skills 的本地应用技能目录，保留相对目录关系。用具体应用的技能发现配置选择这些目录（不同客户端配置不完全相同）。
- note-writing：消费者决策、母版映射、事实、跨篇差异化及母稿。
- note-voice：人物声音、生活细节、原文保护。
- note-review：独立反向审稿、五项硬门禁及纠偏。
默认内部模拟，不能当真实消费者评价发布。真实商用须有真实经历及准确披露。

## 测试
Python 3，运行 `python -m unittest discover -s skills/note-review/tests -v`。脚本验证独立标注的结构和门禁记录，不检查所有语义、事实或商业成效。三种母版独立盲评见 tests/TRANSFER_REGRESSION.md（Skill 内）。

## 长期维护
- 公开仓库仅放执行规则、脱敏锚点、模拟测试与版本历史。
- 真实评论、原始母版、订单、账户信息、私有链接及实际业务素材放受权知识库，不提交。
- 每周复盘写作问题，每月复核产品事实；无真实新证据不盲目改规则。变更记录见 CHANGELOG.md。
- v0.2.3 增量补充人物行为与消费因果检查；保留 v0.2.2 合并的本地规则。

## v0.2.4 执行入口
每篇新稿/裂变先核验当前 GitHub 版本，读取 `shared/rules/EXECUTION_PROTOCOL.md` 与 `shared/rules/MEASUREMENT_DIMENSIONS.md`，再按三模块调用。局部改稿只查相关模块；现行规则只在 GitHub 更新。旧云盘和已安装旧插件不自动同步。脱敏回归见 `skills/note-review/tests/EXECUTION_REGRESSION.md`；三母版冷启动测试见 `skills/note-review/tests/CLEAN_START.md`。

## v0.2.5
新增 `shared/rules/FIDELITY_GATE.md`：对标先映射，写后核实际成稿；用户提交自己的版本默认只审稿。可执行一致性校验见 `skills/note-review/scripts/check_fidelity.py`，测试说明见 `skills/note-review/tests/FIDELITY_REGRESSION.md`。
