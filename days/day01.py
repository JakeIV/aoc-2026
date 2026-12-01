"""Advent of Code 2026 - Day 01."""

from __future__ import annotations
from collections import Counter
from math import prod


def parse(data: str) -> list[int]:
    """Parse raw puzzle input."""
    return [int(line) for line in data.splitlines() if line.strip()]


def part1(data: str) -> int | str | None:
    """Solve Part 1."""
    ints = parse(data)
    top3 = Counter(ints).most_common(3)
    total = prod(num for num, _ in top3)
    return total


def part2(data: str) -> int | str | None:
    """Solve Part 2."""
    ints = parse(data)
    count = Counter(ints).most_common()
    low3 = count[-3:]
    total = prod(num for num, _ in low3)
    return total
