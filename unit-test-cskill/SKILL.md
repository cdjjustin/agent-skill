---
name: unit-test-cskill
description: 自动化单元测试代理，能够为 Python 代码生成测试用例、运行测试并生成覆盖率报告。
---
# 单元测试代理 - Claude Skill

该技能允许 Claude 自动为现有代码生成单元测试，执行测试套件，并报告代码覆盖率和测试结果。

## 🚀 激活 (3层系统)

此技能使用精确的 3 层激活系统，以确保它仅在需要时触发。

### 第一层：关键词
- "generate unit tests" (生成单元测试)
- "create tests for" (为...创建测试)
- "run tests" (运行测试)
- "test coverage report" (测试覆盖率报告)
- "write test cases" (编写测试用例)
- "check test coverage" (检查测试覆盖率)
- "execute test suite" (执行测试套件)
- "unit testing" (单元测试)
- "verify code with tests" (用测试验证代码)
- "add tests to" (添加测试到)

### 第二层：模式
- `(?i)(generate|create|write)\s+(unit\s+)?tests?\s+for`
- `(?i)(run|execute)\s+(the\s+)?tests?(\s+suite)?`
- `(?i)(check|calculate|report)\s+(test\s+)?coverage`
- `(?i)make\s+sure\s+.*\s+is\s+tested`
- `(?i)test\s+(case|plan)\s+generation`

### 第三层：描述
全面的单元测试生成的执行工具。旨在帮助开发人员自动化测试编写过程。该代理可以分析 Python 代码结构，使用 `unittest` 或 `pytest` 生成相应的测试用例，执行它们，并提供详细的通过/失败报告和覆盖率指标。它遵循测试驱动开发 (TDD) 的辅助原则，确保代码的健壮性。

## 📋 何时使用

### 使用场景
- **为遗留代码添加测试**: "Generate tests for `legacy_module.py`" (为 `legacy_module.py` 生成测试)
- **新功能验证**: "Create test cases for the new auth function" (为新的认证函数创建测试用例)
- **回归测试**: "Run all tests to ensure no regressions" (运行所有测试以确保没有回归)
- **覆盖率分析**: "What is the test coverage for the utils package?" (utils 包的测试覆盖率是多少？)

### 何时不使用
- **手动测试**: 涉及 UI 点击或视觉验证。
- **性能测试**: 使用专门的性能分析工具。

## 🛠️ 工作原理

1.  **分析**: 扫描目标文件以识别类、函数和边缘情况。
2.  **生成**: 创建包含断言的测试文件（例如 `test_target.py`）。
3.  **执行**: 运行测试运行器。
4.  **报告**: 总结结果。

## 🔄 工作流

### 1. 生成测试
**用户**: "为 `calculator.py` 生成测试。"
**操作**:
1.  读取 `calculator.py`。
2.  识别函数（如 `add`, `subtract`）。
3.  在 `tests/test_calculator.py` 中生成 `unittest` 代码。

### 2. 运行测试与报告
**用户**: "运行测试并给我一份报告。"
**操作**:
1.  发现所有 `test_*.py` 文件。
2.  执行测试。
3.  生成包含通过/失败计数和覆盖率摘要的 JSON/Markdown 报告。

## 💻 可用工具和脚本

### `scripts/comprehensive_report.py`
**函数**: `comprehensive_unit_test_report(path, ...)`
**描述**: 生成包含测试生成状态、执行结果和覆盖率的完整报告。
**强制性**: 是，"一站式"功能。

### `scripts/test_generator.py`
**函数**: `generate_tests(source_path)`
**描述**: 分析源代码并生成测试文件。

### `scripts/test_runner.py`
**函数**: `run_tests_and_capture_output(test_path)`
**描述**: 运行测试并捕获 stdout/stderr 以进行报告。

### `scripts/utils/helpers.py`
**描述**: 通用工具。

## ⚠️ 错误处理

- **SyntaxError**: 如果源代码有语法错误，无法生成测试。
- **TestFailure**: 报告失败的测试，而不是使代理崩溃。

## ✅ 验证

- **路径验证**: 确保源文件存在。
- **测试有效性**: 尝试运行生成的测试以确保它们至少在语法上是正确的。

## 📝 使用示例

1.  **生成测试**
    ```
    User: 为 api_client.py 编写测试
    Claude: 正在分析 api_client.py...
    Claude: 已生成 tests/test_api_client.py，包含 5 个测试用例。
    ```

2.  **运行并报告**
    ```
    User: 运行所有测试
    Claude: 正在执行测试套件...
    Claude:
    ✅ 15 个测试通过
    ❌ 2 个测试失败
    覆盖率: 85%
    详见 test_report.json。
    ```
