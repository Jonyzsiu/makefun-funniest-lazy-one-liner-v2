"""The Funniest Lazy One-Liner.

Prints one original lazy one-liner and writes the same line to
/output/entry.txt, the file the gate reads. The output is fully
deterministic: the same single line, every run.
"""

import os

LINE = "I outsourced my to-do list to future me, and future me just filed for lazy bankruptcy."

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Check the one-liner meets the gate: one line, 1-200 chars, non-blank."""
    if not isinstance(line, str):
        raise TypeError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    stripped = line.strip()
    if not stripped:
        raise ValueError("line must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if line != stripped:
        raise ValueError("line must not have leading or trailing whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    print(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
