"""CLI to report duplicate files under a directory."""

import argparse
from pathlib import Path
from src.dedup import find_duplicates


def main() -> None:
    parser = argparse.ArgumentParser(description="Find duplicate files by SHA-256")
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    groups = find_duplicates(args.directory)
    if not groups:
        print("No duplicates found.")
        return
    for idx, group in enumerate(groups, 1):
        print(f"Group {idx}:")
        for p in group:
            print(f"  {p}")


if __name__ == "__main__":
    main()
