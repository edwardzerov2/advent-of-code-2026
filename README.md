# Advent of Code 2026

25 days of programming, questionable engineering decisions, and solving problems that nobody asked me to solve.

## Development Environment

| Component | Details |
|---|---|
| Language | Python 3.14.10 |
| Operating system | Arch Linux |
| IDE | GNU Nano (yes, Nano) |
| Dependencies | Python standard library |
| Budget | Coffee |
| Mental stability | Under evaluation |

Who needs an IDE when you have Nano and enough caffeine to make questionable decisions?

## Progress

| Day | Solution | Part One | Part Two | Time |
|---|---|---|---|---|
| 01 | [dusty_shed.py](day01/dusty_shed.py) | ⭐ | ⭐ | 1h 20m |
| 02 | [robot_path.py](day02/robot_path.py) | ⭐ | ⭐ | 50m |

## Usage

Enter the corresponding day's directory and save your personal puzzle input as `input.txt`.

Input files are intentionally empty. Bring your own suffering.

All scripts provide `--help`, because apparently solving the puzzle isn't enough anymore.

Reminder to my future self: Do not commit personal puzzle inputs. Check git status before pushing. We have already discussed this, and apparently I need written documentation to remember it.

## Development Philosophy

- Use what I already know.
- Learn something new when my existing knowledge stops working.
- Spend more time understanding the question than answering it.
- Implement features nobody requested.
- Preserve old solutions, including their questionable decisions.
- Avoid databases until absolutely necessary.
- Export everything to JSON for reasons yet to be discovered.

The goal is to observe my evolution, not pretend I knew everything from the beginning.

---

## Day 01 — Dusty Shed

> The shed was dusty. The code wasn't.

**Development time:** 1h 20m  
**Lines of code:** 18 → 34  
**Concepts:** Frequency counting, sorting and ranking.

### Commands

```bash
# Part One
python dusty_shed.py

# Part Two
python dusty_shed.py --worst

# Because apparently three results weren't enough
python dusty_shed.py --all-ranking

# Because everything needs JSON
python dusty_shed.py --export-json
```

### Development Notes

Spent approximately 30 minutes trying to understand what the elves wanted.

The actual solution took only 18 lines. Naturally, I couldn't leave it alone, so I added command-line arguments, a complete ranking and JSON export.

By the time I discovered Part Two, the unnecessary ranking feature was already useful.

For once, overengineering was rewarded instead of punished.

### Questionable Decisions

- Considered using SQL to count numbers. A perfectly reasonable response to a problem that required a dictionary.
- Implemented an entire ranking system when only three results were requested.
- Added JSON export before submitting the first answer.
- Almost released the software before finishing the puzzle.
- Misspelled `dusty_shed.py` as `dusty_ched.py`. Apparently, the keyboard needed cleaning too.
- Forgot that Advent of Code puzzle inputs shouldn't be uploaded to public repositories. The robot followed its instructions better than I followed mine.

**Final diagnosis:** More thinking than coding, with an unnecessary database consultation.

[Original puzzle](https://adventofcode.com/2026/day/1)

*No databases were harmed during development.*

---

## Day 02 — Robot Path

> Around the world. Literally.

**Development time:** 50m (07:20–08:10)  
**Lines of code:** 123 (not intentional, despite appearances)  
**Concepts:** Modular arithmetic, cyclic navigation and greedy algorithms.  
**Soundtrack:** Daft Punk.

### Commands

```bash
# Part One
python robot_path.py

# Part Two
python robot_path.py --max-seq

# Things the elves never asked for
python robot_path.py --min-seq
python robot_path.py --min-track
python robot_path.py --max-track

# Watch the consequences of my decisions
python robot_path.py --max-seq --show-seq

# The robot is now ready for enterprise integration
python robot_path.py --max-seq --json
```

### Development Notes

Started the morning with coffee and the intention of spending an hour burning neurons.

Instead, I spent a considerable amount of time trying to figure out what the question was actually asking.

I was looking for an optimal combination of colors before realizing that the track order was already written in the first paragraph.

Reading comprehension remains my greatest adversary.

The original plan involved sequential searches, checkpoints and tracking the robot's movement.

Unfortunately, modular arithmetic exists.

That ruined a perfectly good opportunity to write an unnecessarily complicated algorithm.

When Part Two appeared, it asked me to do exactly what I had mistakenly thought Part One was asking.

Well, that was anticlimactic.

### Questionable Decisions

- Implemented both minimum and maximum greedy sequence optimization because apparently one direction wasn't enough.
- Added custom tracks despite being explicitly given a fixed track.
- Implemented track reordering. The elves wanted to rearrange the program, so naturally I also rearranged the infrastructure.
- Added JSON export again. The robot might need a CI/CD pipeline someday.
- Spent time choosing a filename instead of writing code.
- Listened to Daft Punk while making a robot travel around a repeating track. At least one decision made sense.
- Somehow finished with exactly 123 lines of code. It looks intentional. It wasn't. I wish I could take credit for that.

The optimization modes use greedy selection and frequency-based heuristics. Global optimality is not guaranteed, and neither is my ability to read the next question correctly.

**Final diagnosis:** The mathematical solution was simple. I compensated by developing additional software.

[Original puzzle](https://adventofcode.com/2026/day/2)

*The elves asked for a number. They received 123 lines of Python and a JSON interface.*

---
