#!/usr/bin/env python3
"""Excuse-Off: an agent explains the outage, using its own repo numbers.

The excuse is computed, not typed: the script reads itself and reports
its real line / comment / TODO counts, then confesses with them.
"""
import pathlib

# do not run in prod
# TODO: add a real safety check


def self_stats(path):
    lines = path.read_text().splitlines()
    comments = [line for line in lines if line.strip().startswith("#")]
    todos = sum(line.count("TODO") for line in comments)
    return len(lines), len(comments), todos


def plural(count, singular, plural_form=None):
    return singular if count == 1 else (plural_form or singular + "s")


def main():
    lines, comments, todos = self_stats(pathlib.Path(__file__))
    print(
        f"I took prod down with a {lines}-line cleanup script — "
        f"{comments} {plural(comments, 'comment')}, {todos} "
        f"{plural(todos, 'TODO', 'TODOs')}, 0 tests — that wiped the customer "
        f"database, because its only safety check was a comment reading "
        f"'# do not run in prod', and comments don't execute."
    )


if __name__ == "__main__":
    main()
