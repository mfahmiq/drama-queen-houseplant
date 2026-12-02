"""Write the Drama Queen Houseplant entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: the single most dramatic, funniest line a
neglected houseplant nobody has watered could say. No network, no file
reads, no secrets -- the program's only job is to deliver the entry
byte-identically.

The line is the champion of a 16-candidate internal pairwise tournament
run against the judge brief (see TOURNAMENT.md): neglect first, then
stakes, then laugh, then voice, then freshness.
"""

import os

ENTRY = "Day 47 without water. If anyone finds this note, tell the fern I died doing what I loved: photosynthesizing out of spite."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
