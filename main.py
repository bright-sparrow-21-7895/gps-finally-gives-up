"""Where the GPS Finally Gives Up entry for make.fun.

Writes one single line in a navigation device's own voice,
the thing it says out loud at the moment it stops trying
to place you, to /output/entry.txt.
The text is UTF-8 with no trailing newline.
Run with: python3 main.py
"""

import os

ENTRY = "Per my last instruction, the turn was left. I am forwarding the rest of your journey to the passenger. Goodbye."
# The device quits like a passive-aggressive colleague: it cites its own
# last instruction, hands the trip to the passenger, and signs off.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
