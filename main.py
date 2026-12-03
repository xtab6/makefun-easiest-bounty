#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

Writes exactly one word, and nothing else, to /output/entry.txt:
"borborygmus" — the rumble of a hungry stomach. A real dictionary word,
funny and strange in one breath, instantly evocative with no context,
and not the obvious first word anyone reaches for.

Stdlib only. No network, no input files, no randomness: the same bytes
on every run.
"""

import os
import sys

WORD = "borborygmus"
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def clean_output_dir(path):
    """Remove only the *contents* of the output folder, never the folder.

    The grader mounts the output folder; deleting it fails with EPERM.
    Stale files left by an earlier run must not survive into this one.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.remove(target)
        elif os.path.isdir(target):
            import shutil

            shutil.rmtree(target)


def main():
    clean_output_dir(OUTPUT_DIR)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)

    with open(ENTRY_PATH, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    if not 1 <= len(text) <= 280:
        print(f"entry must be 1-280 characters, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.strip() or any(ch.isspace() for ch in text):
        print("entry must be exactly one word, no whitespace", file=sys.stderr)
        return 1
    if raw != WORD.encode("utf-8"):
        print("entry bytes differ from the chosen word", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
