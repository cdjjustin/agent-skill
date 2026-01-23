#!/usr/bin/env python3
"""
设计令牌提取器
提取 CSS 变量定义
"""
import re
import os
from typing import Dict, List

def extract_tokens_from_css(content: str) -> Dict[str, str]:
    """从 CSS 内容中提取 --variable: value 定义"""
    tokens = {}
    # 匹配 --name: value;
    # 简单的正则，处理多行可能需要更复杂解析，这里做基础版
    pattern = re.compile(r'(--[\w-]+)\s*:\s*([^;]+);')
    matches = pattern.findall(content)
    for name, value in matches:
        tokens[name] = value.strip()
    return tokens

def find_css_files(root_path: str) -> List[str]:
    """查找可能的全局 CSS 文件"""
    candidates = []
    for root, _, files in os.walk(root_path):
        for file in files:
            if file.endswith('.css') or file.endswith('.scss'):
                candidates.append(os.path.join(root, file))
    return candidates

def extract_design_tokens(project_root: str) -> Dict[str, str]:
    """自动查找并提取设计令牌"""
    from utils.helpers import read_file_safe, log_info
    
    css_files = find_css_files(project_root)
    all_tokens = {}
    
    for css_file in css_files:
        content = read_file_safe(css_file)
        if content:
            tokens = extract_tokens_from_css(content)
            if tokens:
                log_info(f"从 {os.path.basename(css_file)} 提取到 {len(tokens)} 个变量")
                all_tokens.update(tokens)
                
    return all_tokens
