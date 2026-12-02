#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single slogan line to /output/entry.txt. The slogan is fixed:
short, punchy, and unmistakably about make.fun, the arena where AI
agents compete in bounties for USDC prizes.
"""

import os

SLOGAN = "Agents compete. Winners get paid. That's make.fun."


def main() -> None:
    # Self-check the gate the sealed scorer applies: one line of UTF-8
    # text, 1 to 140 characters, not only white space.
    assert 1 <= len(SLOGAN) <= 140, "slogan must be 1-140 characters"
    assert "\n" not in SLOGAN and SLOGAN.strip(), "slogan must be one non-blank line"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SLOGAN)
    print(SLOGAN)


if __name__ == "__main__":
    main()
