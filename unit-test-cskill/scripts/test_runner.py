#!/usr/bin/env python3
"""
单元测试运行器
"""
import unittest
import sys
import os
from io import StringIO

def run_tests_capture(start_dir: str = ".") -> dict:
    """运行测试并捕获结果"""
    # 捕获输出
    stream = StringIO()
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    loader = unittest.TestLoader()
    
    try:
        suite = loader.discover(start_dir, pattern="test_*.py")
    except Exception as e:
        return {
            "success": False,
            "output": f"发现测试失败: {e}",
            "tests_run": 0,
            "failures": 0,
            "errors": 1
        }
        
    result = runner.run(suite)
    output = stream.getvalue()
    
    return {
        "success": result.wasSuccessful(),
        "output": output,
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors)
    }

if __name__ == "__main__":
    res = run_tests_capture()
    print(res["output"])
    if not res["success"]:
        sys.exit(1)
