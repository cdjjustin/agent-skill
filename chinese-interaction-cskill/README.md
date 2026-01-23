# 中文交互 Agent Skill

此技能强制 Claude 在所有输出中使用简体中文。

## 安装

1. 确保您在 `chinese-interaction-cskill` 目录下。
2. 运行 `/plugin marketplace add` 进行安装。

## 用法

- **启用**: "Switch to Chinese mode" 或 "使用中文"
- **验证**: 激活后，尝试 asking anything in English，AI 应以中文回复。

## 机制

- `SKILL.md` 包含强系统指令，覆盖默认回复语言。
- `scripts/verify_language.py` 可用于检测内容的语言比例。
