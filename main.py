#!/usr/bin/env python3
"""One Funny Line — make.fun entry (u-plucky-marten-98-one-funny-line-d685b47a).

Writes a single original one-liner to /output/entry.txt.
The line is fixed authored text, not generated, so every run produces
byte-identical output. A built-in check enforces the gate before writing:
UTF-8 text, a single line, 1 to 200 characters.
"""

import os

LINE = (
    "I asked my smart speaker for the meaning of life. "
    "It paused, then said, \"Sorry — I didn't catch that. "
    "Could you rephrase your existence?\""
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "line must be a single line"
    LINE.encode("utf-8")  # gate: valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
