import json
import math
import sys
from collections import Counter


def find_axis_squares(grid: list[str]) -> list[tuple[float, int]]:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    point_set = {(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "#"}
    ranking: Counter[float] = Counter()

    for r, c in point_set:
        max_d = min(rows - 1 - r, cols - 1 - c)
        for d in range(1, max_d + 1):
            if (r, c + d) in point_set and (r + d, c) in point_set and (r + d, c + d) in point_set:
                ranking[float(d)] += 1

    return sorted(ranking.items(), key=lambda item: item[0], reverse=True)


def find_all_squares(grid: list[str]) -> list[tuple[float, int]]:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    points = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "#"]
    point_set = set(points)

    seen: set[frozenset[tuple[int, int]]] = set()
    ranking: Counter[float] = Counter()

    n = len(points)
    for i in range(n):
        r1, c1 = points[i]
        for j in range(n):
            if i == j:
                continue
            r2, c2 = points[j]
            dr, dc = r2 - r1, c2 - c1

            for sign in (-1, 1):
                pr, pc = -sign * dc, sign * dr
                p3 = (r1 + pr, c1 + pc)
                p4 = (r2 + pr, c2 + pc)
                if p3 in point_set and p4 in point_set:
                    corners = frozenset([(r1, c1), (r2, c2), p3, p4])
                    if len(corners) == 4 and corners not in seen:
                        seen.add(corners)
                        side = round(math.hypot(dr, dc), 4)
                        ranking[side] += 1

    return sorted(ranking.items(), key=lambda item: item[0], reverse=True)


def parse_min_side(args: list[str]) -> float:
    for i, arg in enumerate(args):
        if arg.startswith("--min="):
            return float(arg.split("=", 1)[1])
        if arg == "--min" and i + 1 < len(args):
            return float(args[i + 1])
    return 0.0


def display_results(
    results: list[tuple[float, int]],
    show_ranking: bool = False,
    as_json: bool = False,
    include_all: bool = False,
    min_side: float = 0.0,
):
    total = sum(count for _, count in results)

    if as_json:
        payload = {
            "mode": "all" if include_all else "axis",
            "min_side": min_side,
            "total": total,
            "ranking": [{"side": side, "count": count} for side, count in results],
        }
        print(json.dumps(payload, indent=2))
        return

    if not show_ranking:
        print(f"Total squares: {total}")
        return

    print(f"{'Side':<10} | {'Count':<8}")
    print("-" * 21)
    for side, count in results:
        label = f"{side:g}x{side:g}"
        print(f"{label:<10} | {count:<8}")
    print("-" * 21)
    print(f"{'Total':<10} | {total:<8}")


if __name__ == "__main__":
    with open("input.txt", "r", encoding="utf-8") as f:
        grid = [line.strip() for line in f if line.strip()]

    args = sys.argv[1:]
    include_all = "--all" in args
    show_ranking = "--ranking" in args
    as_json = "--json" in args
    min_side = parse_min_side(args)

    results = find_all_squares(grid) if include_all else find_axis_squares(grid)
    if min_side > 0:
        results = [(side, count) for side, count in results if side >= min_side]

    display_results(
        results,
        show_ranking=show_ranking,
        as_json=as_json,
        include_all=include_all,
        min_side=min_side,
    )
