"""Offline module templates and static inspection. Never imports the target."""
import argparse
import ast
import re
import sys
from pathlib import Path
from pyflakes.checker import Checker

TEMPLATES = {"hikka": "hikka_heroku", "heroku": "hikka_heroku",
             "mcub": "mcub", "fox": "fox"}
SHARED = "hikka/heroku"


def examine(path, target):
    text = path.read_text(encoding="utf-8-sig")
    tree = ast.parse(text, str(path))
    compile(tree, str(path), "exec")
    kinds, names = set(), set()
    errors = 0
    print(path)
    for msg in Checker(tree, filename=str(path)).messages:
        print(type(msg).__name__, msg)
        errors += type(msg).__name__ in {"UndefinedName", "UndefinedLocal", "UndefinedExport"}
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            for base in node.bases:
                kind = {"loader.Module": SHARED, "ModuleBase": "mcub"}.get(ast.unparse(base))
                if kind:
                    kinds.add(kind)
                    print(f"{node.lineno}: класс {node.name}")
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        commands = []
        for dec in node.decorator_list:
            label = ast.unparse(dec.func if isinstance(dec, ast.Call) else dec)
            if label == "loader.command":
                kinds.add(SHARED)
                commands.append(node.name)
            elif label == "command" and isinstance(dec, ast.Call) and dec.args:
                kinds.add("mcub")
                commands.append(ast.unparse(dec.args[0]).strip("'"))
            elif label == "Client.on_message":
                for call in ast.walk(dec):
                    if isinstance(call, ast.Call) and ast.unparse(call.func) == "fox_command" and call.args:
                        kinds.add("fox")
                        if "fox_sudo(" not in ast.unparse(dec):
                            print(f"{node.lineno}: проверь права, не найден fox_sudo")
                        arg = call.args[0]
                        commands.extend(ast.unparse(v).strip("'") for v in
                                        (arg.elts if isinstance(arg, ast.List) else [arg]))
        if not commands and node.name.endswith("cmd") and SHARED in kinds:
            commands.append(node.name[:-3])
        for cmd in commands:
            print(f"{node.lineno}: команда {cmd} → {node.name}")
            if cmd.lower() in names or not isinstance(node, ast.AsyncFunctionDef):
                print("Ошибка: повтор команды или синхронный обработчик")
                errors += 1
            names.add(cmd.lower())
    print("Формат:", ", ".join(sorted(kinds)) or "не распознан")
    if len(kinds) > 1:
        print("Проверь смешение API")
    expected = SHARED if target in ("hikka","heroku") else target
    if expected and kinds != {expected}:
        print("Формат не подтверждён для", target)
        errors += 1
    if not names:
        print("Команды не найдены. Проверь декораторы, алиасы или watcher вручную")
    print("Ошибок:", errors)
    return bool(errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    new = sub.add_parser("new")
    new.add_argument("platform", choices=TEMPLATES)
    new.add_argument("output", type=Path)
    check = sub.add_parser("check")
    check.add_argument("paths", nargs="+", type=Path)
    check.add_argument("--target", choices=TEMPLATES)
    read = sub.add_parser("read")
    read.add_argument("path", type=Path)
    read.add_argument("--start", type=int, default=1)
    read.add_argument("--limit", type=int, default=50)
    read.add_argument("--find", default="")
    args = parser.parse_args()
    if args.action == "new":
        src = Path(__file__).resolve().parents[1] / "assets" / (TEMPLATES[args.platform]+".py")
        if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_]*\.py", args.output.name):
            parser.error("используй простое имя файла, например wordcount.py")
        args.output.parent.mkdir(exist_ok=True, parents=True)
        with args.output.open("xb") as f:
            f.write(src.read_bytes())
        return examine(args.output, args.platform)
    if args.action == "read":
        if min(args.start, args.limit) < 1:
            parser.error("нумерация с 1")
        with args.path.open(encoding="utf-8-sig", errors="replace") as f:
            remaining = args.limit
            for i, line in enumerate(f, 1):
                if i >= args.start and args.find.casefold() in line.casefold():
                    print(f"{i}: {line.rstrip()[:800]}")
                    remaining -= 1
                    if not remaining:
                        break
        return 0
    failed = False
    for path in args.paths:
        try:
            failed |= examine(path, args.target)
        except Exception as exc:
            print(path, exc)
            failed = True
    return failed


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(int(main()))
    except OSError as exc:
        sys.exit(str(exc))
