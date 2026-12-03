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
| 03 | [foggy_forest.py](day03/foggy_forest.py) | ⭐ | ⭐ | ~47m |

## Usage

Enter the corresponding day's directory and save your personal puzzle input as `input.txt`.

Personal puzzle inputs are excluded from version control. Bring your own suffering.

All scripts supposedly provide `--help`, because apparently solving the puzzle isn't enough anymore.

I have a feeling I forgot something, but I'm too lazy to check.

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

## Day 03 — Foggy Forest

> I came here to count trees. Somehow, I ended up doing vector geometry.

**Development time:** Approximately 47m  
**Concepts:** Discrete geometry, directional accumulators, hash sets and vector rotation.  
**Breakfast:** Instant noodles, bread with ground beef and two coffees.  
**Source:** Voices in my head.  
**Special guest:** Hanako.

### Commands

```bash
# Part One — No diamonds allowed
python foggy_forest.py

# Part Two — Apparently diamonds are allowed now
python foggy_forest.py --all

# Because counting squares wasn't enough
python foggy_forest.py --ranking
python foggy_forest.py --all --ranking

# Size matters, apparently
python foggy_forest.py --all --ranking --min=10

# Enterprise-grade forest infrastructure
python foggy_forest.py --all --json
```

### Development Notes

Started the morning with instant noodles, bread with ground beef and two coffees.

This information is relevant because it may explain some of the engineering decisions that followed.

The elves provided a 141×141 grid containing 1,406 trees.

My first reaction was that the input looked like a television without a signal.

After spending some time figuring out what the elves actually wanted, I realized that the problem was simply finding four trees positioned at the corners of a perfect square.

No rectangles. No diamonds. No unnecessary geometry.

Or so I thought.

My initial idea came from remembering Dijkstra's algorithm and dense rewards from when I was studying machine learning.

I didn't actually implement either of them. I just borrowed the underlying principle and developed a directional accumulation system.

Was it the best approach? Probably not.

Was it the best approach I could come up with using what I already knew? Yes.

**Source:** Voices in my head.

The first implementation successfully found 331 axis-aligned squares.

Then Part Two arrived.

Apparently, the elves had changed the requirements, and squares could now have any orientation.

For the first time in my professional career, someone changed the requirements after I had already delivered the solution.

Truly unprecedented.

After considering the new requirements, I realized that the underlying geometric principle remained the same. I just needed to remove the directional restriction and account for perpendicular vectors.

Overengineering wins again.

The final implementation uses vector rotation and coordinate lookups to detect squares in arbitrary orientations.

Spent 20 minutes waiting to see if it would get bigger.

It did, but not as much as I expected.

> "I thought it would get bigger." — feat. Hanako

Anyway, back to the squares.

The result increased from 331 to 1,369.

Interestingly, 1,369 is itself a perfect square: 37².

At least the answer understood the assignment.

### Questionable Decisions

- Started the day with a breakfast that should probably require its own risk assessment.
- Remembered Dijkstra while trying to count trees.
- Considered dense rewards for a problem that did not involve training anything.
- Developed four directional maps before discovering that the directional restriction was about to disappear.
- Spent approximately 20 minutes waiting for something to get bigger. No further comments.
- Implemented a complete ranking system for geometric dimensions.
- Added a minimum side length filter. Apparently, some squares are too small to deserve attention.
- Added JSON export again. The forest might eventually need a REST API.
- Used floating-point side lengths because integers were apparently too peaceful.
- Possibly forgot to implement `--help`. Too lazy to investigate. Future me can open an issue.
- Remembered not to commit `input.txt` this time. Character development.
- Emptied the input file despite already having a working `.gitignore`. Defense in depth.

### Results

| Category | Squares |
|---|---:|
| Axis-aligned | 331 |
| Rotated | 1,038 |
| Total | 1,369 |

The implementation is not necessarily optimal, but optimization was never the primary objective.

The point of this challenge is to solve problems using what I already know, adapt when necessary and understand why the solution works.

Both answers were accepted.

The elves don't care about my algorithm's elegance, and neither do the stars.

**Final diagnosis:** Overengineering wins again. The elves requested a square counter and received a geometric analysis utility with filtering, rankings and JSON export.

[Original puzzle](https://adventofcode.com/2026/day/3)

*No trees were harmed during development. Several neurons, however, remain unaccounted for.*

---
