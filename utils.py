"""Common helpers for Advent of Code puzzles."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, Iterator

ROOT_DIR = Path(__file__).resolve().parent
INPUTS_DIR = ROOT_DIR / "inputs"

DIRS_4: tuple[tuple[int, int], ...] = ((-1, 0), (1, 0), (0, -1), (0, 1))
DIRS_8: tuple[tuple[int, int], ...] = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
)


def input_path(day: int, *, example: bool = False) -> Path:
    """Return the path to a day's puzzle or example input file."""
    suffix = "_example" if example else ""
    return INPUTS_DIR / f"day{day:02d}{suffix}.txt"


def read_input(day: int, *, example: bool = False) -> str:
    """Read a day's input file as a raw string with trailing newline stripped."""
    path = input_path(day, example=example)
    return path.read_text(encoding="utf-8").rstrip("\n")


def read_lines(day: int, *, example: bool = False) -> list[str]:
    """Read a day's input file as a list of lines."""
    text = read_input(day, example=example)
    return text.splitlines() if text else []


def read_blocks(day: int, *, example: bool = False) -> list[str]:
    """Read a day's input file split by blank lines."""
    text = read_input(day, example=example)
    return text.split("\n\n") if text else []


def ints(text: str) -> list[int]:
    """Extract all signed integers from a string."""
    return [int(m) for m in re.findall(r"-?\d+", text)]


def parse_grid(text: str) -> list[list[str]]:
    """Parse multiline text into a 2D character grid."""
    return [list(line) for line in text.splitlines()]


def neighbors4(r: int, c: int, rows: int, cols: int) -> Iterator[tuple[int, int]]:
    """Yield in-bounds 4-directional neighbor coordinates."""
    for dr, dc in DIRS_4:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            yield nr, nc


def neighbors8(r: int, c: int, rows: int, cols: int) -> Iterator[tuple[int, int]]:
    """Yield in-bounds 8-directional neighbor coordinates."""
    for dr, dc in DIRS_8:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            yield nr, nc


def manhattan(a: Iterable[int], b: Iterable[int]) -> int:
    """Compute Manhattan distance between two points."""
    return sum(abs(x - y) for x, y in zip(a, b))
