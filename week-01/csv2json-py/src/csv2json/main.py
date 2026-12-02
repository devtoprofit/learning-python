"""CSV to JSON converter"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any


def coerce(value: str) -> bool | str | int | float:
    low = value.strip().lower()
    if low == "true":
        return True
    if low == "false":
        return False

    try:
        return int(value)
    except ValueError:
        pass

    try:
        return float(value)
    except ValueError:
        pass

    return value


def csv_to_records(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [{k: coerce(v) for k, v in row.items()} for row in reader]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("path", type=Path)
    p.add_argument("--out", type=Path)
    p.add_argument("--pretty", action="store_true")
    args = p.parse_args(argv)

    records = csv_to_records(args.path)
    text = json.dumps(records, ensure_ascii=False, indent=2 if args.pretty else None)

    if args.out:
        args.out.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text + "\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
