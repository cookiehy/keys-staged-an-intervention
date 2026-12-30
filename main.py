"""Entry for: Your Keys Locked Themselves Inside - One-Sentence Excuse.

Writes exactly one sentence, in the keys' own voice, to /output/entry.txt
(falling back to ./entry.txt when /output is not writable, e.g. locally).
"""

import os

SENTENCE = (
    "We didn't lock you out, we staged an intervention: after years of being "
    "jingled like loose change while you balanced three grocery bags and a "
    "phone in your teeth, we refuse to be rescued by the spare-key neighbour "
    "one more time than you have ever held us properly."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(path)
    print(len(SENTENCE), "characters")


if __name__ == "__main__":
    main()
