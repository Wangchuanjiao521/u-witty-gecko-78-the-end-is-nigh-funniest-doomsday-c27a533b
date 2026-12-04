from pathlib import Path

ENTRY = "The world ends on 31 December 2026, when every New Year's resolution expires at once and takes the calendar with it."


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
