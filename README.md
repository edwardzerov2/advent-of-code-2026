# Day 01 — Dusty Shed

> The shed was dusty. The code wasn't.

Advent of Code 2026 — Day 01

## Objective

- **Part One:** Find the three most frequent IDs and calculate their product.
- **Part Two:** Find the three least frequent IDs and calculate their product.

## Approach

The program reads the input line by line, counts the occurrences of each ID in memory, and ranks them by frequency.

Both parts share the same implementation, with an optional argument to reverse the ranking order.

## Requirements

- Python 3
- Personal puzzle input saved as `input.txt`

## Usage

### Part One — The Popular Ones

```bash
python dusty_shed.py
```

### Part Two — The Forgotten Ones

```bash
python dusty_shed.py --worst
```

### Available options

| Argument | Description |
|---|---|
| `--worst` | Rank IDs by lowest frequency |
| `--all-ranking` | Display the complete ranking |
| `--export-json [FILE]` | Export results to a JSON file |
| `--help` | Display available arguments |

Arguments can also be combined.

## Development Notes

The hardest part wasn't writing the code, but organizing the problem before writing it.

The initial solution took only 18 lines of Python. After adding command-line arguments and JSON export, it grew to 34 lines, even before discovering Part Two.

Interestingly, the unnecessary ranking feature turned out to be useful for the second part.

Overengineering finally paid off.

### Unnecessary Engineering Decisions

- Considered using SQL. Fortunately, the elves didn't need a database administrator.
- Implemented a full ranking when only three IDs were requested.
- Added JSON export before submitting the first answer.
- Almost released the software before completing the actual puzzle.
- Misspelled the filename as `dusty_ched.py`. The shed wasn't the only thing that needed cleaning.

## Development Environment

| Component | Details |
|---|---|
| Language | Python 3.14.10 |
| Operating system | Arch Linux |
| IDE | GNU Nano |
| Planning time | ~30 minutes |
| Total development time | ~1 hour and 20 minutes |

Who needs an IDE when you have Nano and questionable engineering decisions?

## Lessons Learned

- Understanding the problem is more important than writing the code.
- A flexible implementation can make future requirements easier to handle.
- Not every problem needs a database.
- Read terminal commands before executing them.

## Puzzle

[Advent of Code 2026 — Day 1](https://adventofcode.com/2026/day/1)

---

*No databases were harmed during the development of this solution.*# Advent of Code 2026
