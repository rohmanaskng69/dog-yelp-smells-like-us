#!/usr/bin/env python3
"""One star, five words of context: the blanket got washed.

This entry writes a dog's Yelp review of its owner to entry.txt.
The verdict is simple -- three years of carefully accumulated smells
went through one wash cycle, so the dog has relocated to the laundry
basket, the last spot in the house that still smells like the two
of them. Deterministic output, no network, no secrets.
"""

import os

LINE = (
    "★☆☆☆☆ He washed my blanket and deleted three years of smells in one cycle. "
    "I live in his laundry basket now — the only place that still smells like us."
)


def check_gate(line: str) -> None:
    """Gate: UTF-8 text of 1-199 characters, one line, with a star rating."""
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, gate is 1-199"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert "★" in line, "entry must carry its star rating"


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    # Read back so a truncated or re-encoded write fails here, not at grading.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt is not byte-identical to LINE"
    check_gate(written)


if __name__ == "__main__":
    main()
