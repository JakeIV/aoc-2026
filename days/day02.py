"""Advent of Code 2026 - Day 02."""

from __future__ import annotations


def parse(data: str) -> list[str]:
    """Parse raw puzzle input."""
    return list(data)


def part1(data: str) -> int | str | None:
    """Solve Part 1."""
    instructions = parse(data)
    waypoints = "roygbv"
    distance = 0
    currentindex = 0
    for instruction in instructions:
        if waypoints[currentindex] == instruction:
            distance += 6
        else:
            index = waypoints.find(instruction)
            if index > currentindex:
                distance += (index - currentindex)
                currentindex = index
            else:
                distance += ((6 - currentindex) + index)
                currentindex = index

    return distance


def part2(data: str) -> int | str | None:
    """Solve Part 2."""
    instructions = parse(data)
    order = "rvbgyo"
    sorted_instructions = sorted(instructions, key=order.index)
    waypoints = "roygbv"
    distance = 0
    currentindex = 0
    for instruction in sorted_instructions:
        if waypoints[currentindex] == instruction:
            distance += 6
        else:
            index = waypoints.find(instruction)
            if index > currentindex:
                distance += (index - currentindex)
                currentindex = index
            else:
                distance += ((6 - currentindex) + index)
                currentindex = index

    return distance
