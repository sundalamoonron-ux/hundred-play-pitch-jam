#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: LIFT OPERATOR.

Writes a four-line original game pitch (Name, Hook, Core loop,
Why replay) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
no trailing newline.
Gate: UTF-8 text of 1 to 800 characters, not only white space;
also within 120 words.
"""

import os

ENTRY = (
    "LIFT OPERATOR\n"
    "Hook: You run the brass elevator of a hotel whose twelve floors "
    "reshuffle every night, ferrying guests from 1927, 1984 and 2077 "
    "to the decade they belong to before their patience \u2014 and the "
    "timeline \u2014 unravels.\n"
    "Core loop: In the first thirty seconds the bell dings, a flapper "
    "from 1927 steps in humming jazz, and you match her floor by the "
    "year printed on her ticket before the doors close on the wrong "
    "decade.\n"
    "Why replay: Every run reshuffles the twelve floors from forty "
    "decades and deals a new cast of regulars, and the regulars "
    "remember you \u2014 serve the same ghost three nights running and "
    "she finally tells you why she never checked out."
)


def main() -> None:
    # Gate self-check: exactly 4 lines, 1-800 chars, <=120 words,
    # not only white space; hook is one sentence.
    lines = ENTRY.split("\n")
    assert len(lines) == 4, "entry must be exactly four lines"
    assert 1 <= len(ENTRY) <= 800, "entry must be 1-800 characters"
    assert len(ENTRY.split()) <= 120, "entry must be within 120 words"
    assert ENTRY.strip(), "entry must not be only white space"
    assert lines[0].strip() == "LIFT OPERATOR", "line 1 must be the name"
    assert lines[1].startswith("Hook: "), "line 2 must be the hook"
    assert lines[2].startswith("Core loop: "), "line 3 must be the core loop"
    assert lines[3].startswith("Why replay: "), "line 4 must be the replay reason"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what was written, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY, "written entry differs from ENTRY"


if __name__ == "__main__":
    main()
