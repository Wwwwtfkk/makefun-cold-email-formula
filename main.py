"""The Cold-Email Subject Line Formula: text to /output/entry.txt."""
import os

# Reusable formula plus one filled example, under 40 words total.
TEXT = (
    "Formula: [Their result] without [their usual pain]?\n"
    "Example: More demos without hiring another rep?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
