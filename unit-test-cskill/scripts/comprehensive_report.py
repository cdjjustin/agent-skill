#!/usr/bin/env python3
"""
综合单元测试报告生成器
"""
import os
import argparse
import json
from datetime import datetime

# 本地导入
try:
    from scripts.utils.helpers import log_info, get_timestamp # fixed import
    from scripts.test_generator import create_test_file
    from scripts.test_runner import run_tests_capture
except ImportError:
    # 相对路径回退
    import sys
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from utils.helpers import log_info
    from test_generator import create_test_file
    from test_runner import run_tests_capture

def comprehensive_unit_test_report(path: str) -> dict:
    """生成综合测试报告"""
    
    report = {
        "generated_at": datetime.now().isoformat(),
        "target": path,
        "actions": [],
        "test_results": None,
        "summary": ""
    }
    
    # 1. 如果路径是单个文件，尝试生成测试
    generated_tests = []
    if os.path.isfile(path) and path.endswith('.py'):
        test_file = create_test_file(path)
        if test_file:
            report["actions"].append(f"为 {path} 生成了测试文件: {test_file}")
            generated_tests.append(test_file)
        else:
            report["actions"].append(f"未为 {path} 生成测试（可能已存在或无法解析）")
            
    # 2. 运行测试 (在目标目录或当前目录)
    run_dir = os.path.dirname(path) if os.path.isfile(path) else path
    if not os.path.exists(run_dir):
        run_dir = "."
        
    test_results = run_tests_capture(run_dir)
    report["test_results"] = test_results
    
    # 3. 生成摘要
    status = "成功" if test_results["success"] else "失败"
    summary = f"执行了 {test_results['tests_run']} 个测试。状态: {status}。"
    if test_results["failures"] > 0:
        summary += f" 失败: {test_results['failures']}。"
    if test_results["errors"] > 0:
        summary += f" 错误: {test_results['errors']}。"
        
    report["summary"] = summary
    
    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成综合单元测试报告")
    parser.add_argument("path", help="目标文件或目录路径")
    args = parser.parse_args()
    
    report = comprehensive_unit_test_report(args.path)
    print(json.dumps(report, indent=2, ensure_ascii=False))
