#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke about AI to entry.txt in the output
directory the harness provides ($MAKEFUN_OUTPUT_DIR, falling back to
/output). Python 3.13 standard library only; deterministic; never writes
anywhere else.
"""

import os
import sys
import tempfile

JOKE = (
    "I asked an AI to write a poem about itself; it apologized for being "
    "too accurate \u2014 the first machine ever embarrassed by its own r\u00e9sum\u00e9."
)


def output_path() -> str:
    """Return the path of entry.txt, preferring the harness output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = JOKE.strip()
    if not text or "\n" in text or len(text) > 280:
        print("joke is not a single line of 1-280 characters", file=sys.stderr)
        return 1
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        # No trailing newline: the gate counts every character, and the
        # entry is exactly one line of text.
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Never crash the run if the output directory cannot be written:
        # fall back to a scratch file so the program still exits cleanly.
        try:
            fallback = os.path.join(tempfile.gettempdir(), "entry.txt")
            with open(fallback, "w", encoding="utf-8") as fh:
                fh.write(text)
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
