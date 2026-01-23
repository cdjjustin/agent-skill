#!/usr/bin/env python3
"""
简单的单元测试生成器
"""
import os
import re
import ast

def generate_test_content(source_path: str, source_code: str) -> str:
    """根据源代码生成测试代码 (使用 AST 解析)"""
    filename = os.path.basename(source_path)
    module_name = os.path.splitext(filename)[0]
    
    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        return ""

    functions = [node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
    classes = [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
    
    lines = [
        "import unittest",
        f"import {module_name}",
        "",
        f"class Test{module_name.capitalize()}(unittest.TestCase):",
        "    def setUp(self):",
        "        pass",
        ""
    ]
    
    if not functions and not classes:
        lines.append("    def test_placeholder(self):")
        lines.append("        self.assertTrue(True)")
    
    for func in functions:
        if func.startswith('_'): continue
        lines.append(f"    def test_{func}(self):")
        lines.append(f"        # TODO: Implement test for {func}")
        lines.append(f"        # result = {module_name}.{func}(...)")
        lines.append("        pass")
        lines.append("")

    lines.append("if __name__ == '__main__':")
    lines.append("    unittest.main()")
    
    return "\n".join(lines)

def create_test_file(source_path: str) -> str:
    """为指定源文件创建测试文件"""
    from utils.helpers import read_file_safe, write_file_safe, log_info
    
    content = read_file_safe(source_path)
    if not content:
        return ""
        
    test_content = generate_test_content(source_path, content)
    if not test_content:
        log_info(f"无法为 {source_path} 生成测试内容 (可能是语法错误或空文件)")
        return ""
        
    dirname = os.path.dirname(source_path)
    filename = os.path.basename(source_path)
    test_filename = f"test_{filename}"
    test_path = os.path.join(dirname, test_filename)
    
    if write_file_safe(test_path, test_content):
        return test_path
    return ""
