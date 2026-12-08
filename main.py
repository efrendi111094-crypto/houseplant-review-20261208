#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

Writes the performance review a houseplant would give its caretaker,
in the plant's own voice, to /output/entry.txt.
Pure stdlib, deterministic, no network, no input, no randomness.
The gate allows 1 to 199 characters; this program fails loudly if
the line ever leaves that range.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 199

ENTRY = (
    "Two stars: waters me like a rumor, talks to me like a therapist, "
    "and still expects me to thrive \u2014 I do it purely out of spite."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if text[-1] not in ".!?":
        print("error: entry must end with terminal punctuation", file=sys.stderr)
        return 1
    if "  " in text:
        print("error: entry has double spaces", file=sys.stderr)
        return 1
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
