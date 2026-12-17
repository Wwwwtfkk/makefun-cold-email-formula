"""Cold-email subject formula: the result, minus the usual pain."""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Their result] without [their usual pain]?\n"
    "Example: More demos without hiring another rep?"
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
