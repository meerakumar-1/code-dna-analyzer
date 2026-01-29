import ast
from analyzer import CodeAnalyzer

def extract_dna(code):
    analyzer = CodeAnalyzer()

    # -------- comment line counting (# comments) --------
    analyzer.comment_lines = sum(
        1 for line in code.splitlines()
        if line.strip().startswith("#")
    )

    # -------- AST parsing --------
    tree = ast.parse(code)
    analyzer.visit(tree)

    # -------- variable statistics --------
    total_vars = len(analyzer.variable_names)
    total_lines = len(code.splitlines())

    avg_var_length = (
        sum(len(v) for v in analyzer.variable_names) / total_vars
        if total_vars > 0 else 0
    )

    single_letter_ratio = (
        analyzer.single_letter_vars / total_vars
        if total_vars > 0 else 0
    )

    # -------- nesting depth --------
    avg_depth = (
        analyzer.depth_sum / analyzer.depth_count
        if analyzer.depth_count > 0 else 0
    )

    # -------- comment & docstring metrics --------
    comment_density = (
        analyzer.comment_lines / total_lines
        if total_lines > 0 else 0
    )

    docstring_ratio = (
        analyzer.docstrings / analyzer.functions
        if analyzer.functions > 0 else 0
    )

    # -------- FINAL DNA VECTOR --------
    return [
        analyzer.functions,               # 0
        analyzer.loops,                   # 1
        analyzer.conditions,              # 2
        analyzer.returns,                 # 3
        round(avg_var_length, 2),          # 4
        round(single_letter_ratio, 2),     # 5
        analyzer.snake_case,               # 6
        analyzer.camel_case,               # 7
        analyzer.max_depth,                # 8
        round(avg_depth, 2),               # 9
        round(comment_density, 2),         # 10
        round(docstring_ratio, 2)          # 11
    ]
