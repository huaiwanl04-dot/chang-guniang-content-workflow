# v0.2.5 母版忠实度与用户原稿保护验证
日期：2026-12-29。仅保存脱敏合成用例及结果，真实会话原文不提交公开仓库。

## 问题归因
已有母版精确还原/用户原稿保护规则；失败来自审稿时把独立体验结果节点合并到后文、改变原有揭示顺序、为流畅加上未经给定的体验、把已有明确感受改成笼统判断。并非新增固定模板或全局禁词。参见 E15–E20。

## 自动验证与私有回放
- 现有 24 项测试 + 新增 19 项（18 个记录一致性测试及 1 个入口一致性测试），共 43/43 通过。
- 2026-12-29 本地人工标注实际失败片段再运行校验：原用户稿的三节点实际位置记录通过；错误改稿缺失第一个结果节点，校验拦截。仅本地回放此片段的结构记录，不代表原稿的健康主张、真实体验、完整文案或创作效果已通过。
- 独立生成测试：尚未运行。本轮不把人工标注、自动测试或作者自评当成独立盲评；历史环境阻塞见 CLEAN_START.md。未来用 E15–E20 及三种母版运行新会话，记录生成正文、实际读入版本、独立复核与用户修改轮数。

## 校验记录说明
执行：`python skills/note-review/scripts/check_fidelity.py <record.json>`。
字符位置用 Python 字符串索引（半开区间 start:end，不是 UTF-8 字节偏移）。母版和稿件需以本次待审核的精确版本填入。空白可不标注，非空白文字须覆盖；标注记录放授权私有目录，不提交用户真实素材。

### mapping
- mode: "mapping"，source: 母版原文，draft: 实际待审稿。
- expected: 有序的节点数组，每项 id（独立唯一）、function（功能）、source（start/end/text，取自实际母版）。
- actual: 与 expected 同序的节点数组，每项 id、status（covered 或 exception）、draft（start/end/text，取自实际成稿）、review（独立实际审查说明）。
- exception 需 reason（fact、logic、compliance、user_request 或 inapplicable）与具体 basis；仅例外节点可无对应文字。extras 若有，亦需相同原因、依据及 draft 片段。必要的例外不代表完整无例外还原。
- 不在正文添加节点编号；同一成稿句可分成多个不同片段，不强制句子数或标点一致，但不能将相同片段重复登记为不同功能。

### edit
- mode: "edit"，original: 冻结的最新用户稿，revised: 实际拟交付版本。
- scopes: 用户授权或明确审稿允许的字符范围，每项 start/end/basis；无必要改动可用空数组。
- edits: 按原文位置递增排列，每项 before（start/end/text）、after（替换的实际文字，可为空）、reason（typo、clarity、fact、logic、compliance、user_request）、basis（具体说明）；不允许凭 AI 偏好归入原因。
- 实际 revised 必须与把 edits 应用于 original 的结果一致；原稿未记录修改或记录越权均拦截。插入可用空 before span。
- 校验不判断授权陈述是否真实、理由是否成立、语义映射是否正确、报告是否确实独立；这些属于人工及模型独立审查。
