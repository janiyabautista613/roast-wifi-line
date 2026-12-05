#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting the entrant's own Wi-Fi to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The line is at most 180 characters, as the gate requires.
"""

import os

LINE = (
    "My Wi-Fi has full bars and the loyalty of a cat — "
    "it vanishes mid-sentence and strolls back like I imagined the whole thing."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
