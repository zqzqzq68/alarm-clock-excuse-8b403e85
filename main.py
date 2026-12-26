"""Your Alarm Clock Writes Your Excuse Note.

A tiny deterministic program: it writes the alarm clock's own excuse
note, one funny line in the clock's voice, to /output/entry.txt (the
harness artifact) and echoes it to stdout. The clock rang on time,
got slapped quiet, accepted the five-more-minutes treaty, and then
committed the real offence: it slept in too.
"""

import os

NOTE = (
    "Please excuse him — I rang at 7:00, he slapped me quiet and "
    "begged for five more minutes, so I signed the treaty, rolled "
    "over, and slept in too."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(NOTE + "\n")
    except OSError:
        # Outside the harness sandbox /output may not be writable;
        # fall back to a local output folder so the run still works.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
