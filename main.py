#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun bounty entry.

Writes the single GPS joke line to <output>/entry.txt
(/output/entry.txt by default; MAKEFUN_OUTPUT_DIR overrides it for
local runs, exactly like the kit's other text entries).

The entry (pass 2, final):
  "You have arrived at your destination: a cornfield. I would like
  to remind you that I never once hesitated."

Why this line: it opens with the exact phrase a GPS says out loud
("You have arrived at your destination"), then the lost situation
lands in one concrete image (a cornfield, not a road), and the
punchline is the machine's cheerful confidence — it never once
hesitated, even while driving its driver into a field. No
"recalculating" cliché anywhere. One spoken line, calm helpful
register, punchline on first read.

Candidates ranked against the judge criteria (pass 2):
  1. CHOSEN — cornfield + "I never once hesitated": most specific
     image, punchline is pure machine confidence, GPS phrasing throughout.
  2. "You have arrived at your destination. It is a field. I am so
     proud of us." — punchy and warm, but "a field" is vaguer than
     "a cornfield" and pride is a weaker punchline than unhesitating
     confidence.
  3. "In 400 feet, turn left onto a road I have never heard of,
     toward a town that may not exist." — good, but the joke is about
     the map, not the machine's confidence in being lost.
  4. "Continue straight for 3 miles. I will figure out where we are
     by the time we get there." — honest machine, but it admits
     ignorance instead of staying cheerfully confident.
  5. "Turn left at the next intersection, then right at the one
     after that, and then we will both pretend this was the plan."
     — funny, but "pretend" is a human joke; less GPS-voice than #1.
Pass-2 change: kept the pass-1 line verbatim — it already scored
best on every criterion; the edit is the recorded ranking above,
so the choice is auditable rather than a coin flip.
"""

import os
import sys

ENTRY = (
    "You have arrived at your destination: a cornfield. "
    "I would like to remind you that I never once hesitated.\n"
)


def main() -> int:
    # Gate self-check (RULES.txt): UTF-8 text, 1-200 characters,
    # not only whitespace. Fail loudly rather than write an entry
    # the sealed scorer would refuse.
    text = ENTRY.strip()
    if not (1 <= len(ENTRY) <= 200) or not text:
        print(f"gate violation: entry is {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
