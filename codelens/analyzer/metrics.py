import ast
from pathlib import Path


class MetricsAnalyzer:

    def analyze_file(self, file_path):

        path = Path(file_path)
        source_code = path.read_text(encoding="utf-8")

        tree = ast.parse(source_code)

        lines = source_code.splitlines()

        loc = sum(1 for line in lines if line.strip())

        complexity = 1
        imports = set()

        for node in ast.walk(tree):

            if isinstance(
                node,
                (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.With, ast.Assert),
            ):
                complexity += 1

            elif isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1

            if isinstance(node, ast.Import):
                for name in node.names:
                    imports.add(name.name)

            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.add(node.module)

        return {
            "file_name": path.name,
            "lines_of_code": loc,
            "cyclomatic_complexity": complexity,
            "coupling": len(imports),
            "imports": list(imports),
        }
