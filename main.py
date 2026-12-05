"""The End Is Nigh: Funniest Doomsday Prediction (make.fun).

Writes one deterministic prediction line to entry.txt in the output
directory. No network, no randomness, no clock.
"""

import os
from pathlib import Path

# Specific day (Leap Day) fused with the reason: the one day that
# only shows up every four years finally demands back pay, the rest
# of the calendar walks out, and tomorrow itself calls in sick.
ENTRY = (
    "The world ends 29 February 2028: Leap Day demands four years "
    "of back pay, the other 365 days walk out in solidarity, and "
    "tomorrow calls in sick forever."
)


def validate(entry: str) -> str:
    text = entry.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry outside the 1-200 character gate")
    if any(char in text for char in "\n\r\t\v\f"):
        raise ValueError("entry must be one line")
    if " ".join(text.split()) != text:
        raise ValueError("entry must use single spaces, no padding")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with terminal punctuation")
    return text


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
