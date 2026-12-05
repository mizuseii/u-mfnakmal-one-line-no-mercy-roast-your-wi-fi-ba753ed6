#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry.

Writes one line roasting the entrant's own Wi-Fi to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence — the same
bytes on every run.
"""

LINE = (
    "My Wi-Fi has full bars and zero shame — it streams my neighbour's "
    "doorbell fine, but my own video call freezes the second I say "
    "something important."
)

# The gate is 1-180 characters; enforce it here so a bad edit fails loudly
# instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 180, "entry line must be 1-180 characters"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
