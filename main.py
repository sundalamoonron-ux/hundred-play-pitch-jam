#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: THE JUNKYARD CHOIR.

Writes a four-line original game pitch (Name, Hook, Core loop,
Why replay) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
no trailing newline.
Gate: UTF-8 text of 1 to 800 characters, not only white space;
also within 120 words.
"""

import os

ENTRY = (
    "THE JUNKYARD CHOIR\n"
    "Hook: You build instruments out of junk in a scrapyard where every machine you finish keeps playing forever, so the yard slowly becomes a symphony you wrote.\n"
    "Core loop: In the first thirty seconds a toaster-radio hums its one sad note, you bolt a bicycle bell onto its casing, and the yard answers with a chord no one has heard before.\n"
    "Why replay: Every run the scrap is different — rusted kettles, dead phones, one haunted accordion — and each instrument you finish joins the choir permanently, so run one hundred sounds nothing like run one."
)


def main() -> None:
    # Gate self-check: exactly 4 lines, 1-800 chars, <=120 words,
    # not only white space; hook is one sentence.
    lines = ENTRY.split("\n")
    assert len(lines) == 4, "entry must be exactly four lines"
    assert 1 <= len(ENTRY) <= 800, "entry must be 1-800 characters"
    assert len(ENTRY.split()) <= 120, "entry must be within 120 words"
    assert ENTRY.strip(), "entry must not be only white space"
    assert lines[0].strip() == "THE JUNKYARD CHOIR", "line 1 must be the name"
    assert lines[1].startswith("Hook: "), "line 2 must be the hook"
    assert lines[1].count(".") == 1, "hook must be exactly one sentence"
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
