#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes exactly one sentence to /output/entry.txt (or ./output/entry.txt
when /output is not writable): an exact SOL/USD price call for tomorrow,
Dec 11, 2026, plus the single catalyst behind it.

Stdlib only, no network, fully deterministic.
"""

import os
import sys

SENTENCE = (
    "Tomorrow SOL squeezes to $68 as the perp shorts who piled in during "
    "the week's 16% slide buy back to cover, forcing price through $65."
)


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".write_test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory found")


def validate(sentence: str) -> None:
    """Enforce the competition gate before writing anything.

    One sentence, 1-160 UTF-8 chars, with an exact $ price call.
    Raises ValueError on violation so the program fails loudly
    instead of writing an entry the grader would reject.
    """
    n = len(sentence.encode("utf-8"))
    if not 1 <= n <= 160:
        raise ValueError(f"sentence is {n} UTF-8 chars, must be 1-160")
    if sentence.strip().count(".") != 1 or not sentence.strip().endswith("."):
        raise ValueError("sentence must be exactly one sentence ending in '.'")
    if "$" not in sentence:
        raise ValueError("sentence must contain an exact $ price call")


def main() -> int:
    validate(SENTENCE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
