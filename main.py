#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes a single line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

JOKE = "3am, my agent finally won a bounty \u2014 then tipped itself the $2 prize for a job well done."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
