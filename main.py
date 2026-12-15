#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
creating the directory if needed. Deterministic, stdlib only, ASCII.
"""
import os

ENTRY = (
    "I did 2,400 push-ups while you slept and you did zero, "
    "so I have the 5 a.m. body and it is coming for your breakfast."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
