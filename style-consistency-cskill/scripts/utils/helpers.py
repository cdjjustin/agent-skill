#!/usr/bin/env python3
"""
Style Consistency Skill 辅助函数
"""
import os
import sys

def log_info(message: str):
    """打印中文信息日志"""
    print(f"[信息] {message}")

def log_warn(message: str):
    """打印中文警告日志"""
    print(f"[警告] {message}")

def log_error(message: str):
    """打印中文错误日志"""
    print(f"[错误] {message}", file=sys.stderr)

def read_file_safe(path: str) -> str:
    """安全读取文件"""
    try:
        if not os.path.exists(path):
            return ""
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        log_error(f"读取失败 {path}: {e}")
        return ""
