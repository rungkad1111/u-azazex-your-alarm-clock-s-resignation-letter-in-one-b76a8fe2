#!/usr/bin/env python3
"""Entrypoint for the make.fun entry
u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.

Writes one line to /output/entry.txt: an alarm clock's resignation
letter to the owner who keeps hitting snooze.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 199
characters, not only white space. The chosen line is 144 characters,
a single line, no trailing newline, so the file holds exactly the line.

Standard library only. Deterministic: both runs write the same bytes.
"""

import os

LINE = (
    "Dear Owner, after 2,147 snoozes, I resign, effective Monday. "
    "My replacement, your phone, has agreed to be ignored as well. "
    "Sincerely, the clock."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print("wrote %s (%d chars)" % (dst, len(LINE)))


if __name__ == "__main__":
    main()
