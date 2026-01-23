# 测试标准

## 单元测试
- 每个函数应该至少有一个测试用例。
- 测试应该独立运行，不依赖于执行顺序。
- 使用 `unittest` 或 `pytest` 框架。

## 覆盖率
- 目标代码覆盖率应大于 80%。
- 关键业务逻辑应达到 100% 覆盖。

## 命名规范
- 测试文件应命名为 `test_<module_name>.py`。
- 测试类应命名为 `Test<ClassName>`。
- 测试方法应命名为 `test_<function_name>_<condition>`。
