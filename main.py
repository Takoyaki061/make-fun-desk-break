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
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars of plan + newline)")


if __name__ == "__main__":
    main()
