#!/usr/bin/env python3
"""
语言检测工具
"""
import sys
import argparse

def is_chinese_char(cp):
    """
    判断一个 Unicode code point 是否为中文字符
    范围包括：
    - CJK Unified Ideographs (4E00-9FFF)
    - CJK Unified Ideographs Extension A (3400-4DBF)
    """
    return (0x4E00 <= cp <= 0x9FFF) or (0x3400 <= cp <= 0x4DBF)

def check_text_language(text):
    """
    检测文本中的中文字符比例
    """
    total_chars = 0
    chinese_chars = 0
    
    for char in text:
        if char.isspace():
            continue
        total_chars += 1
        if is_chinese_char(ord(char)):
            chinese_chars += 1
            
    if total_chars == 0:
        return 0.0
        
    return chinese_chars / total_chars

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="检测文本的中文占比")
    parser.add_argument("text", help="要检测的文本", nargs="?")
    parser.add_argument("--file", help="要检测的文件路径")
    
    args = parser.parse_args()
    
    content = ""
    if args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print(f"Error reading file: {e}")
            sys.exit(1)
    elif args.text:
        content = args.text
    else:
        print("请提供文本或文件路径")
        sys.exit(1)
        
    ratio = check_text_language(content)
    percentage = ratio * 100
    
    print(f"中文占比: {percentage:.2f}%")
    
    # 简单阈值判断，比如 > 20% 认为包含主要中文内容（考虑到代码文件中有很多英文代码）
    if percentage > 20: 
        print("判定结果: 包含中文")
        sys.exit(0)
    else:
        print("判定结果: 中文含量过低")
        # 仅作为警告，不强制失败，因为有时只有少量中文也是允许的
        sys.exit(0) 
