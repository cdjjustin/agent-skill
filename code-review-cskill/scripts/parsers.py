#!/usr/bin/env python3
"""
Parsers for Code Review Skill.
"""
from typing import List, Dict, Any

def parse_code_structure(content: str) -> Dict[str, Any]:
    """
    Parse code content into analyzable structure.
    For this version, we do basic line splitting and simplistic detection.
    """
    lines = content.splitlines()
    structure = {
        "line_count": len(lines),
        "imports": [],
        "functions": [],
        "classes": []
    }
    
    for i, line in enumerate(lines):
        line = line.strip()
        if line.startswith("import ") or line.startswith("from "):
            structure["imports"].append(line)
        elif line.startswith("def "):
            structure["functions"].append({"line": i + 1, "name": line.split("def ")[1].split("(")[0]})
        elif line.startswith("class "):
            structure["classes"].append({"line": i + 1, "name": line.split("class ")[1].split(":")[0]})
            
    return structure
