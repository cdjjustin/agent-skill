# 单元测试 Agent Skill

此技能为 Claude 提供自动化单元测试生成与执行功能。

## 安装

1. 确保您在 `unit-test-cskill` 目录下。
2. 运行 `/plugin marketplace add` 进行安装。

## 用法

- **生成测试**: "为 scripts/my_script.py 生成测试"
- **运行测试**: "运行所有测试"
- **检查覆盖率**: "生成测试覆盖率报告"

## 架构

- `scripts/comprehensive_report.py`: 主要入口点。
- `scripts/test_generator.py`: 测试生成逻辑。
- `scripts/test_runner.py`: 测试执行器。
- `SKILL.md`: 代理定义和激活规则。
