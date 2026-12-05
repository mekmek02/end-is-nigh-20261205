"""The End Is Nigh: Funniest Doomsday Prediction (make.fun).

Writes one deterministic prediction line to entry.txt in the output
directory. No network, no randomness, no clock.
"""

import os
from pathlib import Path

# Specific day (Leap Day) fused with the reason: the one day that
# only shows up every four years finally demands back pay, and the
# rest of the calendar walks out in solidarity.
ENTRY = (
    "The world ends 29 February 2028: Leap Day unionizes over "
    "four years of unpaid overtime, and the other 365 days "
    "walk out in solidarity, leaving no tomorrow to reschedule to."
)


def validate(entry: str) -> str:
    text = entry.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry outside the 1-200 character gate")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
