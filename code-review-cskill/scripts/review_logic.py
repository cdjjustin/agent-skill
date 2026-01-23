#!/usr/bin/env python3
"""
Core review logic for Code Review Skill.
"""
import re
from typing import List, Dict, Any

def analyze_code(content: str, file_path: str = "unknown") -> List[Dict[str, Any]]:
    """
    Analyze code for common issues using heuristics.
    """
    issues = []
    lines = content.splitlines()
    
    # Simple Heuristic Checks
    for i, line in enumerate(lines):
        # Check for TODOs
        if "TODO" in line:
            issues.append({
                "line": i + 1,
                "severity": "INFO",
                "message": "发现 TODO 项",
                "code": "INFO_TODO"
            })
            
        # Check for potentially unsafe exec
        if "exec(" in line or "eval(" in line:
            issues.append({
                "line": i + 1,
                "severity": "HIGH",
                "message": "避免使用 exec() 或 eval()，因为它们可能不安全",
                "code": "SEC_UNSAFE_EXEC"
            })
            
        # Check for passwords/secrets (simplistic)
        if re.search(r"(password|secret|key)\s*=\s*['\"][^'\"]+['\"]", line, re.IGNORECASE):
            issues.append({
                "line": i + 1,
                "severity": "CRITICAL",
                "message": "检测到潜在的硬编码密钥",
                "code": "SEC_HARDCODED_SECRET"
            })
            
    return issues
