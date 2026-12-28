#!/usr/bin/env python3
"""Nine-minute bargain, sworn on a pillow.

Writes the single judged line for the alarm-clock bounty to
``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` by default).
"""

import os
import sys
from pathlib import Path

# The whole entry: one sentence of morning negotiation. Breakfast and
# the shower are offered up as collateral, and the pillow witnesses
# the oath about a six o'clock wake-up that nobody will verify.
LINE = (
    "Give me nine minutes and I'll skip breakfast, skip the shower, "
    "and still tell work I was up at six — swear on this pillow."
)

MIN_CHARS = 1
MAX_CHARS = 160


def check_line(text):
    """Reject anything that is not exactly one in-bounds line."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not carry stray whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}"
        )
    return text


def output_dir():
    """Resolve where entry.txt belongs, creating the folder if needed."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main():
    line = check_line(LINE)
    target = output_dir() / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8") != line + "\n":
        raise OSError("read-back mismatch on entry.txt")
    print(f"wrote {len(line)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
