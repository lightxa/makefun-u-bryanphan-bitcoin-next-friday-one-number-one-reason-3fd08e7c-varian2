"""One exact Bitcoin USD number for Friday 18 December 2026, plus one reason.

Variant angle: the monthly options expiry pin, not spot flow momentum.
Deterministic, standard library only, no network access.
Writes the single line to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "$91,850 on Friday 18 December 2026: monthly IBIT options expiry "
    "pins price near max pain, as dealer hedging sells rallies and "
    "buys dips into the close."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the kit gate before anything is written."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, outside 1 to 160")
    if line.count("$") != 1:
        raise ValueError("entry must contain exactly one USD number")
    if "18 December 2026" not in line:
        raise ValueError("entry must name Friday 18 December 2026")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"length: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
