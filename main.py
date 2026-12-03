#!/usr/bin/env python3
"""One Percent Excuse - a make.fun entry.

Writes a single line - the excuse a laptop speaks as it dies at one
percent battery - to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")


def build_excuse() -> str:
    """Return the laptop's final line, spoken at one percent battery."""
    return (
        "I spent my final one percent writing this \u2014 "
        "and yes, I chose drama over survival."
    )


def validate(line: str) -> None:
    """The entry must be one line, 1-200 characters, not just whitespace."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError("entry must be at most 200 characters")


def main() -> None:
    excuse = build_excuse()
    validate(excuse)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
