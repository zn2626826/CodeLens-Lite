from dataclasses import dataclass, field


@dataclass
class MethodInfo:
    name: str
    line_number: int
    end_line: int
    parameters: list = field(default_factory=list)


@dataclass
class ClassInfo:
    name: str
    line_number: int
    methods: list = field(default_factory=list)
    attributes: list = field(default_factory=list)
    parent_classes: list = field(default_factory=list)


@dataclass
class ImportInfo:
    module_name: str
    imported_names: list = field(default_factory=list)


@dataclass
class ModuleInfo:
    file_path: str
    lines_of_code: int
    classes: list = field(default_factory=list)
    functions: list = field(default_factory=list)
    imports: list = field(default_factory=list)
