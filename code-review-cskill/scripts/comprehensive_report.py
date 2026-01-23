#!/usr/bin/env python3
"""
Comprehensive Report Generator.
This is the main entry point for generating full agent reports.
"""
import os
import json
import argparse
from typing import Dict, Any, Optional, List
from datetime import datetime

# Import local modules (adjust steps if running from skill root)
try:
    from scripts.utils.helpers import read_file_safe, get_timestamp
    from scripts.review_logic import analyze_code
    from scripts.parsers import parse_code_structure
except ImportError:
    # Fallback for relative run
    import sys
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from utils.helpers import read_file_safe, get_timestamp
    from review_logic import analyze_code
    from parsers import parse_code_structure

def comprehensive_code_review_report(
    target_path: str,
    include_metrics: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Generate comprehensive report combining ALL available metrics.
    """
    report = {
        'entity': target_path,
        'generated_at': get_timestamp(),
        'metrics': {},
        'alerts': [],
        'summary': ""
    }
    
    # 1. Scan files
    files_analyzed = []
    total_issues = 0
    
    if os.path.isfile(target_path):
        files_to_scan = [target_path]
    elif os.path.isdir(target_path):
        files_to_scan = []
        for root, _, files in os.walk(target_path):
            for file in files:
                if file.endswith(('.py', '.js', '.ts', '.java', '.cpp')):
                    files_to_scan.append(os.path.join(root, file))
    else:
        report['error'] = "找不到目标路径"
        return report

    # 2. Analyze each file
    for file_path in files_to_scan:
        content = read_file_safe(file_path)
        if not content:
            continue
            
        # Analysis
        issues = analyze_code(content, file_path)
        structure = parse_code_structure(content)
        
        file_result = {
            'path': file_path,
            'issues': issues,
            'structure': structure
        }
        
        files_analyzed.append(file_result)
        total_issues += len(issues)
        
        # Add alerts for critical issues
        for issue in issues:
            if issue.get('severity') == 'CRITICAL':
                report['alerts'].append(f"{file_path} 中的严重问题: {issue.get('message')}")

    report['metrics']['files_analyzed_count'] = len(files_analyzed)
    report['metrics']['total_issues'] = total_issues
    report['details'] = files_analyzed
    
    # 3. Generate Summary
    report['summary'] = f"分析了 {len(files_analyzed)} 个文件。发现了 {total_issues} 个问题。"

    # 4. Linkage: Trigger Unit Test Skill if available
    try:
        # Assuming unit-test-cskill is in the same parent directory 'skills'
        current_dir = os.path.dirname(os.path.abspath(__file__))
        skills_dir = os.path.dirname(os.path.dirname(current_dir))
        unit_test_script = os.path.join(skills_dir, "unit-test-cskill", "scripts", "comprehensive_report.py")
        
        if os.path.exists(unit_test_script):
            print(f"联动: 发现单元测试技能，正在为 {target_path} 运行测试...")
            import subprocess
            # Call the unit test script via subprocess to ensure isolation
            # Capture output in JSON format
            result = subprocess.run(
                [sys.executable, unit_test_script, target_path],
                capture_output=True,
                text=True,
                encoding='utf-8' # Ensure encoding is handled
            )
            
            if result.returncode == 0:
                try:
                    test_report = json.loads(result.stdout)
                    report['unit_test_linkage'] = {
                        "status": "success",
                        "summary": test_report.get("summary", "无测试摘要"),
                        "details": test_report
                    }
                    report['summary'] += f" 联动测试结果: {test_report.get('summary', '成功')}"
                except json.JSONDecodeError:
                    report['unit_test_linkage'] = {
                        "status": "partial_success",
                        "message": "测试运行成功但输出解析失败",
                        "raw_output": result.stdout[:500]
                    }
            else:
                report['unit_test_linkage'] = {
                     "status": "failed",
                     "message": "测试脚本运行失败",
                     "error": result.stderr
                }
        else:
            report['unit_test_linkage'] = {
                "status": "skipped",
                "message": "未找到 unit-test-cskill"
            }
            
    except Exception as e:
        report['unit_test_linkage'] = {
            "status": "error",
            "message": f"联动执行出错: {str(e)}"
        }

    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成综合代码审查报告")
    parser.add_argument("path", help="要审查的文件或目录的路径")
    args = parser.parse_args()
    
    result = comprehensive_code_review_report(args.path)
    print(json.dumps(result, indent=2, ensure_ascii=False))
