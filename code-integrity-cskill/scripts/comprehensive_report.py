#!/usr/bin/env python3
"""
综合完整性报告生成器
"""
import os
import sys
import argparse
import json
from datetime import datetime

try:
    from scripts.utils.helpers import log_info, read_file_safe
    from scripts.integrity_checker import check_integrity
except ImportError:
    # Use relative import if running as script from root
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from utils.helpers import log_info, read_file_safe
    from integrity_checker import check_integrity

def comprehensive_integrity_report(target_path: str) -> dict:
    """生成综合完整性报告"""
    report = {
        "generated_at": datetime.now().isoformat(),
        "target": target_path,
        "results": [],
        "summary": ""
    }
    
    files_to_scan = []
    if os.path.isfile(target_path):
        files_to_scan.append(target_path)
    elif os.path.isdir(target_path):
        for root, _, files in os.walk(target_path):
            for file in files:
                if file.endswith('.py'):
                    files_to_scan.append(os.path.join(root, file))
                    
    total_issues = 0
    passed_files = 0
    
    for file_path in files_to_scan:
        content = read_file_safe(file_path)
        if not content:
            continue
            
        issues = check_integrity(content)
        if issues:
            report["results"].append({
                "file": file_path,
                "status": "failed",
                "issues": issues
            })
            total_issues += len(issues)
        else:
            report["results"].append({
                "file": file_path,
                "status": "passed",
                "issues": []
            })
            passed_files += 1
            
    report["summary"] = f"扫描了 {len(files_to_scan)} 个文件。{passed_files} 个通过，发现 {total_issues} 个完整性问题。"
    
    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成代码完整性报告")
    parser.add_argument("path", help="要检查的文件或目录")
    args = parser.parse_args()
    
    report = comprehensive_integrity_report(args.path)
    print(json.dumps(report, indent=2, ensure_ascii=False))
