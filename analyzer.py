import ast
import re

class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self):
        # Structural features
        self.functions = 0
        self.loops = 0
        self.conditions = 0
        self.returns = 0

        # Variable naming DNA
        self.variable_names = []
        self.single_letter_vars = 0
        self.snake_case = 0
        self.camel_case = 0

        # Nesting depth DNA
        self.current_depth = 0
        self.max_depth = 0
        self.depth_sum = 0
        self.depth_count = 0

        # Comment & docstring DNA
        self.comment_lines = 0
        self.docstrings = 0

    # ---------- helpers ----------
    def enter_block(self):
        self.current_depth += 1
        self.max_depth = max(self.max_depth, self.current_depth)
        self.depth_sum += self.current_depth
        self.depth_count += 1

    def exit_block(self):
        self.current_depth -= 1

    # ---------- visitors ----------
    def visit_FunctionDef(self, node):
        self.functions += 1

        # docstring detection
        if ast.get_docstring(node):
            self.docstrings += 1

        self.enter_block()
        self.generic_visit(node)
        self.exit_block()

    def visit_For(self, node):
        self.loops += 1
        self.enter_block()
        self.generic_visit(node)
        self.exit_block()

    def visit_While(self, node):
        self.loops += 1
        self.enter_block()
        self.generic_visit(node)
        self.exit_block()

    def visit_If(self, node):
        self.conditions += 1
        self.enter_block()
        self.generic_visit(node)
        self.exit_block()

    def visit_Return(self, node):
        self.returns += 1

    def visit_Name(self, node):
        name = node.id
        self.variable_names.append(name)

        if len(name) == 1:
            self.single_letter_vars += 1

        if "_" in name:
            self.snake_case += 1
        elif re.search(r"[a-z][A-Z]", name):
            self.camel_case += 1
