"""Sell Ice to a Penguin in One Line — make.fun entry program.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (grader),
falling back to /output/entry.txt. Round-3 tournament-qualified line
("Bite the Decoy"): leopard-seal decoy angle, supersedes the round-2
ring entry in the final round.
"""

import os

ENTRY_LINE = "Leopard seals take the first penguin off the edge at dawn — slide this ice penguin in first and let the seal bite the decoy."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_LINE
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    # Anchor guards: the pitch's load-bearing beats (the predator, the
    # ice product, the decoy payoff) must survive any future edit.
    assert "Leopard seals" in text, "entry lost its predator anchor"
    assert "ice penguin" in text, "entry lost its ice-product anchor"
    assert "bite the decoy" in text, "entry lost its closing anchor"
    path = os.path.join(out_dir, "entry.txt")
    # Write to a temp file in the same directory, then atomically rename
    # over entry.txt, so the grader can never observe a half-written file.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)

    # Read-back verification: confirm what landed on disk is exactly the
    # entry line and still passes the 1-199 / single-line gate. Catches
    # silent truncation, encoding drift, or a partial flush before the
    # grader ever sees the file.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY_LINE, "read-back mismatch: file content differs from ENTRY_LINE"
    assert 1 <= len(written) <= 199, "written entry must be 1-199 characters"
    assert "\n" not in written, "written entry must be a single line"


if __name__ == "__main__":
    main()
