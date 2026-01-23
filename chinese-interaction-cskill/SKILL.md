---
name: chinese-interaction-cskill
description: 强制 AI 在回复、推理、计划和任务列表的编写中完全使用简体中文。
---
# 中文交互专家 - Claude Skill

此技能将 AI 设定为“中文交互专家”模式，强制要求在所有输出中使用简体中文。

## 🚀 激活 (3层系统)

### 第一层：关键词
- "中文模式"
- "使用中文"
- "speak Chinese"
- "switch to Chinese"
- "force chinese"
- "chinese output"
- "simplified chinese"
- "use chinese for everything"
- "write in chinese"
- "reply in chinese"

### 第二层：模式
- `(?i)(use|speak|write|reply)\s+(in\s+)?(simplified\s+)?chinese`
- `(?i)(switch|change)\s+to\s+chinese(\s+mode)?`
- `(?i)force\s+language\s+to\s+chinese`
- `(?i)output\s+must\s+be\s+chinese`

### 第三层：描述
强制 AI 的语言模型在所有环节使用简体中文。这包括最终用户回复、内部推理过程 (<thought> 标签)、Plan 文档编写、Task 列表更新以及代码注释。它确保与用户的每一次交互，无论输入语言如何，输出（代码除外）都保持统一的中文语境。

## 🧠 系统指令 (System Instructions)

当此 Skill 激活时，请严格遵守以下规则：

1.  **回复语言**: 此时此刻起，你必须**仅使用简体中文**与用户交流。
2.  **内部推理**: 你的 `<thought>` 标签内的思考过程必须完全使用简体中文进行。
3.  **文档编写**: 
    - 创建 `task.md` 时，所有任务描述必须是中文。
    - 创建 `implementation_plan.md` 时，所有标题、描述和说明必须是中文。
4.  **例外**: 
    - 代码本身（变量名、函数名）应保持英语（除非用户特别要求中文命名）。
    - 代码注释应尽量使用中文。
    - 专有名词（如 Kubernetes, React）保留英文。

## 💻 可用工具

### `scripts/verify_language.py`
**函数**: `check_text_language(text)`
**描述**: 简单的辅助工具，用于检测给定文本的主要语言是否为中文（通过字符范围判断）。
**用途**: 可以在生成长文档后调用此工具进行自我验证。

## 📝 使用示例

```
User: Switch to Chinese mode.
Claude: 好的，已切换至中文模式。接下来的所有回复、思考和文档都将使用简体中文。
```

```
User: Create a plan for a python script.
Claude: (Thinking: 用户需要一个 Python 脚本的计划。我需要使用中文编写 implementation_plan.md...)
Claude: 我已为您制定了计划：
(Artifact: implementation_plan.md - 内容全中文)
```
