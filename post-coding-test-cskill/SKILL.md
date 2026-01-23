---
name: post-coding-test-cskill
description: 工作流技能：在代码编写完成后，自动触发单元测试生成与执行。
---
# 编写后自动测试 - Claude Skill

此技能旨在成为编码工作的自动收尾步骤。每当用户声明代码编写完成时，它会自动调用单元测试技能，确保新代码在交付前经过验证。

## 🚀 激活 (3层系统)

### 第一层：关键词
- "代码写完了"
- "编写完成"
- "finished coding"
- "code is done"
- "verify my code"
- "run post-code checks"
- "test the new code"

### 第二层：模式
- `(?i)(finished|done|complete)\s+(writing|coding|editing|implementation)`
- `(?i)(verify|check|test)\s+(my|the)\s+(new\s+)?code`
- `(?i)ready\s+for\s+testing`

### 第三层：描述
工作流自动化工具。监听用户完成编码的信号。一旦触发，它会自动寻找最近修改的文件或用户指定的文件，并未其调用 `unit-test-cskill`。它不自己运行测试逻辑，而是作为协调者 (Orchestrator) 委托给专业的测试技能。

## 🛠️ 工作原理

1.  **触发**: 用户说 "我写完了"。
2.  **定位**: 脚本确定目标文件（参数传入或默认当前上下文）。
3.  **委托**: 使用 `subprocess` 调用 `../unit-test-cskill/scripts/comprehensive_report.py`。
4.  **报告**: 将测试结果摘要返回给用户。

## 🔄 工作流

**用户**: "user_auth.py 写完了，帮我验证下。"
**操作**:
1.  解析出目标文件 `user_auth.py`。
2.  调用 `trigger_workflow.py user_auth.py`。
3.  脚本内部调用 `unit-test-cskill`。
4.  输出：
    > ✅ user_auth.py 验证完成
    > - 生成测试: tests/test_user_auth.py
    > - 结果: 5/5 通过

## 💻 可用工具

### `scripts/trigger_workflow.py`
**函数**: `run_post_coding_check(target_path)`
**描述**: 联调 `unit-test-cskill` 的入口脚本。

## 📝 使用示例

```
User: Feature X is finished.
Claude: 收到，正在运行编写后检查...
(调用 trigger_workflow.py)
Claude: 
[自动测试报告]
已为您的新功能运行测试。
- 覆盖率: 85%
- 状态: 通过
```
