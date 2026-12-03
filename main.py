#!/usr/bin/env python3
"""The One Percent Excuse.

Writes the laptop's last line -- its excuse for dying at one percent
battery -- to entry.txt. Stdlib only, deterministic: the same bytes on
every run.
"""

import os

LINE = "Plot twist: I've been at one percent since Tuesday \u2014 I just stayed to watch you panic."

# The gate: /output/entry.txt must be UTF-8, 1-200 characters, not only
# whitespace. Refuse to write anything that would fail it.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "excuse fails the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
