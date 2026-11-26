#!/usr/bin/env python3
"""The Worst Pizza Topping - writes one funny line to $OUTPUT_DIR/entry.txt.

The line is a sales pitch for a parking-ticket pizza: free cheese, a $45
fine with the first bite, and a meter that never stops running. Concrete
scene, three-beat escalation, punch lands at the end. The dollar figure
makes the fine specific instead of abstract.

Gate self-check (mirrors the sealed scorer): UTF-8 text, 1-200 characters,
a single line, not only whitespace, no trailing newline.
"""

import os
import sys

LINE = "Try our parking-ticket pizza: free cheese, a $45 fine with your first bite, and a meter that never stops running."


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"line is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("written entry.txt does not match LINE exactly", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
