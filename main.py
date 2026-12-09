"""Describe your cat in one line: write the line to /output/entry.txt."""

from pathlib import Path

LINE = "Every night at 4 a.m. my cat patrols the hallway like a tiny landlord, then climbs onto my chest to collect the rent in purrs."


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
