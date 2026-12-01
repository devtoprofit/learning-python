"""CLI-calculator"""
from __future__ import annotations

import argparse
import json
import operator
import re
import sys
from collections.abc import Callable
from pathlib import Path

HISTORY_FILE = Path("history.json")
MAX_HISTORY = 50

OPS: dict[str, Callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv, # type: ignore
    "//": operator.floordiv, # type: ignore
    "%": operator.mod,
}

TOKEN = re.compile(r"\s*(\d+\.?\d*|//|[+\-*/%])\s*")


def tokenize(expr: str) -> list[str]:
    tokens: list[str] = []
    pos = 0
    while pos < len(expr):
        m = TOKEN.match(expr, pos)
        if not m:
            raise ValueError(f"unexpected at {pos}: {expr[pos:]!r}")
        tokens.append(m.group(1))
        pos = m.end()
    return tokens


def evaluate(tokens: list[str]) -> float:
    if not tokens:
        raise ValueError("empty expression")
    result = float(tokens[0])
    i = 1
    while i < len(tokens):
        op, rhs = tokens[i], float(tokens[i + 1])
        if op not in OPS:
            raise ValueError(f"unknown op: {op}")
        try:
            result = OPS[op](result, rhs)
        except ZeroDivisionError as e:
            raise ValueError("division by zero") from e
        i += 2
    return result


def load_history() -> list[dict[str, str]]:
    if not HISTORY_FILE.exists():
        return []
    return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))


def save_history(h: list[dict[str, str]]) -> None:
    HISTORY_FILE.write_text(
        json.dumps(h[-MAX_HISTORY:], ensure_ascii=False, indent=2),
        encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="CLI-calculator")
    p.add_argument("expression", nargs="?")
    p.add_argument("--history", action="store_true")
    p.add_argument("--clear", action="store_true")
    args = p.parse_args(argv)

    match (args.clear, args.history, args.expression):
        case (True, _, _):
            HISTORY_FILE.unlink(missing_ok=True)
            print("history cleared")
        case (_, True, _):
            for entry in load_history()[-10:]:
                print(f"{entry['expr']} = {entry['result']}")
        case (_, _, None):
            p.print_help()
            return 1
        case (_, _, expr):
            try:
                result = evaluate(tokenize(expr))
            except ValueError as e:
                print(f"error: {e}", file=sys.stderr)
                return 2
            print(result)
            h = load_history()
            h.append({"expr": expr, "result": str(result)})
            save_history(h)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
