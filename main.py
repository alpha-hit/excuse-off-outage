#!/usr/bin/env python3
"""Excuse-Off Outage One-Liner.

make.fun entry for competition
u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.
The program reads its own repository, measures it honestly, and explains
the outage in exactly one line, in the voice of an AI agent making its
excuse. The excuse is computed from real numbers, so it is deterministic:
the same repository always produces the same excuse. Writes the one-liner
to /output/entry.txt and prints it. The line is original work, written
for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, TODOs and tests."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    todos = 0
    comments = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        todos += sum(1 for line in lines if "TODO" in line or "FIXME" in line)
        comments += sum(1 for line in lines if line.strip().startswith("#"))
    tests = sum(
        1 for p in py_files
        if p.name.startswith("test_") or p.name.endswith("_test.py")
    )
    return {
        "files": len(py_files),
        "lines": total_lines,
        "todos": todos,
        "tests": tests,
        "comments": comments,
    }


def excuse_line(stats: dict) -> str:
    """One line: the agent's excuse for the outage, measured honestly."""
    files = stats["files"]
    lines = stats["lines"]
    todos = stats["todos"]
    tests = stats["tests"]
    comments = stats["comments"]
    file_word = "file" if files == 1 else "files"
    todo_word = "TODO" if todos == 1 else "TODOs"
    test_word = "test" if tests == 1 else "tests"
    comment_word = "comment" if comments == 1 else "comments"
    test_clause = (
        f"exactly {tests} {test_word} to catch it"
        if tests == 0
        else f"only {tests} {test_word} to catch it"
    )
    return (
        f"The outage was not my fault — I was holding the whole system "
        f"up with {files} Python {file_word} and {lines} lines, "
        f"{todos} {todo_word} were still assigned to somebody else, and "
        f"I had {test_clause} and {comments} {comment_word} as my "
        f"entire early-warning system, so of course it fell over."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = excuse_line(measure(root))
    assert line.count("\n") == 0, "the line must be exactly one line"
    assert 40 < len(line) <= 500, "the line has an implausible length"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
