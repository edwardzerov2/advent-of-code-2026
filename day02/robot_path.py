import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path


def step_cost(pos: int, nxt: int, n: int) -> int:
    return (nxt - pos - 1) % n + 1


def calc_steps(seq: str, track: str) -> int:
    pos_map = {ch: i for i, ch in enumerate(track)}
    n = len(track)
    pos = 0
    total = 0

    for ch in seq:
        if ch in pos_map:
            nxt = pos_map[ch]
            total += step_cost(pos, nxt, n)
            pos = nxt

    return total


def optimize_track(seq: str, track: str, mode: str) -> str:
    counts = Counter(ch for ch in seq if ch in track)
    reverse = mode == "max"
    return "".join(
        sorted(track, key=lambda ch: (-counts[ch] if not reverse else counts[ch], ch))
    )


def optimize_seq(seq: str, track: str, mode: str) -> str:
    n = len(track)
    pos_map = {ch: i for i, ch in enumerate(track)}
    valid = [ch for ch in seq if ch in pos_map]

    buckets: dict[int, list[str]] = defaultdict(list)
    for ch in valid:
        buckets[pos_map[ch]].append(ch)

    pos = 0
    result: list[str] = []

    for _ in range(len(valid)):
        best_idx = None
        best_key = None

        for idx, chars in buckets.items():
            if not chars:
                continue
            cost = step_cost(pos, idx, n)
            key = (cost if mode == "min" else -cost, -len(chars))
            if best_key is None or key < best_key:
                best_idx = idx
                best_key = key

        result.append(buckets[best_idx].pop())
        pos = best_idx

    return "".join(result)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--path", default="roygbv", help="Repeating track pattern")
    parser.add_argument("--input", default="input.txt", type=Path, help="Input file")

    track_group = parser.add_mutually_exclusive_group()
    track_group.add_argument("--min-track", action="store_true", help="Best track order")
    track_group.add_argument("--max-track", action="store_true", help="Worst track order")

    seq_group = parser.add_mutually_exclusive_group()
    seq_group.add_argument("--min-seq", action="store_true", help="Best sequence order")
    seq_group.add_argument("--max-seq", action="store_true", help="Worst sequence order")

    parser.add_argument("--show-seq", action="store_true", help="Display sequence")
    parser.add_argument(
        "--json",
        nargs="?",
        const="",
        default=None,
        metavar="FILE",
        help="Export result as JSON (stdout or file path)",
    )

    args = parser.parse_args()

    track = args.path.lower()
    raw_seq = args.input.read_text(encoding="utf-8").strip().lower()
    seq = "".join(ch for ch in raw_seq if ch in track)

    if args.min_track or args.max_track:
        track = optimize_track(seq, track, "min" if args.min_track else "max")

    if args.min_seq or args.max_seq:
        seq = optimize_seq(seq, track, "min" if args.min_seq else "max")

    steps = calc_steps(seq, track)

    if args.json is not None:
        payload = {"track": track, "steps": steps}
        if args.show_seq:
            payload["seq"] = seq
        serialized = json.dumps(payload, indent=2)
        if args.json:
            Path(args.json).write_text(serialized + "\n", encoding="utf-8")
        else:
            print(serialized)
        return

    if args.show_seq or any((args.min_track, args.max_track, args.min_seq, args.max_seq)):
        print(f"track: {track}")
        if args.show_seq:
            print(f"seq:   {seq}")
        print(f"steps: {steps}")
    else:
        print(steps)


if __name__ == "__main__":
    main()
