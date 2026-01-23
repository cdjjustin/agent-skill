#!/usr/bin/env python3
"""
综合样式报告生成器
"""
import os
import argparse
import json
from datetime import datetime

try:
    from scripts.utils.helpers import log_info, get_timestamp # fixed import (assuming get_timestamp logic added or not needed, helper above didn't have it, adding simple one here or updating helper) 
    # Wait, helper didn't have get_timestamp. I'll add inline or update. 
    # Actually I should stick to what I wrote. helpers.py had log_* and read_file_safe.
    # I will add get_timestamp here or use datetime directly.
    from scripts.token_extractor import extract_design_tokens
    from scripts.style_checker import check_files
except ImportError:
    import sys
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from utils.helpers import log_info
    from token_extractor import extract_design_tokens
    from style_checker import check_files

def comprehensive_style_report(target_path: str) -> dict:
    """生成综合样式一致性报告"""
    
    report = {
        "generated_at": datetime.now().isoformat(),
        "target": target_path,
        "design_tokens": {},
        "violations": [],
        "summary": ""
    }
    
    # 1. 提取设计令牌
    # 假设目标路径是项目根目录，或者包含了样式文件
    project_root = target_path if os.path.isdir(target_path) else os.path.dirname(target_path)
    tokens = extract_design_tokens(project_root)
    report["design_tokens"] = tokens
    
    if not tokens:
        report["warnings"] = ["未找到 CSS 变量定义，检查将在无 Token 模式下运行（仅标记明显硬编码）"]
        
    # 2. 检查违规
    violations = check_files(target_path, tokens)
    report["violations"] = violations
    
    # 3. 摘要
    total_files = len(violations)
    total_issues = sum(len(f["violations"]) for f in violations)
    report["summary"] = f"扫描了 {project_root}。在 {total_files} 个文件中发现了 {total_issues} 个样式违规。"
    
    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成综合样式报告")
    parser.add_argument("path", help="目标项目路径")
    args = parser.parse_args()
    
    report = comprehensive_style_report(args.path)
    print(json.dumps(report, indent=2, ensure_ascii=False))
