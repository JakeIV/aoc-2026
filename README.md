# Advent of Code 2026

Python workspace for [Advent of Code 2026](https://adventofcode.com/2026).

## Structure

- `aoc.py` — CLI to scaffold new days, run solutions with timing, and run tests
- `utils.py` — Shared helpers (`read_input`, `read_lines`, `read_blocks`, `ints`, grid/neighbor helpers, `manhattan`)
- `days/dayXX.py` — Daily solutions (`parse`, `part1`, `part2`)
- `inputs/dayXX.txt` — Personal puzzle inputs (gitignored)
- `inputs/dayXX_example.txt` — Example inputs from puzzle descriptions
- `tests/test_dayXX.py` — Unit tests for each day

## Usage

Activate the virtual environment (optional, everything works with stdlib Python too):

```bash
source .venv/bin/activate
```

Scaffold a new day (creates solution, test, and input files):

```bash
python aoc.py new 2
```

Run a day's solution (real input or example input):

```bash
python aoc.py run 1
python aoc.py run 1 --example
python aoc.py run 1 --part 1
```

Run all implemented days:

```bash
python aoc.py all
```

Run tests:

```bash
python aoc.py test       # all days
python aoc.py test 1     # day 1 only
```
