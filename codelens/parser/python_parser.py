import ast
from pathlib import Path

from .models import MethodInfo, ClassInfo, ImportInfo, ModuleInfo


class PythonParser:

    def parse_file(self, file_path):

        path = Path(file_path)

        source_code = path.read_text(encoding="utf-8")

        tree = ast.parse(source_code)

        lines = source_code.splitlines()

        lines_of_code = sum(1 for line in lines if line.strip())

        classes = []
        functions = []
        imports = []

        for node in tree.body:

            if isinstance(node, ast.ClassDef):

                methods = []
                attributes = []

                for item in node.body:

                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):

                        parameters = [arg.arg for arg in item.args.args]

                        methods.append(
                            MethodInfo(
                                name=item.name,
                                line_number=item.lineno,
                                end_line=item.end_lineno or item.lineno,
                                parameters=parameters,
                            )
                        )

                        if item.name == "__init__":

                            for statement in ast.walk(item):

                                if isinstance(statement, ast.Assign):

                                    for target in statement.targets:

                                        if isinstance(target, ast.Attribute):
                                            if isinstance(target.value, ast.Name):
                                                if target.value.id == "self":
                                                    attributes.append(target.attr)

                parent_classes = [ast.unparse(base) for base in node.bases]

                classes.append(
                    ClassInfo(
                        name=node.name,
                        line_number=node.lineno,
                        methods=methods,
                        attributes=list(set(attributes)),
                        parent_classes=parent_classes,
                    )
                )

            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

                functions.append(
                    MethodInfo(
                        name=node.name,
                        line_number=node.lineno,
                        end_line=node.end_lineno or node.lineno,
                        parameters=[arg.arg for arg in node.args.args],
                    )
                )

            elif isinstance(node, ast.Import):

                for name in node.names:
                    imports.append(ImportInfo(module_name=name.name))

            elif isinstance(node, ast.ImportFrom):

                imports.append(
                    ImportInfo(
                        module_name=node.module or "",
                        imported_names=[name.name for name in node.names],
                    )
                )

        return ModuleInfo(
            file_path=str(path),
            lines_of_code=lines_of_code,
            classes=classes,
            functions=functions,
            imports=imports,
        )
