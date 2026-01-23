#!/usr/bin/env python3
"""
代码完整性检查器 (基于 AST)
"""
import ast
import builtins
from typing import List, Dict, Set, Any

class IntroductionVisitor(ast.NodeVisitor):
    """
    第一遍扫描：收集定义
    """
    def __init__(self):
        self.defined_names: Set[str] = set(dir(builtins))
        self.defined_names.add('__file__')
        self.defined_names.add('__name__')
        self.functions: Dict[str, int] = {} # match function name to arg count

    def visit_FunctionDef(self, node):
        self.defined_names.add(node.name)
        # Record function signature (arg count)
        arg_count = len(node.args.args)
        self.functions[node.name] = arg_count
        # Also need to visit body to find local defs? 
        # For simple scope check, we might treat local vars separately.
        # But here we are doing a simplified global/local check.
        # Let's just track globals for now or handle scopes properly?
        # A simple approach: defined_names is just "names available in current scope". 
        # Complex scoping is hard for a single pass. 
        # Strategy: A "ScopeAwareVisitor" that pushes/pops scopes.
        self.generic_visit(node)

    def visit_ClassDef(self, node):
        self.defined_names.add(node.name)
        self.generic_visit(node)

    def visit_Import(self, node):
        for alias in node.names:
            name = alias.asname if alias.asname else alias.name.split('.')[0]
            self.defined_names.add(name)

    def visit_ImportFrom(self, node):
        for alias in node.names:
            name = alias.asname if alias.asname else alias.name
            self.defined_names.add(name)

    def visit_Assign(self, node):
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.defined_names.add(target.id)
            elif isinstance(target, ast.Tuple):
                for elt in target.elts:
                    if isinstance(elt, ast.Name):
                        self.defined_names.add(elt.id)

class IntegrityVisitor(ast.NodeVisitor):
    """
    第二遍扫描：检查引用
    Simple implementation: handling scopes by maintaining a stack
    """
    def __init__(self):
        self.issues: List[Dict] = []
        # Pre-populate builtins in the global scope
        global_scope = set(dir(builtins))
        global_scope.add('__file__')
        global_scope.add('__name__')
        self.scopes: List[Set[str]] = [global_scope]
        self.functions_sig: Dict[str, int] = {} # function name -> arg count

    def current_scope(self):
        return self.scopes[-1]

    def is_defined(self, name: str) -> bool:
        # Search from current scope upwards
        for scope in reversed(self.scopes):
            if name in scope:
                return True
        return False

    def define(self, name: str):
        self.current_scope().add(name)

    # --- Definition Handling ---

    def visit_FunctionDef(self, node):
        # Function name is defined in current scope
        self.define(node.name)
        
        # Record signature
        self.functions_sig[node.name] = len(node.args.args)
        
        # Enter new scope
        self.scopes.append(set())
        
        # Args are defined in new scope
        for arg in node.args.args:
            self.define(arg.arg)
            
        # Visit body
        for stmt in node.body:
            self.visit(stmt)
            
        # Exit scope
        self.scopes.pop()

    def visit_ClassDef(self, node):
        self.define(node.name)
        self.scopes.append(set())
        self.define('self') # Simplified
        for stmt in node.body:
            self.visit(stmt)
        self.scopes.pop()

    def visit_Import(self, node):
        for alias in node.names:
            name = alias.asname if alias.asname else alias.name.split('.')[0]
            self.define(name)

    def visit_ImportFrom(self, node):
        for alias in node.names:
            name = alias.asname if alias.asname else alias.name
            self.define(name)

    def visit_Assign(self, node):
        # Visit value first (RHS) before key (LHS) is defined? 
        # Python evaluates RHS then assigns to LHS.
        self.visit(node.value)
        
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.define(target.id)
            elif isinstance(target, ast.Tuple):
                for elt in target.elts:
                    if isinstance(elt, ast.Name):
                        self.define(elt.id)

    # --- Usage Handling ---

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load):
            if not self.is_defined(node.id):
                self.issues.append({
                    "line": node.lineno,
                    "type": "undefined_variable",
                    "message": f"使用了未定义的变量 '{node.id}'"
                })

    def visit_Call(self, node):
        self.generic_visit(node)
        # Check signature if it's a simple function call
        if isinstance(node.func, ast.Name):
            func_name = node.func.id
            if func_name in self.functions_sig:
                expected = self.functions_sig[func_name]
                actual = len(node.args)
                if actual != expected:
                    self.issues.append({
                        "line": node.lineno,
                        "type": "signature_mismatch",
                        "message": f"函数调用 '{func_name}' 参数不匹配: 定义需要 {expected} 个，实际提供了 {actual} 个"
                    })

def check_integrity(code: str) -> List[Dict]:
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return [{"line": e.lineno, "type": "syntax_error", "message": f"语法错误: {e.msg}"}]
        
    visitor = IntegrityVisitor()
    visitor.visit(tree)
    return visitor.issues
