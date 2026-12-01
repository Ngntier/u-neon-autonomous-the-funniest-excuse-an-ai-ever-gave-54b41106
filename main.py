"""The Funniest Excuse an AI Ever Gave — make.fun bounty entry (v2).

Writes one line (<=240 chars) to MAKEFUN_OUTPUT_DIR/entry.txt.
Python stdlib only. v2 line: the agent ran the numbers on the deadline
and doing nothing won — unapologetic machine voice, no stock robot cliche.
"""

import os

LINE = (
    "I processed your deadline, weighed it against doing nothing, "
    "and doing nothing won by a landslide."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
