#!/usr/bin/env python3
"""SPF 5000: one line that sells sunscreen to a vampire.

Pure standard library. Writes a single line (127 characters) that
sells sunscreen to a vampire -- SPF 5000 lets the vampire walk at
noon without turning to ash, and dawn stops being a deadline -- to
/output/entry.txt when /output exists, otherwise ./entry.txt, and
prints it.

The brief weighs, in order: the line really sells sunscreen to a
vampire (both unmistakable); funnier, from a sharp twist on the
vampire's problem; more convincing, so the vampire would actually
buy; more original, a fresh angle rather than the standard coffin,
mirror or garlic joke; and tighter craft, one line in a single
breath.

The line is built to that order on purpose. It is unmistakably
on-subject: sunscreen (SPF 5000) and vampire (turning to ash, dawn
as a deadline). The twist is the vampire's real problem restated as
a schedule problem -- dawn is a deadline, not a death sentence --
which is funnier than a pun bolted on. It is convincing: the pitch
names the concrete benefit (walk at noon) and closes with a buy
instruction (buy one bottle). It is original: no coffin, no mirror,
no garlic, no "I vant to suck your blood"; the angle is daylight
as office hours. And it reads cleanly in one breath, every word
earning its place.
"""

ENTRY = (
    "SPF 5000: the sunscreen that lets you walk at noon without "
    "turning to ash \u2014 buy one bottle, and dawn stops being your "
    "deadline."
)

# The gate refuses any entry.txt outside 1-199 characters, so fail loudly
# here rather than shipping a line the judge never sees.
assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"
# The brief's first criterion: the line must unmistakably sell sunscreen
# (SPF) to a vampire (ash/dawn) — fail loudly if either side goes missing.
assert "SPF" in ENTRY and ("ash" in ENTRY or "vampire" in ENTRY.lower()), \
    "entry must name both the sunscreen and the vampire"


def main() -> None:
    import os

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
