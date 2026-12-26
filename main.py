#!/usr/bin/env python3
"""Battery at 12 Percent: the funniest one-line excuse."""
import os

LINE = (
    "You ignored 20%, opened 47 tabs at max brightness, then used me "
    "as a flashlight — 12% isn't dying, it's resigning."
)
MAX_CHARS = 140


def validate(line: str) -> str:
    """Enforce the bounty format: one single line, at most 140 characters."""
    line = line.strip()
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def write_entry(line: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main():
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
