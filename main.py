#!/usr/bin/env python3
"""Funniest excuse for missing a meeting - one-liner entry."""
import os
from pathlib import Path

LINE = "Sorry, my out-of-office replied at 9:02, got thanked twice, and now outranks me."


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir)
    yield Path("/output")
    yield Path("./output")


def validate(line):
    """Guard the contest constraints before writing anything."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > 150:
        raise ValueError(f"entry is {len(line)} chars, limit is 150")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main():
    validate(LINE)
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            print(LINE)
            print(f"wrote {target} ({len(LINE)} chars)")
            return
        except Exception as exc:
            print(f"skip {directory}: {exc}")
            continue
    # Last resort: current directory
    Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
