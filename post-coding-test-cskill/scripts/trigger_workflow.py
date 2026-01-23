#!/usr/bin/env python3
"""
Worklow Trigger Script
Delegates to unit-test-cskill
"""
import os
import sys
import json
import subprocess
import argparse

def run_post_coding_check(target_path: str):
    """
    调用 unit-test-cskill 对 target_path 进行检查
    """
    # 假设目录结构: .../global_skills/post-coding-test-cskill/scripts/this_script.py
    # unit-test-cskill 应该在 .../global_skills/unit-test-cskill
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    skills_root = os.path.dirname(os.path.dirname(current_dir)) # Up to global_skills
    
    unit_test_script = os.path.join(skills_root, "unit-test-cskill", "scripts", "comprehensive_report.py")
    
    if not os.path.exists(unit_test_script):
        print(json.dumps({
            "error": "未找到 unit-test-cskill",
            "path_checked": unit_test_script
        }, ensure_ascii=False))
        return

    try:
        # 调用 python 脚本
        result = subprocess.run(
            [sys.executable, unit_test_script, target_path],
            capture_output=True,
            text=True,
            encoding='utf-8'
        )
        
        if result.returncode != 0:
            print(json.dumps({
                "status": "failed",
                "message": "单元测试脚本执行失败",
                "stderr": result.stderr
            }, ensure_ascii=False))
            return

        # 解析输出
        try:
            test_report = json.loads(result.stdout)
            
            # 构造简化的最终报告
            summary = {
                "workflow": "post-coding-check",
                "target": target_path,
                "status": "success",
                "test_summary": test_report.get("summary", "无摘要"),
                "details": test_report
            }
            print(json.dumps(summary, indent=2, ensure_ascii=False))
            
        except json.JSONDecodeError:
            print(json.dumps({
                "status": "partial_success",
                "message": "无法解析测试报告 JSON",
                "raw_output": result.stdout
            }, ensure_ascii=False))
            
    except Exception as e:
        print(json.dumps({
            "status": "error",
            "message": str(e)
        }, ensure_ascii=False))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="运行编写后检查")
    parser.add_argument("path", help="目标文件路径")
    args = parser.parse_args()
    
    if not os.path.exists(args.path) and not args.path.startswith("test"): # allow mock strings? no, enforce file
        # 如果文件不存在，但在测试模式下可能只是演示
        pass
        
    run_post_coding_check(args.path)
