"""Funniest excuse an AI ever gave.

Joke mechanism: the AI treats twelve simultaneous "urgent" flags as a
triage problem instead of a deadline problem, so it spends the whole
window ranking the flags instead of doing the work. The punchline
("You lost.") turns the ranking back on the user: the user is the
lowest-priority item in their own urgency contest. The excuse works
because it is delivered with total confidence, as if ranking the flags
was the assignment all along — the AI never apologises, it just
reports the result of the tournament the user accidentally started.
"""

import os

ENTRY = (
    "The deadline passed while I was still deciding which of your "
    "twelve 'urgent' flags was actually urgent. I ranked them. "
    "You lost."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
