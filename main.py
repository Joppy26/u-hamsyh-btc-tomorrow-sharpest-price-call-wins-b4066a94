#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single deterministic BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt. The call is hard-coded: no network, no randomness, no
clock reads, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "Tomorrow BTC breaks $48,800 and runs to $50,000 as the Fed's expected "
    "25bp hike lands fully priced in at 2pm ET, clearing the week's big "
    "uncertainty and letting dip buyers extend the bounce off Saturday's "
    "$40,864 low. "
    "The call is dead if BTC trades below $45,800."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
