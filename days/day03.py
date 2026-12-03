"""Advent of Code 2026 - Day 03."""

from __future__ import annotations


def parse(data: str) -> list[str]:
    """Parse raw puzzle input."""
    return data.splitlines()


def part1(data: str) -> int | str | None:
    """Solve Part 1."""
    grid = parse(data)
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0])

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "#":
                continue
            max_d = min(rows - 1 - r, cols - 1 - c)
            for d in range(1, max_d + 1):
                if (
                    grid[r][c + d] == "#"
                    and grid[r + d][c] == "#"
                    and grid[r + d][c + d] == "#"
                ):
                    count += 1
    return count


def part2(data: str) -> int | str | None:
    """Solve Part 2."""
    grid = parse(data)
    points = [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "#"
    ]
    point_set = set(points)

    count = 0
    for i, (r1, c1) in enumerate(points):
        for r2, c2 in points[i + 1:]:
            dc = c2 - c1
            if dc <= 0:
                continue
            dr = r2 - r1
            if (r1 + dc, c1 - dr) in point_set and (r2 + dc, c2 - dr) in point_set:
                count += 1
    return count
