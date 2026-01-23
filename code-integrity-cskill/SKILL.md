---
name: code-integrity-cskill
description: 确保代码生成的逻辑完整性，核对变量定义并同步更新。
---
# 代码完整性守护 - Claude Skill

该技能提供静态代码分析能力，重点检查 Python 等语言的变量定义完整性和函数调用一致性。

## 🚀 激活 (3层系统)

### 第一层：关键词
- "检查变量定义"
- "核对代码完整性"
- "verify variable definitions"
- "check for undefined symbols"
- "consistency check"
- "ensure all variables are defined"
- "sync method update"
- "check signature mismatch"

### 第二层：模式
- `(?i)(verify|check)\s+(code|variable)\s+(integrity|definition)`
- `(?i)find\s+undefined\s+(variables|symbols)`
- `(?i)ensure\s+(method|function)\s+usage\s+matches\s+definition`
- `(?i)did\s+i\s+break\s+any\s+calls`

### 第三层：描述
代码完整性检查工具。通过 AST 静态分析，扫描目标代码中是否存在：1) 未定义的变量引用（常见于重构后忘记更新）；2) 函数调用参数数量不匹配。它不运行代码，而是作为编写代码后的“拼写检查器”，确保逻辑上的自洽性。

## 📋 何时使用

### 使用场景
- **重构后**: "我刚刚重命名了几个变量，帮我检查下有没有漏掉的地方。"
- **生成代码后**: "Check if the generated script has any undefined variables."
- **API 修改**: "我修改了 `login` 函数的参数，检查下调用处是否都更新了。"

### 何时不使用
- **动态类型错误**: 如将字符串传给需要整数的函数（除非能静态推断）。
- **运行时逻辑错误**: 业务逻辑 bug。

## 🛠️ 工作原理

1.  **解析**: 使用 Python `ast` 模块解析代码为抽象语法树。
2.  **符号表**: 遍历 AST，建立作用域符号表（记录已定义的变量、函数、参数）。
3.  **引用检查**: 再次遍历，检查所有 `Name` 节点的使用是否在当前或上级作用域中存在定义。
4.  **调用检查**: 对比 `Call` 节点的参数数量与 `FunctionDef` 的定义。

## 🔄 工作流

### 1. 检查完整性
**用户**: "检查 `scripts/main.py` 的变量定义。"
**操作**:
1.  运行 `integrity_checker.py`。
2.  输出未定义变量列表（如 `Name 'old_var' is not defined`）。
3.  输出签名不匹配警告。

## 💻 可用工具和脚本

### `scripts/comprehensive_report.py`
**函数**: `comprehensive_integrity_report(target_path)`
**描述**: 生成包含所有完整性问题的报告。
**强制性**: 是。

### `scripts/integrity_checker.py`
**函数**: `check_integrity(source_code)`
**描述**: 核心 AST 分析逻辑。

## ⚠️ 错误处理

- **SyntaxError**: 如果代码本身有语法错误，将报告无法解析，并指出错误行。

## ✅ 验证

- **误报控制**: 尝试识别 `builtins`（如 `print`, `len`），避免误报。

## 📝 使用示例

```
User: Check integrity of process_data.py
Claude: 正在分析 process_data.py...
Claude:
❌ 发现 2 个完整性问题:
1. 第 15 行: 使用了未定义的变量 `raw_data` (可能旨在引用 `data`)
2. 第 32 行: 函数 `save_result(path, content)` 调用时只提供了 1 个参数。
```
