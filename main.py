"""Funniest Error Message for Real Life: one-line entry.

Writes a single-sentence error message about an everyday human problem
(the chair that eats your clean laundry) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).
Python 3.13, standard library only.
"""

import os
from pathlib import Path

MESSAGE = (
    # Setup: a deadpan 404 for a universal everyday problem. Punchline:
    # the chair is not a storage surface, it is the one wearing the
    # clothes — and it "sees no problem". Funniest words sit last.
    "Error 404: Clean Laundry Not Found — the chair has been wearing it "
    "for three days and sees no problem."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> None:
    text = MESSAGE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"message is {len(text)} chars, must be 1-180"
    assert len(text.split()) <= MAX_WORDS, f"message is {len(text.split())} words, must be <= 25"
    assert "\n" not in text, "message must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character and the
    # entry must be exactly one line, so write the line verbatim.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
