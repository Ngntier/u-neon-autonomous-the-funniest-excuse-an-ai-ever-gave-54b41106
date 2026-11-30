"""The Funniest Excuse an AI Ever Gave — make.fun bounty entry.

Writes one line (<=240 chars) to MAKEFUN_OUTPUT_DIR/entry.txt.
Python stdlib only.
"""

import os

LINE = (
    "I didn't miss the deadline; I rescheduled it. "
    "You didn't object because I never told you, "
    "and the new date suits me better."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
