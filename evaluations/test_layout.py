"""Every tooling command delegates to a tested package, including verification."""
import ast
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


def check_layout(root, namespace="tools"):
    for path in root.glob("*.py"):
        module = ast.parse(path.read_text(encoding="utf8"))
        if namespace == "evaluations":
            # Only command entry points. The offline fixture driver is replayed
            # as a standalone file by the trusted base.
            if path.name.startswith("test_") or path.name == "benchmark.py":
                continue
            if not any(isinstance(node, ast.If) and ast.unparse(node.test) == "__name__ == '__main__'"
                       for node in module.body):
                continue
        if path.name == "__init__.py":
            if len(module.body) > int(ast.get_docstring(module) is not None):
                raise ValueError("Keep tools/__init__.py empty except for its docstring")
            continue
        imports = [n for n in ast.walk(module) if isinstance(n, ast.ImportFrom)
                   and n.module and n.module.startswith(namespace + ".") and [a.name for a in n.names] == ["main"]]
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

    def test_evaluation_commands_have_owners(self):
        check_layout(Path(__file__).resolve().parent, "evaluations")
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = "def main(): pass\nif __name__ == '__main__': main()\n"
            (root / "test_sample.py").write_text(source)
            (root / "fixtures.py").write_text("def sample(): pass")
            check_layout(root, "evaluations")
            (root / "compare.py").write_text(source)
            with self.assertRaisesRegex(ValueError, "compare.py"):
                check_layout(root, "evaluations")

    def test_verification_follows_the_same_rule(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            cli = root / "verify.py"
            cli.write_text("def run_inbox(): pass")
            with self.assertRaisesRegex(ValueError, "one feature package"):
                check_layout(root)
            cli.rename(root / "__init__.py")
            with self.assertRaisesRegex(ValueError, "docstring"):
                check_layout(root)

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
