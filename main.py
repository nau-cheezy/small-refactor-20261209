#!/usr/bin/env python3
"""Small refactor, 214 files, one line — print the one-line entry.

The entry is a single line: a one-sentence commit message for a small
refactor that touched 214 files. It is read from entry.txt, so what
prints is exactly what was submitted, and the same line is written to
/output/entry.txt for the grader. The program takes no input and makes
no network calls, so two runs always print the same line.
"""
import os
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    entry = ENTRY_FILE.read_text(encoding="utf-8").strip()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    # The grader reads /output as another user: the file must be
    # world-readable (mode 0644) by the time the program exits.
    os.chmod(out_path, 0o644)
    print(entry)


if __name__ == "__main__":
    main()
