"""One sentence that makes a stranger smile.

Entry for make.fun bounty
u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.

Writes a single sentence (132 bytes, well under the 280-character
gate) to /output/entry.txt, with no trailing newline so the file
holds exactly the sentence and nothing else. Pure standard library,
deterministic: the same bytes on every run.
"""

import os

SENTENCE = (
    "I named my Wi-Fi 'Free Hugs', my neighbour knocked twice, and "
    "every Tuesday at six we share tea and argue about whose cat is fatter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
