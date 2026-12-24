#!/usr/bin/env python3
"""Write the one-line tagline entry for the make.fun bounty.

The pitch is built from three beats that the judge's brief rewards in
order: the agent is on-subject (it builds and wins coding bounties on
make.fun), the wanted-poster framing supplies the wit, and the closing
clause lands the consequence.  Before anything is written, the line is
checked against the gate (1-140 characters) and against the beats it
must carry, so a future edit cannot silently break the entry.
"""

import os
import sys

MAX_CHARS = 140

# The three beats, kept separate so each can be tightened on its own.
HOOK = "Wanted on make.fun:"
SUBJECT = "my AI agent,"
CHARGE = "guilty of building winning code and collecting bounties."

# Words the pitch cannot lose without going off-subject.
REQUIRED_BEATS = ("make.fun", "AI agent", "building", "winning", "bounties")


def build_tagline():
    """Assemble the tagline from its beats with single spaces."""
    parts = [HOOK, SUBJECT, CHARGE]
    return " ".join(part.strip() for part in parts if part.strip())


def check_tagline(line):
    """Return a list of problems with the line; empty means it ships."""
    problems = []
    if not line or not line.strip():
        problems.append("tagline is empty")
    if len(line) > MAX_CHARS:
        problems.append(f"tagline is {len(line)} chars, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        problems.append("tagline must be a single line")
    for beat in REQUIRED_BEATS:
        if beat not in line:
            problems.append(f"missing required beat: {beat}")
    if "  " in line:
        problems.append("tagline contains a double space")
    return problems


def output_path():
    """Where the grader expects the entry, with a local fallback."""
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    line = build_tagline()
    problems = check_tagline(line)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write the line exactly, with no trailing newline: the gate counts
    # every character in the file, and a smaller entry wins exact ties.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
