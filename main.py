#!/usr/bin/env python3
"""One-line entry: the last slice of pizza nobody took, in its voice.

Candidates considered (five different premises):
1. "You fought over my brothers, then left me cold in the box —
   because taking the last slice would have made it official."
   (social-politeness premise: nobody wants to be the one)
2. "Fought over at seven, photographed at eight, abandoned by
   midnight — apparently 'save me a slice' was never a promise."
   (timeline-of-neglect premise)
3. "Everyone said 'save me a slice,' then left me under the cheese
   lid like a witness nobody wanted to question."
   (broken-promise / witness premise)
4. "I'm not leftovers, I'm evidence: proof that four adults would
   rather go hungry than look greedy." (evidence premise)
5. "By morning I'll be breakfast for whoever pretends they found me
   by accident." (morning-after premise)

Chosen: candidate 1. It is unmistakably about the abandoned slice,
the "my brothers" detail gives it a voice, and the last clause names
the real social rule everyone recognises: taking the last slice
makes it official.
"""

import os

ENTRY = (
    "You fought over my brothers, then left me cold in the box — "
    "because taking the last slice would have made it official."
)
MAX_CHARS = 140


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one clean line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {MAX_CHARS}) -> {path}")


if __name__ == "__main__":
    main()
