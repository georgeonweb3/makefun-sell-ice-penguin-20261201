"""Sell Ice to a Penguin in One Line — make.fun entry program.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (grader),
falling back to /output/entry.txt. Placeholder until the winning
line is relayed from the blind rework tournament.
"""

import os

ENTRY_LINE = "She's rejected three lumpy pebbles at Cape Royds and guy four's coming — this round one's ice. She says yes in ten seconds. It melts. You're already married."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_LINE
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
