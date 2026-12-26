#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM — make.fun entry.

Writes one mug-voiced text message (<=160 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline.
"""

import os

LINE = (
    "per my last text (noon, also empty): it's 3pm. refill me. "
    "the kettle's 12 steps away. i counted. i have nothing else to do. i'm a cup."
)


def validate(line: str) -> str:
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single text message"
    assert len(line) <= 160, f"entry is {len(line)} chars, limit is 160"
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
