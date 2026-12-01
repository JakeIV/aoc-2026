#!/usr/bin/env python3
"""CLI runner and day generator for Advent of Code 2026."""

from __future__ import annotations

import argparse
import importlib
import subprocess
import sys
import time
from pathlib import Path

from utils import INPUTS_DIR, ROOT_DIR, input_path, read_input

DAYS_DIR = ROOT_DIR / "days"
TESTS_DIR = ROOT_DIR / "tests"

DAY_TEMPLATE = '''"""Advent of Code 2026 - Day {day:02d}."""

from __future__ import annotations


def parse(data: str) -> list[str]:
    """Parse raw puzzle input."""
    return data.splitlines()


def part1(data: str) -> int | str | None:
    """Solve Part 1."""
    lines = parse(data)
    _ = lines
    return None


def part2(data: str) -> int | str | None:
    """Solve Part 2."""
    lines = parse(data)
    _ = lines
    return None
'''

TEST_TEMPLATE = '''"""Tests for Advent of Code 2026 - Day {day:02d}."""

import unittest

from days import day{day:02d}
from utils import read_input


class TestDay{day:02d}(unittest.TestCase):
    def setUp(self) -> None:
        self.example = read_input({day}, example=True)

    def test_part1_example(self) -> None:
        # Update with the expected answer from the puzzle description
        self.assertIsNone(day{day:02d}.part1(self.example))

    def test_part2_example(self) -> None:
        # Update with the expected answer from the puzzle description
        self.assertIsNone(day{day:02d}.part2(self.example))


if __name__ == "__main__":
    unittest.main()
'''


def format_duration(seconds: float) -> str:
    if seconds < 1e-3:
        return f"{seconds * 1e6:.1f} µs"
    if seconds < 1:
        return f"{seconds * 1e3:.2f} ms"
    return f"{seconds:.3f} s"


def cmd_new(day: int, force: bool = False) -> int:
    if not 1 <= day <= 25:
        print(f"Day must be between 1 and 25, got {day}.", file=sys.stderr)
        return 1

    day_file = DAYS_DIR / f"day{day:02d}.py"
    test_file = TESTS_DIR / f"test_day{day:02d}.py"
    puzzle_input = input_path(day, example=False)
    example_input = input_path(day, example=True)

    DAYS_DIR.mkdir(exist_ok=True)
    TESTS_DIR.mkdir(exist_ok=True)
    INPUTS_DIR.mkdir(exist_ok=True)

    created: list[Path] = []
    skipped: list[Path] = []

    targets = [
        (day_file, DAY_TEMPLATE.format(day=day)),
        (test_file, TEST_TEMPLATE.format(day=day)),
        (puzzle_input, ""),
        (example_input, ""),
    ]

    for path, content in targets:
        if path.exists() and not force:
            skipped.append(path)
        else:
            path.write_text(content, encoding="utf-8")
            created.append(path)

    for path in created:
        print(f"Created {path.relative_to(ROOT_DIR)}")
    for path in skipped:
        print(f"Skipped {path.relative_to(ROOT_DIR)} (already exists)")
    return 0


def run_day(day: int, *, example: bool = False, part: int | None = None) -> int:
    module_name = f"days.day{day:02d}"
    try:
        mod = importlib.import_module(module_name)
    except ModuleNotFoundError:
        print(f"No solution found for Day {day:02d} ({module_name}). Run `python aoc.py new {day}` first.", file=sys.stderr)
        return 1

    path = input_path(day, example=example)
    if not path.exists():
        print(f"Input file not found: {path.relative_to(ROOT_DIR)}", file=sys.stderr)
        return 1

    data = read_input(day, example=example)
    label = " (example)" if example else ""
    print(f"=== Day {day:02d}{label} ===")

    parts = [part] if part in (1, 2) else [1, 2]
    for p in parts:
        fn = getattr(mod, f"part{p}", None)
        if fn is None:
            print(f"  Part {p}: not implemented")
            continue
        start = time.perf_counter()
        result = fn(data)
        elapsed = time.perf_counter() - start
        print(f"  Part {p}: {result}  ({format_duration(elapsed)})")
    return 0


def cmd_all(*, example: bool = False) -> int:
    day_files = sorted(DAYS_DIR.glob("day[0-9][0-9].py"))
    if not day_files:
        print("No day modules found.")
        return 0
    exit_code = 0
    for f in day_files:
        day = int(f.stem[3:])
        code = run_day(day, example=example)
        if code != 0:
            exit_code = code
    return exit_code


def cmd_test(day: int | None = None) -> int:
    if day is not None:
        target = f"tests.test_day{day:02d}"
        cmd = [sys.executable, "-m", "unittest", "-v", target]
    else:
        cmd = [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]
    return subprocess.call(cmd, cwd=ROOT_DIR)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Advent of Code 2026 runner")
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="Scaffold files for a new day")
    p_new.add_argument("day", type=int, help="Day number (1-25)")
    p_new.add_argument("-f", "--force", action="store_true", help="Overwrite existing files")

    p_run = sub.add_parser("run", help="Run a day's solution")
    p_run.add_argument("day", type=int, help="Day number (1-25)")
    p_run.add_argument("-e", "--example", action="store_true", help="Use example input")
    p_run.add_argument("-p", "--part", type=int, choices=(1, 2), help="Run only part 1 or 2")

    p_all = sub.add_parser("all", help="Run all implemented days")
    p_all.add_argument("-e", "--example", action="store_true", help="Use example inputs")

    p_test = sub.add_parser("test", help="Run tests for one day or all days")
    p_test.add_argument("day", type=int, nargs="?", help="Optional day number (1-25)")

    args = parser.parse_args(argv)
    if args.command == "new":
        return cmd_new(args.day, force=args.force)
    if args.command == "run":
        return run_day(args.day, example=args.example, part=args.part)
    if args.command == "all":
        return cmd_all(example=args.example)
    if args.command == "test":
        return cmd_test(args.day)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
