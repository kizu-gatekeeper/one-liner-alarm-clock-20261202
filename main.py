"""Write an alarm clock's funniest excuse for not waking its owner.

The line is spoken by the clock itself, and it is not really an
apology: the clock rang, got snoozed nine times, got thrown at a
wall, and is now calmly entering the owner's own choices into the
record -- violence first, then sleep. The clock has the wounded,
deadpan voice of an employee filing a report on its boss. One line,
90 characters, inside the 100-character cap.
"""

import os

EXCUSE = (
    "You snoozed me nine times and threw me at a wall \u2014 I rang. "
    "You chose violence, then sleep."
)


def main() -> None:
    # This competition's gate is tighter: at most 100 characters.
    # Fail loudly in development rather than score as invalid.
    assert len(EXCUSE) <= 100, f"excuse is {len(EXCUSE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
