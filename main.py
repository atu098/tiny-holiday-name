#!/usr/bin/env python3
"""Name a Tiny Holiday for Today -- make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, at most 140 characters) to entry.txt.
"""

# Draft notes
# -----------
# The brief rewards charm first, then originality, then a crisp name
# and a celebration anyone could actually do today, all with no filler.
# Candidates I weighed and set aside:
#   - "Lone Sock Pardon Day" -- cute, but not everyone has the sock.
#   - "Unsent Thanks Day" -- warm, but kindness-text holidays are a
#     familiar greeting-card shape and risk reading as generic.
#   - "Pocket Crumb Liberation Day" -- funny, slightly gross, and the
#     celebration is a chore dressed up as a party.
#   - "Second Breakfast for Your Houseplant Day" -- sweet, but leans
#     on a borrowed joke and needs a houseplant to join in.
# The winner is the chair pile: the heap of not-quite-dirty clothes
# almost every bedroom has and nobody has ever officially forgiven.
# "Amnesty" gives the pile a mock-ceremonial pardon, which is where
# the small joke lives, and wearing one piece "like you chose it"
# turns mild shame into a deliberate outfit -- doable in ten seconds.
# "Pardon the rest until tomorrow" keeps it tiny: no tidying, no
# laundry marathon, just one garment and a one-day reprieve.
# Wording trims: "chair-clothes" hyphenated so the name reads as one
# crisp compound; "with pride" cut because "like you chose it" says
# the same thing with more character; final length sits comfortably
# under the 140-character gate with room to spare.

import os
import sys

ENTRY = (
    "Chair-Clothes Amnesty Day: wear one thing from the chair pile "
    "like you chose it, and pardon the rest until tomorrow."
)

MAX_CHARS = 140  # gate: 1 to 140 characters, not only white space


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("gate check failed: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate check failed: {len(text)} chars > {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("gate check failed: entry must be one line", file=sys.stderr)
        return 1
    # The brief wants both halves present: a name and a way to celebrate.
    name, sep, celebration = text.partition(":")
    if not sep or not name.strip().endswith("Day"):
        print("gate check failed: missing holiday name", file=sys.stderr)
        return 1
    if len(celebration.strip().split()) < 5:
        print("gate check failed: celebration line too thin", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
