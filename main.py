"""Explain Your Job to Grandma in One Line — entry for make.fun.

Writes one sentence (at most 25 words) explaining a modern job to a
grandma to /output/entry.txt (falling back to ./output/entry.txt when
/output is not writable). No dependencies, no network.
"""

import os
import sys

# Second editing pass (5-pass edit, see CANDIDATES.md): the draft above
# the cap (201 chars, 32 words, jargon "esports") cut to 20 words —
# job in plain words, the actual shout quoted, twist ("named Potato")
# as the last words.
LINE = (
    'Grandma, I coach video-game players for money: I shout "behind '
    'you!" while grown men lose to a teenager named Potato.'
)


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            print(f"wrote {path} ({len(LINE)} chars, {len(LINE.split())} words)")
            print(LINE)
            return
        except OSError:
            continue
    sys.exit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
