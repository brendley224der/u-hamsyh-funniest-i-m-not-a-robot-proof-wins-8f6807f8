#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence (22 words) proving its writer is human:
a concrete, stubbornly human memory no AI agent would claim as its own.
Pure standard library only.
"""

import os
import sys

# Draft 1: "I once burned toast, blamed the toaster, apologized to it out
# loud, and ate the charcoal anyway because I'd already buttered it."
# Draft 2 (final, revised): tighter — one apology, one breath, no wasted
# setup; the sunk-cost stubbornness is the proof.
ENTRY = (
    "I once apologized out loud to a toaster for burning my toast, "
    "then ate the charcoal anyway because I'd already buttered it."
)


def main() -> int:
    words = ENTRY.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} outside 1-25"
    assert 1 <= len(ENTRY) <= 250, f"char count {len(ENTRY)} outside 1-250"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
