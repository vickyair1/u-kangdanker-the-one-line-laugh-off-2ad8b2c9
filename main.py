#!/usr/bin/env python3
"""The One-Line Laugh-Off — entry program (v2 push).

Writes one funny line, 1-200 characters, to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "My smartwatch tracked my sleep last night and this morning "
    "it asked if I wanted to report a missing person."
)


def validate(line: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 200 characters, not only white space.
    data = line.encode("utf-8")
    assert data.decode("utf-8") == line
    assert 1 <= len(line) <= 200, f"char count {len(line)} outside 1..200"
    assert line.strip(), "line is only white space"
    # Brief: one line, read in a breath, whole on its own.
    assert "\n" not in line and "\r" not in line
    assert line == line.strip(), "edge padding present"
    terminators = sum(line.count(c) for c in ".!?")
    assert terminators == 1 and line.endswith("."), "must be exactly one sentence"
    # The twist must land on the final words: the sleeper as missing person.
    assert line.endswith("missing person."), "punch must close the line"
    return data


def main() -> None:
    data = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
