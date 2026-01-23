---
name: code-review-cskill
description: 自动化代码审查代理，能够分析 PR、识别错误、检查样式合规性并生成全面的审查报告。
---
# 代码审查代理 - Claude Skill

该技能允许 Claude 自动审查代码、分析拉取请求 (Pull Requests) 并生成全面的质量报告。

## 🚀 激活 (3层系统)

此技能使用精确的 3 层激活系统，以确保它仅在需要时触发（约 95% 可靠性）。

### 第一层：关键词
- "review this code" (审查这段代码)
- "analyze pull request" (分析拉取请求)
- "code quality check" (代码质量检查)
- "find bugs in" (查找错误)
- "check for security issues" (检查安全问题)
- "automated code review" (自动化代码审查)
- "generate review report" (生成审查报告)
- "lint this file" (检查此文件)
- "review my changes" (审查我的更改)
- "audit code quality" (审计代码质量)

### 第二层：模式
- `(?i)(review|audit|analyze)\s+(my\s+)?(code|pr|pull\s+request|changes)`
- `(?i)(find|check\s+for)\s+(bugs|issues|vulnerabilities)\s+in`
- `(?i)(generate|create)\s+(code\s+)?(review|quality)\s+report`
- `(?i)quality\s+check\s+for\s+.*`
- `(?i)how\s+(is|is\s+the)\s+code\s+quality`

### 第三层：描述
全面的代码审查工具。自动化代码分析，包括静态分析、错误检测和样式合规性检查。根据最佳实践生成详细的审查报告。检查文件是否存在潜在漏洞和逻辑错误。非常适合需要快速反馈的开发人员、审计质量的技术主管以及自动化 PR 审查的团队。

## 📋 何时使用

### 使用场景
- **拉取请求分析**: "Review this PR for me" (帮我审查这个 PR)
- **错误搜寻**: "Find potential bugs in utils.py" (在 utils.py 中查找潜在错误)
- **样式合规**: "Check if this follows PEP8" (检查是否符合 PEP8)
- **安全审计**: "Are there any security risks here?" (这里有什么安全风险吗？)
- **综合报告**: "Generate a full quality report for the src directory" (为 src 目录生成完整的质量报告)

### 何时不使用
- **编写新代码**: 使用 coding agent 编写代码。
- **项目生成**: 使用 `agent-skill-creator` 创建新代理。
- **调试运行时错误**: 使用调试器工具。

## 🛠️ 工作原理

代理遵循结构化的审查流程：

1.  **解析**: 读取代码或 PR 差异。
2.  **静态分析**: 运行语法、样式和已知模式的检查。
3.  **语义分析**: 使用 AI 理解逻辑并查找深层错误。
4.  **报告**: 将发现汇总成结构化报告。

## 🔄 工作流

### 1. 审查特定文件
**用户**: "Review `scripts/main.py` for bugs."
**操作**:
1.  读取文件内容。
2.  运行 `review_logic.py`，参数为 `target=file`。
3.  输出发现。

### 2. 综合报告（联动单元测试）
**用户**: "Generate a complete review report for the project."
**操作**:
1.  扫描项目结构。
2.  运行 `comprehensive_code_review_report()`。
3.  **联动**: 自动调用 `unit-test-cskill` 为目标生成并运行测试。
4.  生成包含代码审查和测试结果的 `code_review_report.md`。

## 💻 可用工具和脚本

### `scripts/comprehensive_report.py`
**函数**: `comprehensive_code_review_report(path, ...)`
**描述**: 生成结合所有指标（错误、样式、复杂性）的完整报告。
**强制性**: 是，这是"一站式"功能。

### `scripts/review_logic.py`
**函数**: `analyze_code(path, rules)`
**描述**: 分析代码文本的核心逻辑。使用模式匹配和启发式分析。

### `scripts/parsers.py`
**函数**: `parse_code_structure(content)`
**描述**: 将代码解析为可分析的结构（AST 分析）。

### `scripts/utils/helpers.py`
**描述**: 用于文件读取和格式化的通用实用程序函数。

## ⚠️ 错误处理

- **FileNotFound**: 如果目标文件不存在，则返回清晰的错误消息。
- **ParseError**: 优雅地处理代码中的语法错误（审查匹配的内容）。
- **Timeout**: 如果分析时间过长，则返回带有警告的部分结果。

## ✅ 验证

- **输入验证**: 确保路径有效/安全。
- **大小验证**: 如果文件太大而无法进行完整语义分析（>5000 行），则发出警告。

## 📊 性能和缓存

- **缓存**: 将分析结果缓存 10 分钟，以避免重新分析未更改的文件。
- **速率限制**: 限制 AI 调用以防止配额耗尽。

## 📝 使用示例

1.  **简单文件审查**
    ```
    User: Review simple_agent.py
    Claude: 我将分析 simple_agent.py。
    (运行分析...)
    Claude: 以下是发现结果:
    - [High] 第 45 行: 潜在的无限循环。
    - [Low] 第 12 行: 变量名 'x' 不清楚。
    ```

2.  **全项目审计**
    ```
    User: Create a quality report for this repo.
    Claude: 生成综合报告...
    (运行 comprehensive_code_review_report...)
    Claude: 报告已保存至 code_review_report.md。
    摘要:
    - 文件总数: 12
    - 问题: 3 高级, 15 低级
    -以此: B+
    ```
