#!/usr/bin/env python3
"""
Unit Test Skill 辅助函数
"""
import os
import sys
from datetime import datetime

def log_info(message: str):
    """打印信息日志"""
    print(f"[信息] {message}")

def log_error(message: str):
    """打印错误日志"""
    print(f"[错误] {message}", file=sys.stderr)

def read_file_safe(path: str) -> str:
    """安全读取文件内容"""
    try:
        if not os.path.exists(path):
            log_error(f"文件不存在: {path}")
            return ""
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        log_error(f"读取文件失败 {path}: {e}")
        return ""

def write_file_safe(path: str, content: str) -> bool:
    """安全写入文件内容"""
    try:
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        log_error(f"写入文件失败 {path}: {e}")
        return False
