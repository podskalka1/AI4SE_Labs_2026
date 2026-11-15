"""Generate structural Python code chunks using only the standard library.

Sizes use a conservative, approximate token count (one token per four characters).
Complete functions may exceed the soft limit to preserve their meaning.
"""

import argparse
import ast
import json
import tokenize
from pathlib import Path


EXCLUDED = {".git", "__pycache__", ".venv", "venv", "env", ".env",
            "virtualenv", "node_modules", ".tox", ".mypy_cache", ".pytest_cache"}
DEFINITIONS = (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)


def start_line(node):
    return min([node.lineno] + [item.lineno for item in getattr(node, "decorator_list", [])])


def estimated_tokens(text):
    return (len(text) + 3) // 4


def chunk_file(path, root, target, maximum):
    with tokenize.open(path) as source:
        text = source.read()
    tree = ast.parse(text, filename=str(path))
    lines = text.splitlines(keepends=True)
    relative = path.relative_to(root).as_posix()
    chunks = []

    def source_range(first, last):
        return "".join(lines[first - 1:last])

    # Module imports, constants and executable statements form retrievable context.
    context_nodes = [node for node in tree.body if not isinstance(node, DEFINITIONS)]
    module_context = "\n".join(source_range(start_line(node), node.end_lineno).rstrip()
                               for node in context_nodes)

    def emit(first, last, symbols, kind, context="", parent=None):
        code = source_range(first, last)
        if not code.strip():
            return
        content = f"{context.rstrip()}\n\n{code}" if context else code
        chunks.append({
            "identifier": f"{relative}:{first}-{last}",
            "source_file": relative,
            "language": "python",
            "kind": kind,
            "is_test": "tests" in path.relative_to(root).parts,
            "symbols": symbols,
            "parent_class": parent,
            "start_line": first,
            "end_line": last,
            "context": context,
            "code": code,
            "text": content,
            "estimated_tokens": estimated_tokens(content),
        })

    def pack(units, kind, context, parent=None, fixtures=()):
        def context_for(group):
            extra = [source_range(start_line(method), method.end_lineno).rstrip()
                     for method in fixtures
                     if not group[0][0] <= start_line(method) <= method.end_lineno <= group[-1][1]]
            return "\n\n".join([context] + extra)

        def emit_group(group):
            emit(group[0][0], group[-1][1], [item[2] for item in group],
                 kind, context_for(group), parent)

        group = []
        for unit in units:
            candidate = group + [unit]
            size = estimated_tokens(context_for(candidate) + "\n\n" + source_range(candidate[0][0], unit[1]))
            current_size = estimated_tokens(context_for(group) + "\n\n" + source_range(group[0][0], group[-1][1])) if group else 0
            if group and (size > maximum or current_size >= target):
                emit_group(group)
                group = []
            group.append(unit)
        if group:
            emit_group(group)

    # Partition the original file without dropping comments or module-level code.
    pending = []
    cursor = 1
    module_end = None
    for node in tree.body:
        if not isinstance(node, DEFINITIONS):
            if pending:
                pack(pending, "definition", module_context)
                pending = []
            module_end = node.end_lineno
            continue

        if module_end is not None:
            emit(cursor, module_end, [], "module")
            cursor = module_end + 1
            module_end = None
        first, last = cursor, node.end_lineno
        cursor = last + 1
        methods = [child for child in getattr(node, "body", [])
                   if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef))]
        size = estimated_tokens(module_context + source_range(first, last))
        if isinstance(node, ast.ClassDef) and methods and size > maximum:
            pack(pending, "definition", module_context)
            pending = []
            # Repeat the class header, docstring and initial attributes with methods.
            header_end = start_line(methods[0]) - 1
            class_context = "\n\n".join(part for part in
                                          (module_context, source_range(first, header_end).rstrip()) if part)
            fixtures = [method
                        for method in methods if method.name in {"__init__", "setUp", "setUpClass"}]
            units = []
            method_cursor = header_end + 1
            for index, method in enumerate(methods):
                end = start_line(methods[index + 1]) - 1 if index + 1 < len(methods) else last
                units.append((method_cursor, end, f"{node.name}.{method.name}"))
                method_cursor = end + 1
            pack(units, "class_methods", class_context, node.name, fixtures)
        else:
            pending.append((first, last, node.name))
    pack(pending, "definition", module_context)
    emit(cursor, len(lines), [], "module")
    return chunks


def main():
    directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=directory / "AI4SE_Playground")
    parser.add_argument("--output", type=Path, default=directory / "chunks.json")
    parser.add_argument("--target-tokens", type=int, default=800)
    parser.add_argument("--max-tokens", type=int, default=1200, help="Soft limit preserving whole functions")
    args = parser.parse_args()
    if not 0 < args.target_tokens <= args.max_tokens:
        parser.error("Require 0 < target-tokens <= max-tokens")
    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"Repository directory does not exist: {root}")
    chunks = []
    files = 0
    for path in sorted(root.rglob("*.py")):
        if any(part.lower() in EXCLUDED for part in path.relative_to(root).parts[:-1]):
            continue
        if path.is_symlink() or not path.is_file():
            continue
        # Also recognize virtual environments with nonstandard directory names.
        if any((parent / "pyvenv.cfg").is_file() for parent in path.parents if parent != root and root in parent.parents):
            continue
        chunks.extend(chunk_file(path, root, args.target_tokens, args.max_tokens))
        files += 1
    # Build everything before replacing the output, so parse errors preserve prior results.
    args.output.write_text(json.dumps(chunks, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Generated {len(chunks)} chunks from {files} Python files in {args.output}")


if __name__ == "__main__":
    main()
