# 代码审查代理技能 (Code Review Agent Skill)

此技能为 Claude 提供自动化代码审查功能。

## 安装

1. 确保您在 `code-review-cskill` 目录下。
2. 运行 `/plugin marketplace add` 进行安装。

## 用法

- **审查文件**: "Review scripts/main.py" (审查 scripts/main.py)
- **生成报告**: "Generate a comprehensive code review report" (生成综合代码审查报告)
- **查找错误**: "Find bugs in this project" (查找项目中的错误)

## 架构

- `scripts/comprehensive_report.py`: 主要入口点。
- `scripts/review_logic.py`: 核心分析逻辑。
- `SKILL.md`: 代理定义和激活规则。
