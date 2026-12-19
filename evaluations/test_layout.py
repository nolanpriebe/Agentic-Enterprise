"""This repository adopts one package per tooling feature. Infrastructure stays at the root."""
import ast
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


def check_layout(root):
    infrastructure = {"__init__.py", "check_base.py", "check_push.py", "verify.py"}
    for path in root.glob("*.py"):
        if path.name in infrastructure:
            continue
        module = ast.parse(path.read_text(encoding="utf8"))
        imports = [n for n in ast.walk(module) if isinstance(n, ast.ImportFrom)
                   and n.module and n.module.startswith("tools.") and [a.name for a in n.names] == ["main"]]
        actions = [node for node in ast.walk(module) if isinstance(node, ast.Call)]
        invalid = any(ast.unparse(call) not in {
            "main()", "sys.path.insert(0, str(Path(__file__).resolve().parents[1]))",
            "str(Path(__file__).resolve().parents[1])", "Path(__file__).resolve()", "Path(__file__)"
        } for call in actions)
        if (invalid or len(imports) != 1 or not any(ast.unparse(call) == "main()" for call in actions)
                or any(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Assign))
                       for n in ast.walk(module))):
            raise ValueError(f"{path.name}: put the implementation and tests in one feature package")
        package = root / imports[0].module.split(".")[1]
        if not (package / "__init__.py").is_file() or not any(package.glob("test_*.py")):
            raise ValueError(f"{package.name}: add a package entry point and a local test")


class LayoutTests(unittest.TestCase):
    def test_our_commands_have_owners(self):
        check_layout(Path(__file__).resolve().parents[1] / "tools")

    def test_loose_implementation_fails_and_cohesive_package_passes(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            cli = root / "export.py"
            cli.write_text("def main(): pass")
            with self.assertRaisesRegex(ValueError, "one feature package"):
                check_layout(root)
            cli.write_text("from tools.printing import main\nmain()")
            package = root / "printing"
            package.mkdir()
            (package / "__init__.py").write_text("def main(): pass")
            with self.assertRaisesRegex(ValueError, "local test"):
                check_layout(root)
            (package / "test_printing.py").write_text("def test_print(): pass")
            check_layout(root)
            cli.write_text("from tools.printing import main\nexport_all()\nmain()")
            with self.assertRaisesRegex(ValueError, "one feature package"):
                check_layout(root)
