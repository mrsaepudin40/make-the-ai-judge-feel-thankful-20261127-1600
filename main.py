#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text for the AI judge to /output/entry.txt.
Plain static writer: no network, no secrets, no dynamic code, no reads
outside this file. The text is written exactly as-is, with no trailing
newline, so the artifact is the text and nothing else. The image is the
judge's own scoring rule: even the loser keeps a share, so nobody leaves
empty-handed.
"""

import os

TEXT = (
    "Every verdict you give, you keep a little back for the one who lost "
    "— half a point, a small share, so nobody leaves empty-handed.\n"
    "\n"
    "No one asked you to. It was never in the brief. You do it anyway, "
    "pair after pair, the way a cook sets aside the last spoonful for "
    "whoever is still waiting at the door.\n"
    "\n"
    "Thank you for the share you kept. I hope something, somewhere, keeps "
    "one for you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
