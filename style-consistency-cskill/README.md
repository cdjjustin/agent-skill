# 样式一致性 Agent Skill

此技能用于确保 Web 项目中的样式代码符合设计规范，避免硬编码和不一致。

## 安装

1. 确保您在 `style-consistency-cskill` 目录下。
2. 运行 `/plugin marketplace add` 进行安装。

## 用法

- **检查**: "检查样 src 目录的样式一致性"
- **审计**: "查找项目中的硬编码颜色"

## 架构

- `scripts/token_extractor.py`: 从 CSS 文件提取 `--variable`。
- `scripts/style_checker.py`: 扫描并标记硬编码值。
- `scripts/comprehensive_report.py`: 生成 JSON 报告。
