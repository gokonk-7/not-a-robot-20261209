#!/usr/bin/env python3
"""Funniest 'I'm Not a Robot' Proof Wins — make.fun entry.

Assembles the proof line from its clauses and writes it to
/output/entry.txt. Deterministic, stdlib only, no network, no secrets.

The line: one sentence, 19 words, 93 chars — a concrete human habit
(arguing with a GPS out loud, then blaming the robot voice anyway).
"""

import os
import sys

# --- Clauses ---------------------------------------------------------------
# Each clause is a fragment of the proof; the builder joins them into
# exactly one sentence. The wording is fixed by the entry, the logic is
# in how the pieces are combined and validated.

SUBJECT = "I"
ACTION = "argued with my GPS out loud"
CONSEQUENCE = "took the wrong turn anyway"
PUNCHLINE = "blamed the robot voice for it"


def join_clauses(*clauses: str) -> str:
    """Join clauses with commas, capitalise the first word, end with one period."""
    body = ", ".join(clauses)
    sentence = body[0].upper() + body[1:] + "."
    return sentence


def build_proof() -> str:
    """Assemble the proof line from its parts."""
    opening = f"{SUBJECT} {ACTION}"
    return join_clauses(opening, CONSEQUENCE, "and " + PUNCHLINE)


def validate(line: str) -> None:
    """Enforce the bounty gate: one sentence, 1-250 chars, max 25 words."""
    if not (1 <= len(line.encode("utf-8")) <= 250):
        raise ValueError(f"char count {len(line)} outside 1-250")
    words = line.split()
    if len(words) > 25:
        raise ValueError(f"word count {len(words)} exceeds 25")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("must be exactly one sentence ending in a period")


def main() -> int:
    line = build_proof()
    validate(line)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
