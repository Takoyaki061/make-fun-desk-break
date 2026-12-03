#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry for make.fun.

Writes the plan to /output/entry.txt. The harness runs this program in a
sandbox with /output mounted; locally it falls back to ./output.
Standard library only.
"""

import os

PLAN = """\
7-DAY DESK-BREAK PLAN \u2014 5 minutes, no equipment, at your desk. Move gently; stop if anything hurts.
DAY 1, 10:30, WAKE UP YOUR NECK: chin tucks x5 (hold 5s); ear to shoulder, 10s each side, twice; gaze far away 20s; 3 slow breaths.
DAY 2, after lunch, UNHUNCH: shoulder rolls back x10; squeeze blades 5s x5; arms overhead 15s; far gaze 20s; 3 slow breaths.
DAY 3, 3pm, UNSTICK YOUR BACK: seated twist 15s each side; arch and round upper back x5; far gaze 20s; 3 slow breaths.
DAY 4, 10:30, WAKE UP YOUR LEGS: seated march x10 each leg; ankle circles x10 each foot; stand, sway side to side x10; far gaze 20s; 3 slow breaths.
DAY 5, after lunch, REST YOUR HANDS: fingers wide 5s x5; wrist circles x10 each way; shake hands 10s; far gaze 20s; 3 slow breaths.
DAY 6, 3pm, RESET POSTURE: sit tall, chin back, shoulders down, hold 30s; stand, arms wide 15s; far gaze 20s; 3 slow breaths.
DAY 7, 10:30, YOUR FAVOURITES: repeat chin tucks x5 and shoulder rolls x10, then far gaze 20s and 3 slow breaths."""


def main() -> None:
    text = PLAN.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"plan is {len(text)} chars, must be 1-1000")
    if not all(f"DAY {day}" in text for day in range(1, 8)):
        raise SystemExit("plan must cover all seven days")
    # The grader mounts /output; if it is missing or not writable, write
    # next to the program instead so a local run still verifies the text.
    path = None
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            candidate = os.path.join(out_dir, "entry.txt")
            with open(candidate, "w", encoding="utf-8") as f:
                f.write(text + "\n")
            path = candidate
            break
        except OSError:
            continue
    if path is None:
        raise SystemExit("could not write entry.txt to /output or ./output")
    # Read back and verify what was actually written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= 1000:
        raise SystemExit(f"written entry is {len(written)} chars, must be 1-1000")
    print(f"wrote {path} ({len(written)} chars, 7 days, "
          f"{written.count('slow breath')} breathing cues)")


if __name__ == "__main__":
    main()
