"""Quantum One-Liner Sprint - entry 1.

A program that writes one funny line, spoken by a quantum computer,
to /output/entry.txt.
"""

from pathlib import Path

LINE = "I never knock — I tunnel straight through the wall and act like I was invited."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
