#!/usr/bin/env python3
"""Compare the tables and examples of the docs with the source, read as text."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULE = "ovos_ww_plugin_wakewordlab"
errors = []
checked = 0


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def expect(what, got, want):
    global checked
    checked += 1
    if got != want:
        errors.append(f"{what}: docs have {got!r}, source has {want!r}")


def table(page, first_header):
    """Return {first cell: other cells} of the table that starts with `first_header`."""
    rows, inside = {}, False
    for line in read(page).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[0] == first_header:
            inside = True
        elif inside and not set(cells[0]) <= {"-"}:
            rows[cells[0].strip("`")] = cells[1:]
    return rows


tree = ast.parse(read(f"{MODULE}/__init__.py"))
klass = next(n for n in tree.body if isinstance(n, ast.ClassDef))
methods = {n.name: n for n in klass.body if isinstance(n, ast.FunctionDef)}

# config keys and defaults
defaults = {}
for node in ast.walk(methods["__init__"]):
    if isinstance(node, ast.Call) and ast.unparse(node.func) == "config.get":
        default = node.args[1] if len(node.args) > 1 else ast.Constant(None)
        if isinstance(default, ast.Name):
            cell = "the entry name" if default.id == "key_phrase" else default.id
        elif default.value is None:
            cell = "unset"
        else:
            cell = f"`{json.dumps(default.value)}`"
        defaults[node.args[0].value] = cell
keys = table("README.md", "Key")
expect("README config keys", sorted(keys), sorted(defaults))
for key, cell in defaults.items():
    expect(f"README default of {key}", keys.get(key, [None])[0], cell)

# audio constants
constants = {t.id: ast.literal_eval(n.value) for n in klass.body
             if isinstance(n, ast.Assign) for t in n.targets}
rows = table("docs/how-it-works.md", "Constant")
expect("constant names", sorted(rows), sorted(constants))
for name, value in constants.items():
    expect(name, rows.get(name, [None])[0], str(value))

# constructor and methods
args = methods["__init__"].args
params = [f"{a.arg}={json.dumps(ast.literal_eval(d))}" if not (isinstance(d, ast.Constant) and d.value is None)
          else f"{a.arg}=None" for a, d in zip(args.args[1:], args.defaults)]
signature = f"{klass.name}({', '.join(params)})"
found = re.search(r"```text\n(.*)\n```", read("docs/python.md"))
expect("constructor signature", found and found.group(1), signature)
expect("method table", sorted(m.split("(")[0] for m in table("docs/python.md", "Method")),
       sorted(m for m in methods if not m.startswith("_")))

# entry point, JSON blocks and imports
with open(ROOT / "pyproject.toml", "rb") as fh:
    project = tomllib.load(fh)["project"]
((plugin, target),) = project["entry-points"]["opm.wake_word"].items()
expect("entry point class", target, f"{MODULE}:{klass.name}")
for page in ["README.md", *sorted(str(p.relative_to(ROOT)) for p in (ROOT / "docs").glob("*.md"))]:
    text = read(page)
    for block in re.findall(r"```json\n(.*?)```", text, re.S):
        conf = json.loads(block)
        for name, entry in conf["hotwords"].items():
            expect(f"{page} module", entry["module"], plugin)
            expect(f"{page} unknown keys", sorted(set(entry) - set(defaults) - {"module", "listen"}), [])
            expect(f"{page} wake_word", conf["listener"]["wake_word"], name)
    for block in re.findall(r"```python\n(.*?)```", text, re.S):
        for node in ast.walk(ast.parse(block)):
            if isinstance(node, ast.ImportFrom):
                expect(f"{page} import", f"{node.module}:{node.names[0].name}", target)
    for path in re.findall(r"tests/fixtures/\w+\.wav", text):
        expect(f"{page} fixture {path}", (ROOT / path).is_file(), True)

for error in errors:
    print(error)
print(f"compared: {checked}, differences: {len(errors)}")
sys.exit(1 if errors else 0)
