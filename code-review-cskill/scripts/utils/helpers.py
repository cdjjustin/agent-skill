#!/usr/bin/env python3
"""
Helper functions for the Code Review Skill.
"""
import os
import json
from datetime import datetime
from typing import Dict, Any, List

def read_file_safe(path: str) -> str:
    """Safely read a file's content."""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return ""

def format_review_message(path: str, issues: List[Dict]) -> str:
    """Format review findings into a readable string."""
    if not issues:
        return f"✅ {path}: 未发现问题。"
        
    msg = [f"❌ {path}: 发现 {len(issues)} 个问题:"]
    for issue in issues:
        msg.append(f"  - [{issue.get('severity', 'INFO')}] 第 {issue.get('line', '?')} 行: {issue.get('message', '未知问题')}")
    return "\n".join(msg)

def get_timestamp() -> str:
    """Get current ISO formatted timestamp."""
    return datetime.now().isoformat()
