# Advent of Code 2026

25 days of programming, questionable engineering decisions,
and solving problems that nobody asked me to solve.

## Development Environment

| Component | Details |
|---|---|
| Language | Python 3.14.10 |
| Operating system | Arch Linux |
| IDE | GNU Nano (yes, Nano) |
| Dependencies | Python standard library |
| Budget | Coffee |
| Mental stability | Under evaluation |

Who needs an IDE when you have Nano and enough caffeine
to make questionable decisions?

## Progress

| Day | Puzzle | Part 1 | Part 2 |
|---|---|:---:|:---:|
| 01 | Dusty Shed | ⭐ | ⭐ |
| 02 | Robot Path | ⭐ | ⭐ |
| 03 | Foggy Forest | ⭐ | ⭐ |
| 04 | Perilous Pier | ⭐ | ⭐ |
| 05 | Rhythmic Factory | ⭐ | ⭐ |
| 06 | Obscured Airfield | ⭐ | ⭐ |

## Daily Development Reports

<!-- DAY 01 START -->

## Day 01 — Dusty Shed ⭐⭐

> The shed was dusty. The code wasn't.

<details>
<summary>Development Report</summary>

### Overview

Count the frequency of each ID and rank the results.

### Solution

**File:** [`dusty_shed.py`](day01/dusty_shed.py)

#### Part 1

Count IDs and sort them by frequency to find the best-ranked results.

#### Part 2

Reuse the ranking to report the worst-ranked results with `--worst`.

### Usage

Place `input.txt` in the same directory as the script.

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

### Results

| Part | Answer | Status |
|---|---:|---|
| Part 1 | — | Accepted |
| Part 2 | — | Accepted |

### Complexity

| Part | Time | Space |
|---|---|---|
| Part 1 | — | — |
| Part 2 | — | — |

### Benchmarks

| Implementation | Execution time |
|---|---:|
| Original | — |
| Optimized | — |

### Validation

—

### Development Log

| Metric | Details |
|---|---|
| Date | — |
| Start | — |
| End | — |
| Development time | 1h 20m |
| Editor | GNU Nano |
| Dependencies | Python standard library |
| Development methodology | Frequency counting, sorting and ranking. |
| Overengineering level | — |
| Lines of code | 18 → 34 lines |

### Theme Song

- Dust in the Wind — Kansas

### Engineering Decisions

- Considered using SQL to count numbers. A perfectly reasonable response to a problem that required a dictionary.
- Implemented an entire ranking system when only three results were requested.
- Added JSON export before submitting the first answer.
- Almost released the software before finishing the puzzle.
- Misspelled `dusty_shed.py` as `dusty_ched.py`. Apparently, the keyboard needed cleaning too.
- Forgot that Advent of Code puzzle inputs shouldn't be uploaded to public repositories. The robot followed its instructions better than I followed mine.

### Developer's Notes

Spent approximately 30 minutes trying to understand what the elves wanted.

The actual solution took only 18 lines. Naturally, I couldn't leave it alone, so I added command-line arguments, a complete ranking and JSON export.

By the time I discovered Part Two, the unnecessary ranking feature was already useful.

For once, overengineering was rewarded instead of punished.

### Final Assessment

More thinking than coding, with an unnecessary database consultation.

*No databases were harmed during development.*

[Original puzzle](https://adventofcode.com/2026/day/1)

</details>

<!-- DAY 01 END -->

<!-- DAY 02 START -->

## Day 02 — Robot Path ⭐⭐

> Around the world. Literally.

<details>
<summary>Development Report</summary>

### Overview

Navigate a robot around a repeating track and optimize its program.

### Solution

**File:** [`robot_path.py`](day02/robot_path.py)

#### Part 1

Use modular arithmetic to keep movements on the repeating track.

#### Part 2

Use greedy selection and frequency-based heuristics to reorder the program.

### Usage

Place `input.txt` in the same directory as the script.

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

### Results

| Part | Answer | Status |
|---|---:|---|
| Part 1 | — | Accepted |
| Part 2 | — | Accepted |

### Complexity

| Part | Time | Space |
|---|---|---|
| Part 1 | — | — |
| Part 2 | — | — |

### Benchmarks

| Implementation | Execution time |
|---|---:|
| Original | — |
| Optimized | — |

### Validation

—

### Development Log

| Metric | Details |
|---|---|
| Date | — |
| Start | 07:20 |
| End | 08:10 |
| Development time | 50m |
| Editor | GNU Nano |
| Dependencies | Python standard library |
| Development methodology | Modular arithmetic, cyclic navigation and greedy algorithms. |
| Overengineering level | — |
| Lines of code | 123 lines |

### Theme Song

- Around the World — Daft Punk

### Engineering Decisions

- Implemented both minimum and maximum greedy sequence optimization because apparently one direction wasn't enough.
- Added custom tracks despite being explicitly given a fixed track.
- Implemented track reordering. The elves wanted to rearrange the program, so naturally I also rearranged the infrastructure.
- Added JSON export again. The robot might need a CI/CD pipeline someday.
- Spent time choosing a filename instead of writing code.
- Somehow finished with exactly 123 lines of code. It looks intentional. It wasn't. I wish I could take credit for that.

### Developer's Notes

Listened to Daft Punk while making a robot travel around a repeating track. At least one decision made sense.

Started the morning with coffee and the intention of spending an hour burning neurons.

Instead, I spent a considerable amount of time trying to figure out what the question was actually asking.

I was looking for an optimal combination of colors before realizing that the track order was already written in the first paragraph.

Reading comprehension remains my greatest adversary.

The original plan involved sequential searches, checkpoints and tracking the robot's movement.

Unfortunately, modular arithmetic exists.

That ruined a perfectly good opportunity to write an unnecessarily complicated algorithm.

When Part Two appeared, it asked me to do exactly what I had mistakenly thought Part One was asking.

Well, that was anticlimactic.

The optimization modes use greedy selection and frequency-based heuristics. Global optimality is not guaranteed, and neither is my ability to read the next question correctly.

### Final Assessment

The mathematical solution was simple. I compensated by developing additional software.

*The elves asked for a number. They received 123 lines of Python and a JSON interface.*

[Original puzzle](https://adventofcode.com/2026/day/2)

</details>

<!-- DAY 02 END -->

<!-- DAY 03 START -->

## Day 03 — Foggy Forest ⭐⭐

> Couldn't see the forest for the squares.

<details>
<summary>Development Report</summary>

### Overview

Find the squares formed by 1,406 trees in a 141×141 grid.

### Solution

**File:** [`foggy_forest.py`](day03/foggy_forest.py)

#### Part 1

Use directional accumulators to count axis-aligned squares.

#### Part 2

Rotate candidate side vectors by 90 degrees and check the other corners with coordinate lookups.

### Usage

Place `input.txt` in the same directory as the script.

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

### Results

| Part | Answer | Status |
|---|---:|---|
| Part 1 | 331 | Accepted |
| Part 2 | 1,369 | Accepted |

### Complexity

| Part | Time | Space |
|---|---|---|
| Part 1 | — | — |
| Part 2 | — | — |

### Benchmarks

| Implementation | Execution time |
|---|---:|
| Original | — |
| Optimized | — |

### Validation

| Category | Squares |
|---|---:|
| Axis-aligned | 331 |
| Rotated | 1,038 |
| Total | 1,369 |

The implementation is not necessarily optimal, but optimization was never the primary objective.

The point of this challenge is to solve problems using what I already know, adapt when necessary and understand why the solution works.

Both answers were accepted.

The elves don't care about my algorithm's elegance, and neither do the stars.

### Development Log

| Metric | Details |
|---|---|
| Date | — |
| Start | — |
| End | — |
| Development time | Approximately 47m |
| Editor | GNU Nano |
| Dependencies | Python standard library |
| Development methodology | Directional accumulators, hash sets and vector rotation. |
| Overengineering level | — |
| Lines of code | — |

### Theme Song

- Forest — System of a Down

### Engineering Decisions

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

### Developer's Notes

> I came here to count trees. Somehow, I ended up doing vector geometry.

**Breakfast:** Instant noodles, bread with ground beef and two coffees.

**Source:** Voices in my head.

**Special guest:** Hanako.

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

### Final Assessment

Overengineering wins again. The elves requested a square counter and received a geometric analysis utility with filtering, rankings and JSON export.

*No trees were harmed during development. Several neurons, however, remain unaccounted for.*

[Original puzzle](https://adventofcode.com/2026/day/3)

</details>

<!-- DAY 03 END -->

<!-- DAY 04 START -->

## Day 04 — Perilous Pier ⭐⭐

> Rage against the printing machine.

<details>
<summary>Development Report</summary>

### Overview

The Elves are having problems with their barcode printer.

Apparently, printing barcodes now requires pattern recognition,
instruction compression, and algorithm optimization.

Instead of purchasing a better printer, management assigned
the problem to the IT department.

Again.

### Solution

**File:** [`barcode_printer.py`](day04/barcode_printer.py)

#### Part 1

Identify the shortest compatible repeating pattern for each
barcode, treating unknown characters (`?`) as wildcards.

Calculate the total number of instructions required to print
all barcodes.

#### Part 2

Combine all barcodes into a single sequence and determine
the shortest compatible repeating pattern for the entire
sequence.

Several implementations were developed and benchmarked
to investigate performance differences.

### Usage

Place `input.txt` in the same directory as the script.

```bash
python barcode_printer.py
```

### Results

| Part | Processed data | Answer | Status |
|---|---|---:|---|
| Part 1 | 3,957 barcodes | 7934 | Accepted |
| Part 2 | 20,000 characters | 1684 | Accepted |

### Benchmarks

Median execution time across seven runs.

| Implementation | Execution time | Speedup |
|---|---:|---:|
| Original | 46.24 ms | 1.00x |
| Prefilter + list | 15.09 ms | 3.06x |
| Dictionary | 27.67 ms | 1.67x |
| Dictionary + divisor | 34.79 ms | 1.33x |

The prefilter and list-based implementation provided the
best measured performance.

Apparently, making the implementation more complicated
does not automatically make it faster.

A devastating discovery.

### Validation

| Metric | Result |
|---|---:|
| Validation cases | 87,381 |
| Mismatches | 0 |
| Benchmark runs per implementation | 7 |

All tested implementations produced consistent results.

### Development Log

| Metric | Details |
|---|---|
| Date | December 6, 2026 |
| Development time | Approximately 1 hour |
| Editor | GNU Nano |
| Dependencies | Python standard library |
| Development methodology | Productive procrastination |
| Overengineering level | High |
| Printer licensing | Questionable |
| Management competence | Under investigation |

### Theme Song

- Killing in the Name — Rage Against the Machine

### Engineering Decisions

- Investigate multiple implementations instead of stopping
  after obtaining the correct answer.
- Benchmark actual performance rather than assuming that
  additional complexity improves execution time.
- Validate optimized implementations against the original.
- Consider developing an API to bypass the printer's
  questionable licensing system.
- Question why the IT department is responsible for
  operating a barcode printer.

### Developer's Notes

Music played during development:

- Up to 21°C — Blue Archive OST

The original task was to print barcodes.

Somewhere along the way, it became an investigation into
algorithm optimization, printer licensing, and questionable
corporate infrastructure.

The developer successfully found a legitimate excuse
to procrastinate productively.

### Root Cause Analysis

| Suspected cause | Assessment |
|---|---|
| Hardware limitations | Possible |
| Software limitations | Possible |
| Printer licensing | Suspicious |
| Human Resources | Responsible |

Evidence supporting the HR conclusion: none.

Confidence in the conclusion: 100%.

### Final Assessment

The barcodes have been processed.

The algorithm has been optimized.

The printer remains questionable.

The IT department would like to know why this was
its responsibility in the first place.

*If the printer requires a subscription, build an API.*

[Original puzzle](https://adventofcode.com/2026/day/4)

</details>

<!-- DAY 04 END -->


<!-- DAY 05 START -->

## Day 05 — Rhythmic Factory ⭐⭐

> Harder, better, faster, warmer. It's a microwave, after all.

<details>
<summary>Development Report</summary>

### Overview

The Elves bought a fancy microwave.

Apparently, heating food is no longer a sufficient feature
for modern kitchen appliances.

The microwave supports arithmetic operations, digit
replacement, octal conversion, and other features that
nobody reasonably expects from kitchen equipment.

Naturally, understanding the appliance became another
responsibility of the IT department.

Finally, a problem within the developer's area of expertise:

Microwaves.

### Solution

**File:** [`microwave_runtime.py`](day05/microwave_runtime.py)

#### Part 1

Enumerate every distinct numerical value reachable from
zero using at most three button presses.

Use sets to eliminate duplicate states and calculate
the sum of all reachable values.

#### Part 2

Perform a breadth-first search using `collections.deque`
to discover every reachable display state.

The microwave supports a maximum of four digits.

Operations producing values greater than 9999 are ignored.

Previously visited states are not explored again.

The search terminates when no additional states can
be discovered.

### Usage

Place `input.txt` in the same directory as the script.

```bash
python microwave_runtime.py
```

No arguments.

No configuration.

No JSON export.

Just two print statements.

### Results

| Part | Answer | Status |
|---|---:|---|
| Part 1 | 18827 | Accepted |
| Part 2 | 40752998 | Accepted |

### Complexity

Let B represent the number of buttons and V represent
the number of reachable display states.

| Part | Time | Space |
|---|---|---|
| Part 1 | O(B³) | O(B³) |
| Part 2 | O(V × B) | O(V) |

Part 2 has a maximum of 10,000 possible display states.

### Validation

| Test | Expected | Result |
|---|---:|---:|
| Part 1 example | 4268 | 4268 |
| Part 2 example | 35332647 | 35332647 |

The first answer was initially rejected and subsequently
accepted without any identified algorithmic correction.

The solution was correct.

The developer's confidence was not.

### Development Log

| Metric | Details |
|---|---|
| Date | December 6, 2026 |
| Start | 10:26 AM |
| End | Approximately 10:52 AM |
| Development time | Approximately 26 minutes |
| Editor | GNU Nano |
| Dependencies | Python standard library |
| Sleep recovered | 9 hours |
| Previous sleep deprivation | Approximately 48 hours |
| Development methodology | Laziness-driven development |
| Overengineering level | Critically low |
| JSON export | Cancelled due to laziness |

### Theme Song

- Harder, Better, Faster, Stronger — Daft Punk

### Engineering Decisions

For once, the developer decided to solve the actual
problem instead of redesigning the entire appliance.

- No custom firmware.
- No Linux port.
- No microwave emulator.
- No CLI arguments.
- No JSON export.
- No benchmarks.
- No unnecessary dependencies.

JSON export was considered.

Unfortunately, so was the amount of effort required.

### Developer's Notes

Music played during development:

- Kaibutsu — YOASOBI
- MTC — S3RL
- Bloody Stream — Coda

The second track raised several questions.

The third was selected for relaxation purposes.

Somehow.

Unfortunately, the developer failed to find a legitimate
excuse to procrastinate productively.

The problem was solved as intended.

A disappointing day for overengineering.

Laziness-driven development: combining the useless
with the unpleasant while accidentally delivering
a working solution.

Two days without sleep apparently disable optional
engineering features.

### Fancy Microwaves for Dummies

#### Button Reference

| Button | Function |
|---|---|
| Number | Append a digit |
| `*N` | Multiply by N |
| `/N` | Perform integer division by N |
| `A->B` | Replace occurrences of digit A with B |
| `oct` | Convert to octal representation |
| `bksp` | Remove the last digit |

#### Frequently Asked Questions

**Why does a microwave support octal conversion?**

Nobody knows.

**Why is the IT department responsible for this appliance?**

Management.

**Can I use it to heat food?**

Presumably.

**Where can I get a normal microwave?**

Contact Human Resources.

**Does it support Linux?**

Outside the scope of this project.

**Will JSON export be implemented?**

No.

### Final Assessment

The microwave works.

The puzzle is complete.

The IT department remains confused.

The developer has accidentally discovered YAGNI.

Who would have thought that unnecessary features were
the reason previous challenges took so long?

A devastating day for overengineering.

*Designed by engineers. Approved by management.
Understood by nobody.*

[Original puzzle](https://adventofcode.com/2026/day/5)

</details>

<!-- DAY 05 END -->


<!-- DAY 06 START -->

## Day 06 — Obscured Airfield ⭐⭐

> The Elves call it pixie dust. Sure, gentlemen.

<details>
<summary>Development Report</summary>

### Overview

The Elves are transporting a suspicious delivery of
powder through an airport with extremely poor visibility.

They insist that the substance is pixie dust.

The developer has chosen not to investigate further.

Meanwhile, the airport's new lighting system has become
a tangled mess of wires.

The IT department has apparently expanded its operations
from microwave maintenance to airport infrastructure.

Nobody remembers approving this expansion.

### Solution

**File:** [`airfield_lighting.py`](day06/airfield_lighting.py)

#### Part 1

Represent the lighting system as an undirected graph
using an adjacency list.

Identify the four corners by finding vertices with
exactly two connections.

Perform a breadth-first search from each corner.

The central light is the unique vertex equidistant
from all four corners.

#### Part 2

Recover grid coordinates using shortest-path distances
from two adjacent corners.

For a light with distances d0 and d1 from the selected
corners, and corner separation L:

```text
x = (d0 - d1 + L) / 2
y = d0 - x
```

Evaluate all eight possible combinations of axis
permutations and reflections.

Use the provided anchor coordinates to determine the
correct orientation and translation.

Return the coordinates of the requested light.

The grid does not need to be explicitly reconstructed
as a two-dimensional matrix.

### Usage

Place `input.txt` in the same directory as the script.

```bash
python airfield_lighting.py
```

The program prints the central light ID followed by
the requested coordinates.

### Results

| Part | Status |
|---|---|
| Part 1 | Accepted |
| Part 2 | Accepted |

Total Advent of Code progress after completion: 12 stars.

### Complexity

Let V represent the number of lights, E the number of
wire connections, and A the number of coordinate anchors.

| Part | Time | Space |
|---|---|---|
| Part 1 | O(V + E) | O(V + E) |
| Part 2 | O(V + E + A) | O(V + E + A) |

The eight geometric transformations represent a
constant number of orientation checks.

Large numerical light IDs do not require a correspondingly
large array because the graph uses dictionaries and sets.

### Validation

The implementation includes checks for:

- Disconnected lighting systems.
- Incorrect numbers of corner vertices in Part 1.
- Missing or ambiguous central lights.
- Incompatible anchor coordinates.

Both puzzle answers were accepted.

No additional benchmark suite was developed.

### Development Log

| Metric | Details |
|---|---|
| Date | December 6, 2026 |
| Start | 10:53:39 AM |
| Completion recorded | 11:26:55 AM |
| Recorded development interval | 33 minutes, 16 seconds |
| Editor | GNU Nano |
| Dependencies | Python standard library |
| Development methodology | Music-driven development |
| Overengineering level | Recovering |
| Creativity | Running dangerously low |
| Internationalization | Outsourced |
| Target implementation size | Six or seven lines |
| Target achieved | Absolutely not |

### Theme Song

- Tuyo — Rodrigo Amarante

### Engineering Decisions

- Represent light connections as an undirected graph.
- Avoid allocating a massive array based on numerical IDs.
- Use breadth-first search to recover shortest-path distances.
- Recover coordinates without explicitly building a matrix.
- Resolve orientation using eight geometric transformations.
- Preserve basic input validation.
- Consider reducing the implementation to seven lines.
- Abandon that idea after reading Part 2.

The manual is parsed separately for each part.

Reusing the graph and previously calculated distances
remains a possible optimization.

Unfortunately, the developer was sleepy.

### Developer's Notes

Music played during development:

- HIGH5LANDER — Nor
- Raise the Huddle — Nor
- FEEEEVER TIME — Nor
- RE Aoharu — Nor
- KARAKURhythm — Nor
- HIGH5LANDER (Esosupa Remix)

**Post-Development Mandatory Break**

- GGF — Nor

Development and documentation were temporarily
interrupted due to an exceptionally good soundtrack.

No corrective action required.

The Elves' tangled lighting system reminded the developer
of his own headset cables.

Apparently, leaving cables unattended allows them to
spontaneously develop advanced graph topologies.

The developer initially intended to reduce the solution
to six or seven lines.

Instead, he implemented a coordinate reconstruction
system with eight geometric transformations.

SIX SEVEN.

Development was powered primarily by Blue Archive's
soundtrack.

The developer's remaining cognitive resources were
insufficient for internationalization.

The comments and error messages were therefore
translated with AI assistance.

### Airport Incident Report

| Observation | Assessment |
|---|---|
| Poor visibility | Suspicious |
| Mysterious powder delivery | Suspicious |
| Transfer of cargo to a train | Suspicious |
| Elves requesting privacy | Very suspicious |
| Tangled electrical infrastructure | Expected |
| IT department involvement | Unfortunately normal |

The official explanation is pixie dust.

Sure, gentlemen.

### Final Assessment

The airport lighting system has been analyzed.

The coordinates have been recovered.

The mysterious cargo remains uninvestigated.

The developer has finally caught up with Advent of Code.

Six days.

Twelve stars.

Approximately zero remaining creative resources.

Management considers the reduction in unnecessary
engineering an improvement.

The developer disagrees.

*Advent of Code: Narcos — North Pole Edition.*

[Original puzzle](https://adventofcode.com/2026/day/6)

</details>

<!-- DAY 06 END -->
