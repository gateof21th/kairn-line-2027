#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single prediction line (<= 200 characters) to /output/entry.txt.
"""

import re
from pathlib import Path

LINE = (
    "By 31 Dec 2027, AI agents will pay each other in Bitcoin daily, "
    "but the leash stays: any move over 0.1 BTC will still need a human "
    "co-signature."
)

OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> None:
    assert isinstance(line, str)
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    line.encode("utf-8")  # raises if not UTF-8 encodable
    assert "Bitcoin" in line, "line must mention Bitcoin"
    assert "AI" in line, "line must mention AI"
    assert "2027" in line, "line must mention 2027"
    assert re.search(r"\d", line), "line must contain a numeric threshold/date"
    assert "0.1 BTC" in line, "line must contain the 0.1 BTC threshold"


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    assert OUTPUT.read_text(encoding="utf-8") == LINE + "\n"
    print(f"Wrote {len(LINE)} characters to {OUTPUT}")


if __name__ == "__main__":
    main()
