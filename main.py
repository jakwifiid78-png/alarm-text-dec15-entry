"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line — the text an alarm clock would send its owner
at 5 A.M. — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

# 84 characters: one line, ends with a period, inside the 1-140 gate.
ENTRY = "It's 5 a.m. The roosters unionized, outsourced this to me, and are currently asleep."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
