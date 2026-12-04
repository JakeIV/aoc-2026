"""Advent of Code 2026 - Day 04."""

from __future__ import annotations

import numpy as np


def parse(data: str) -> list[str]:
    """Parse raw puzzle input."""
    return data.splitlines()


def min_instructions(barcode: str) -> int:
    """Return the fewest printer instructions needed to reproduce a barcode."""
    known = [(i, ch) for i, ch in enumerate(barcode) if ch != "?"]
    if len({ch for _, ch in known}) <= 1:
        return 1

    for p in range(1, len(barcode) + 1):
        slots: dict[int, str] = {}
        for i, ch in known:
            r = i % p
            prev = slots.get(r)
            if prev is not None and prev != ch:
                break
            slots[r] = ch
        else:
            return p

    return len(barcode)


def part1(data: str) -> int | str | None:
    """Solve Part 1."""
    lines = parse(data)
    return sum(min_instructions(line) for line in lines if line)


def min_instructions_fft(barcode: str) -> int:
    """Return the fewest printer instructions for a long barcode via FFT."""
    n = len(barcode)
    if n == 0:
        return 0

    arr = np.frombuffer(barcode.encode("ascii"), dtype=np.uint8)
    known = arr != ord("?")
    colors = np.unique(arr[known])
    if len(colors) <= 1:
        return 1

    size = 1 << (2 * n - 1).bit_length()
    spec = np.abs(np.fft.rfft(known.astype(np.float64), n=size)) ** 2
    for color in colors:
        mask = (arr == color).astype(np.float64)
        spec -= np.abs(np.fft.rfft(mask, n=size)) ** 2

    conflicts = np.fft.irfft(spec, n=size)[:n]
    forbidden = conflicts > 0.5

    for p in range(1, n + 1):
        if not forbidden[p::p].any():
            return p

    return n


def part2(data: str) -> int | str | None:
    """Solve Part 2."""
    barcode = "".join(parse(data))
    return min_instructions_fft(barcode)
