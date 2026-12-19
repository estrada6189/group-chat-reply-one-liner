#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument — make.fun entry.

Writes one deadpan reply (25 words or fewer) to entry.txt.
"""

import os
from pathlib import Path

LINE = "This argument is paused until someone admits eating the last two deviled eggs Mom counted, Thanksgiving 2019, 9:47 p.m. I have the photo."


def main() -> None:
    assert LINE.strip(), "LINE must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 280, f"LINE must be 1-280 chars, got {len(LINE)}"
    assert len(LINE.split()) <= 25, f"LINE must be <=25 words, got {len(LINE.split())}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
