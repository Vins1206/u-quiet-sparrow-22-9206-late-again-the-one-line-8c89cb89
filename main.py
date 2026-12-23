"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late (at most 160 characters)
to /output/entry.txt, exactly as the competition requires.
"""

import os

# Final line: the reversal (the alarm snoozes the human, not the
# other way round) is the surprise; the "7 a.m." detail makes it a
# real morning, and "respecting its boundaries" is the punchline
# a boss has definitely heard in a meeting, just never from a clock.
LINE = (
    "Sorry I'm late — my 7 a.m. alarm hit snooze on me, "
    "and I'm respecting its boundaries."
)


def main() -> None:
    """Write the excuse line to /output/entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
