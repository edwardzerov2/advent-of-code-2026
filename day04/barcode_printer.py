#!/usr/bin/env python3

import argparse
from pathlib import Path


def minimum_instructions(barcode: str) -> int:
    known = [(index, color) for index, color in enumerate(barcode) if color != "?"]

    for size in range(1, len(barcode) + 1):
        pattern = [None] * size

        for index, color in known:
            position = index % size
            previous = pattern[position]
            if previous is not None and previous != color:
                break

            pattern[position] = color
        else:
            return size

    return len(barcode)


def solve(barcodes: list[str]) -> int:
    return sum(minimum_instructions(barcode) for barcode in barcodes)


def main():
    parser = argparse.ArgumentParser(
        description="Day 04 - Perilous Pier: Barcode Printer"
    )

    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path("input.txt"),
        help="Path to the barcode input file",
    )

    args = parser.parse_args()

    barcodes = [
        line.strip()
        for line in args.input.read_text().splitlines()
        if line.strip()
    ]

    print(f"Barcodes: {len(barcodes)}")
    print(f"Total instructions: {solve(barcodes)}")


if __name__ == "__main__":
    main()
