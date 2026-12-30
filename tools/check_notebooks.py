"""Check the notebooks without running them.

Usage: python tools/check_notebooks.py
"""
import ast
import re
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
KIND = "student"
PRIVATE = {
    "local path": r"/Users/\w+|/home/(?!runner)\w+|C:\\\\Users",
    "API key": r"sk-[A-Za-z0-9_-]{20,}|hf_[A-Za-z0-9]{20,}|AIza[\w-]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}",
    "email address": r"[\w.+-]+@(?!example\.(?:com|org))[\w-]+\.(?:com|org|net|in|io)\b",
}


def problems(path):
    text, found = path.read_text(encoding="utf-8"), []
    found += [name for name, pattern in PRIVATE.items() if re.search(pattern, text)]
    if path.suffix != ".ipynb":
        return found
    nb = nbformat.reads(text, as_version=4)
    nbformat.validate(nb)
    solutions = 0
    for cell in nb.cells:
        tags = cell.metadata.get("tags", [])
        if cell.cell_type != "code":
            if KIND == "student" and "trainer" in (*tags, cell.source.lower()[:20]):
                found.append("trainer note")
            continue
        solutions += "# --- solution ---" in cell.source
        code = "\n".join(l for l in cell.source.splitlines() if not l.lstrip().startswith(("%", "!")))
        try:
            ast.parse(code)
        except SyntaxError as error:
            found.append(f"syntax error: {error}")
        if KIND == "student" and (cell.outputs or cell.execution_count):
            found.append("saved output")
        if any(o.output_type == "error" for o in cell.outputs):
            found.append("saved error")
    if KIND == "student" and solutions:
        found.append("solution text")
    if KIND == "trainer" and not solutions:
        found.append("no solutions")
    return found


files = [p for p in ROOT.rglob("*") if p.suffix in {".ipynb", ".md", ".py", ".csv", ".txt", ".yml"} and ".git" not in p.parts and p.name != Path(__file__).name]
bad = {str(p.relative_to(ROOT)): f for p in files if (f := problems(p))}
labs = sum(p.suffix == ".ipynb" for p in files)
for name, found in bad.items():
    print(name, "->", ", ".join(sorted(set(found))))
print(f"{labs} notebooks and {len(files) - labs} other files checked, {len(bad)} with problems")
sys.exit(bool(bad) or labs != 52)
