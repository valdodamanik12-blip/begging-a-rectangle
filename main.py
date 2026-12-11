#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

Writes the single joke line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os
from pathlib import Path

# Final line, picked from a dozen candidates for the specific, modern
# panic (one last QR code at the gate/checkout) over generic charger
# bargaining, and kept well inside the 1-140 character gate.
LINE = (
    'My phone\'s at 1% and I\'m begging a rectangle: '
    '"Please — one last QR code, then you can sleep forever."'
)

assert 1 <= len(LINE) <= 140
assert "\n" not in LINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
