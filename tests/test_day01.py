"""Tests for Advent of Code 2026 - Day 01."""

import unittest

from days import day01
from utils import read_input


class TestDay01(unittest.TestCase):
    def setUp(self) -> None:
        self.example = read_input(1, example=True)

    def test_part1_example(self) -> None:
        # Update with the expected answer from the puzzle description
        self.assertIsNone(day01.part1(self.example))

    def test_part2_example(self) -> None:
        # Update with the expected answer from the puzzle description
        self.assertIsNone(day01.part2(self.example))


if __name__ == "__main__":
    unittest.main()
