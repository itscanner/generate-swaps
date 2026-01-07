import argparse
import csv
import itertools
from collections import OrderedDict
from pathlib import Path


def load_elements(path: Path) -> list[str]:
    raw_lines = path.read_text().splitlines()
    cleaned = [line.strip() for line in raw_lines if line.strip()]
    # Preserve order while dropping duplicates.
    unique = list(OrderedDict.fromkeys(cleaned))
    return unique


def format_elements(elements: list[str]) -> str:
    return ", ".join(elements)


def write_combinations(elements: list[str], size: int, output_path: Path) -> None:
    combos = list(itertools.combinations(elements, size))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        header = ["combination_index"]
        header.extend([f"leg_{index}" for index in range(1, size + 1)])
        header.extend(["added", "removed"])
        writer.writerow(header)

        previous_set: set[str] = set()
        previous_combo: list[str] = []
        for index, combo in enumerate(combos, start=1):
            current_set = set(combo)
            if index == 1:
                added_value = "--"
                removed_value = "--"
            else:
                added = [item for item in combo if item in current_set - previous_set]
                removed = [item for item in previous_combo if item not in current_set]
                added_value = format_elements(list(added))
                removed_value = format_elements(list(removed))

            row = [index]
            row.extend(list(combo))
            row.extend([added_value, removed_value])
            writer.writerow(row)
            previous_set = current_set
            previous_combo = list(combo)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate combinations with added/removed elements."
    )
    parser.add_argument(
        "--input",
        default=Path("lines.txt"),
        type=Path,
        help="Path to the input .txt file (one element per line).",
    )
    parser.add_argument(
        "--size",
        required=True,
        type=int,
        help="Number of elements per combination.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Path to the output .csv file (defaults to [num_elements]_pick_[combo_size].csv).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    elements = load_elements(args.input)
    if not elements:
        raise SystemExit("No valid elements found in the input file.")
    if args.size <= 0:
        raise SystemExit("Size must be a positive integer.")
    if args.size > len(elements):
        raise SystemExit("Size cannot exceed the number of unique elements.")

    output_path = args.output
    if output_path is None:
        output_path = Path(f"{len(elements)}_pick_{args.size}.csv")

    write_combinations(elements, args.size, output_path)


if __name__ == "__main__":
    main()
