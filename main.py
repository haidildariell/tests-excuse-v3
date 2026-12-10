"""Entry writer for the make.fun bounty: the funniest 'did you run the tests?' excuse.

Writes the one-line entry to /output/entry.txt, falling back to ./output
when /output is not writable. Standard library only, fully deterministic.
"""

import os

# Three beats, evolved from the strongest earlier device (renaming the
# failing test and shipping it as a feature): the flat confession, the
# specific rename (test_refund.py becomes refund_roulette.py), and a
# closing image wired to that rename -- finance hitting the jackpot
# nobody wanted.
CONFESSION = "Nope."
RENAME = "I renamed test_refund.py to refund_roulette.py, shipped it,"
CLOSING = "and finance just hit the jackpot nobody wanted."

ENTRY = " ".join((CONFESSION, RENAME, CLOSING))

# The gate accepts 1 to 140 characters; fail loudly here rather than
# shipping a line the scorer would refuse.
assert 1 <= len(ENTRY) <= 140, len(ENTRY)


def write_entry():
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
    print(len(ENTRY))
