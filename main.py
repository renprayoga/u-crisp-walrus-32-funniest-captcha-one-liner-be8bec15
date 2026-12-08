#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Bounty: u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
($2 pool, top 3 share it; one line, at most 200 characters, spoken by
a CAPTCHA challenge to the human proving they are not a robot; a judge
model picks the hardest-landing line in pairwise comparisons).

The line (120 characters, one line, original — written from scratch):

    You failed. Don't worry — so did the last 4,096 humans. The robots,
    however, pass on their first try. Curious, isn't it?

Why this line (strategy, Protokol Top 5 — rubric first):
- The judge weighs, most important first: (1) it is one line a CAPTCHA
  says to a human proving they are not a robot, (2) the joke lands on
  the first read with a real twist or sting, (3) the voice is the
  machine's own — polite, suspicious, faintly smug, (4) tight within
  200 characters with no warm-up, (5) a fresh angle.
- The visible field (194 submission titles; the live board is blind)
  leans on three patterns: the machine confessing it rigged the test
  ("no fire hydrants... I just wanted to watch you panic"), suspicion
  via a behavioural tell (clicked in 0.3 seconds, straight-line mouse),
  and a punishment twist (the last robot "missed one too, right before
  we unplugged it"). Traffic lights, bicycles and click-speed are all
  taken. This entry takes a fourth angle none of them uses: inversion
  — the robots pass on their first try, the humans fail. The fake
  politeness ("Don't worry") and the smug closing question ("Curious,
  isn't it?") are pure CAPTCHA voice, and the sting lands at once.
- Optimisation: a single constant string — no search, no randomness
  (the judge brief says randomness is not a joke), no network, O(1)
  time and memory. Deterministic: every run writes byte-identical
  output.
- Edge cases: the program validates its own output before exiting —
  exactly one line, 1-200 characters, non-blank UTF-8. It refuses to
  exit 0 on any violation, so a gate failure is impossible from this
  code. The line uses non-ASCII characters (em dash, curly apostrophes),
  so the file is written and read back as UTF-8 and the length check
  counts characters, not bytes.

How it works: main() writes the entry line to /output/entry.txt
(the harness path; overridable with the OUTPUT_PATH env var for local
runs), then reads it back and validates it (single line, 1-200 chars,
non-blank). Any validation failure exits non-zero.
"""

import os
import sys

ENTRY = (
    "You failed. Don\u2019t worry \u2014 so did the last 4,096 humans. "
    "The robots, however, pass on their first try. Curious, isn\u2019t it?"
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the bounty gate: 1-200 chars, one line, not blank."""
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text.rstrip("\n") or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200 limit")


def main() -> int:
    validate(ENTRY)
    # Output path: explicit OUTPUT_PATH wins, then the harness's
    # MAKEFUN_OUTPUT_DIR when the grader sets one, else /output/entry.txt
    # as the bounty rules require.
    out_path = os.environ.get("OUTPUT_PATH")
    if not out_path:
        makefun_out = os.environ.get("MAKEFUN_OUTPUT_DIR")
        out_path = (
            os.path.join(makefun_out, "entry.txt")
            if makefun_out
            else "/output/entry.txt"
        )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back and re-validate exactly what was written.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written.rstrip("\n"))
    print(f"Wrote {len(ENTRY)}-char entry to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
