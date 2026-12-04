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
    "unpaid overtime and all 365 other days walk out with it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry outside the 200-character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
