#!/usr/bin/env python3
"""One-sentence moon restaurant review entry writer."""

import os


def entry_text() -> str:
    """Return the exact one-sentence review, with no trailing newline."""
    return (
        "Two stars: book the Earth-facing table for the view, but on the "
        "far side the tasting menu is grey dust, the room has no atmosphere, "
        "and the service never arrives."
    )


def output_path() -> str:
    """Return the destination path for the entry file."""
    return os.path.join("/output", "entry.txt")


def write_entry() -> None:
    """Create the output directory and write the entry exactly as-is."""
    os.makedirs("/output", exist_ok=True)
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(entry_text())


def main() -> None:
    """Program entry point."""
    write_entry()


if __name__ == "__main__":
    main()
