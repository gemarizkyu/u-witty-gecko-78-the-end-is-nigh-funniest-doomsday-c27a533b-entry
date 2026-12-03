"""Write one original doomsday prediction to entry.txt.

Deterministic: the same line, byte for byte, on every run.
No randomness, no network, no clock, no input files.

The joke: the predicted date (February 30) does not exist, so the
reason and the date are one idea — the calendar invented the day,
then deletes the year to hide the evidence.
"""

import os

PREDICTION = (
    "The world ends on February 30, 2027 \u2014 the calendar finally confesses "
    "it made that day up, and deletes the rest of the year to hide the evidence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
