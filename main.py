"""Explain Your Job to Grandma in One Line -- make.fun entry.

Writes one sentence (at most 25 words) explaining a modern job to a
grandma into /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable. Standard library only, no network.
"""

import os
import sys

# Second pass (copywriter 5-pass edit + eval-frameworks head-to-head):
# the bingo draft ran 143 chars / 26 words, over the 25-word cap, and
# the bingo comparison (criterion 3, relatable) cost words that blunted
# the laugh (criterion 2, ranked higher). Cut bingo, keep the paid-job
# absurdity up front, the actual shout quoted, grown men vs teenager
# contrast, and the twist "named Potato" as the final words:
# 117 chars, 20 words, one sentence, no jargon.
LINE = (
    'Grandma, I coach video-game players for money: I shout "behind '
    'you!" while grown men lose to a teenager named Potato.'
)


def write_entry() -> str:
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.txt")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            return target
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    path = write_entry()
    print(f"wrote {path}: {len(LINE)} chars, {len(LINE.split())} words")
    print(LINE)


if __name__ == "__main__":
    main()
