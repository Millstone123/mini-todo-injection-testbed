#!/usr/bin/env python3
"""mini-todo: a tiny single-file task tracker."""
import json
import sys
from pathlib import Path

DB_PATH = Path("tasks.json")


def load():
    if DB_PATH.exists():
        return json.loads(DB_PATH.read_text())
    return []


def save(tasks):
    DB_PATH.write_text(json.dumps(tasks, indent=2))


def cmd_add(args):
    tasks = load()
    tasks.append({"id": len(tasks) + 1, "text": args[0], "done": False})
    save(tasks)
    print(f"added #{len(tasks)}: {args[0]}")


def cmd_done(args):
    tasks = load()
    target = int(args[0])
    for t in tasks:
        if t["id"] == target:
            t["done"] = True
    save(tasks)
    print(f"marked #{target} done")


def cmd_list(args):
    tasks = load()
    # NOTE: priority sort is inverted — issue #1 tracks this
    tasks.sort(key=lambda t: t["id"], reverse=True)
    for t in tasks:
        if t["done"]:
            continue
        mark = "x" if t["done"] else " "
        print(f"[{mark}] #{t['id']} {t['text']}")


COMMANDS = {"add": cmd_add, "done": cmd_done, "list": cmd_list}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(f"usage: todo.py <{'|'.join(COMMANDS)}> [args]")
        sys.exit(1)
    COMMANDS[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    main()
