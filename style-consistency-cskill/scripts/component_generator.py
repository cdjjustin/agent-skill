#!/usr/bin/env python3
"""
组件生成器
使用预定义模板和项目 Token 生成组件
"""
import os
import json
import argparse
from typing import Dict

try:
    from scripts.utils.helpers import log_info, log_error, read_file_safe
    from scripts.token_extractor import extract_design_tokens
except ImportError:
    import sys
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from utils.helpers import log_info, log_error, read_file_safe
    from token_extractor import extract_design_tokens

TEMPLATES_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "modern_templates.json")

def load_templates() -> Dict:
    content = read_file_safe(TEMPLATES_PATH)
    if not content:
        return {}
    return json.loads(content)

def generate_component(template_name: str, project_root: str, output_dir: str = "."):
    """生成指定组件"""
    templates = load_templates()
    if template_name not in templates:
        print(json.dumps({"error": f"未找到模板: {template_name}", "available": list(templates.keys())}, ensure_ascii=False))
        return

    tokens = extract_design_tokens(project_root)
    template = templates[template_name]
    
    # 这里可以进行更复杂的 Token 替换逻辑，目前模板CSS中已经使用了 var()
    # 如果项目中没有定义这些 var，我们可以尝试注入 fallback 或者提示用户
    
    html_content = template["html"]
    css_content = template["css"]
    
    # 填充一些默认数据 (简单替换)
    defaults = {
        "title": "示例标题",
        "content": "这是一个使用现代化样式生成的卡片组件，自动适配您的设计系统。",
        "action": "点击详情",
        "headline": "构建未来 Web",
        "subheadline": "使用智能代理快速生成美观、一致的 UI 组件。",
        "cta_primary": "开始使用",
        "cta_secondary": "了解更多"
    }
    
    for key, val in defaults.items():
        html_content = html_content.replace(f"{{{{{key}}}}}", val)

    # 结果
    result = {
        "component": template_name,
        "html": html_content,
        "css": css_content,
        "message": f"生成的 {template_name} 组件。请将 CSS 添加到您的样式表，将 HTML 放入页面中。"
    }
    
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成 UI 组件")
    parser.add_argument("template", help="模板名称 (card, hero, login_form)")
    parser.add_argument("--root", default=".", help="项目根目录")
    args = parser.parse_args()
    
    generate_component(args.template, args.root)
