# 编写代码后自动测试 Agent Skill

此技能作为工作流触发器，在您完成代码编写后自动调用单元测试技能。

## 安装

1. 确保您在 `post-coding-test-cskill` 目录下。
2. 运行 `/plugin marketplace add` 进行安装。
3. **前置条件**: 必须已安装 `unit-test-cskill`。

## 用法

- **触发**: "代码写完了" 或 "verify my code"
- **效果**: 自动为最近的文件生成并运行测试。

## 机制

- 这是一个 "Meta-Skill" (元技能)，它不包含核心测试逻辑，而是负责协调和调用其他技能。
