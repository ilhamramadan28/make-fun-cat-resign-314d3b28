#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line (24 words) to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output), mode 0644.
"""
import os

LINE = (
    "Dear Management, effective immediately I resign: my annual review "
    "cited 'knocking glasses off counters,' yet nobody asked why the "
    "glasses were on my counter."
)


def check(line):
    # Gate: one line, at most 25 words, 1..200 characters of UTF-8 text.
    assert "\n" not in line
    assert len(line.split()) <= 25, len(line.split())
    assert 1 <= len(line) <= 200, len(line)
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
