"""Deterministic one line entry writer."""

from pathlib import Path


def assemble_entry():
    price = "$91,850"
    timing = "on Friday 18 December 2026:"
    reason = (
        "monthly IBIT options expiry pins price near max pain, "
        "as dealer hedging sells rallies and buys dips into the close."
    )
    return " ".join((price, timing, reason))


def validate_gate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text.count("$") != 1:
        raise ValueError("entry must contain exactly one dollar sign")
    return text


def main():
    entry = validate_gate(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
