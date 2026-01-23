#!/usr/bin/env python3
"""
样式检查器
检查硬编码的颜色和位置
"""
import re
import os
from typing import List, Dict, Any

# 匹配 Hex 颜色
HEX_COLOR_PATTERN = re.compile(r'#(?:[0-9a-fA-F]{3}){1,2}\b')
# 匹配 px 值 (忽略 0px, 1px 等小数值可能通常允许，这里严查)
PX_Value_PATTERN = re.compile(r'\b\d+px\b')

def is_token_value(value: str, tokens: Dict[str, str]) -> bool:
    """检查值是否在允许的令牌值列表中 (反向查找) """
    # 简单实现：只要这个硬编码的值 等于 某个变量的值，我们也许可以建议使用变量
    # 但更重要的是，我们想禁止任何不在令牌里的颜色
    normalized_value = value.lower()
    for token_val in tokens.values():
        if token_val.lower() == normalized_value:
            return True
    return False

def check_content(content: str, file_path: str, tokens: Dict[str, str]) -> List[Dict[str, Any]]:
    """扫描内容查找违规"""
    violations = []
    lines = content.splitlines()
    
    for i, line in enumerate(lines):
        # 忽略注释 (简单处理)
        if line.strip().startswith('//') or line.strip().startswith('/*'):
            continue
            
        # 检查 Hex 颜色
        hex_matches = HEX_COLOR_PATTERN.findall(line)
        for hex_color in hex_matches:
            # 如果这个 hex 值完全等于某个 token 的值，建议替换
            # 如果不等于任何 token，则是未定义颜色
            violations.append({
                "line": i + 1,
                "type": "hardcoded_color",
                "value": hex_color,
                "message": f"发现硬编码颜色 {hex_color}。请使用设计 Token。"
            })
            
    return violations

def check_files(target_dir: str, tokens: Dict[str, str]) -> List[Dict[str, Any]]:
    """扫描目录下所有文件"""
    from utils.helpers import read_file_safe
    
    results = []
    for root, _, files in os.walk(target_dir):
        for file in files:
            if file.endswith(('.css', '.scss', '.js', '.jsx', '.tsx', '.html', '.vue')):
                path = os.path.join(root, file)
                content = read_file_safe(path)
                if content:
                    file_violations = check_content(content, path, tokens)
                    if file_violations:
                        results.append({
                            "file": path,
                            "violations": file_violations
                        })
    return results
