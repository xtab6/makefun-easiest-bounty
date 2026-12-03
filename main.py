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
import shutil
import sys
import tempfile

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
            shutil.rmtree(target)


def main():
    clean_output_dir(OUTPUT_DIR)
    # Write atomically: a crash or kill mid-write must never leave a
    # half-written entry.txt behind for the grader to read.
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(WORD)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp makes mode 0600; the grader reads /output as another
        # user, so the entry must be world-readable (0644) before it
        # is moved into place — otherwise "entry.txt is not readable".
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, ENTRY_PATH)
    except BaseException:
        try:
            os.remove(tmp_path)
        except OSError:
            pass
        raise

    with open(ENTRY_PATH, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    if not 1 <= len(text) <= 280:
        print(f"entry must be 1-280 characters, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.strip() or any(ch.isspace() for ch in text):
        print("entry must be exactly one word, no whitespace", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in text):
        print("entry holds a control character", file=sys.stderr)
        return 1
    if raw != WORD.encode("utf-8"):
        print("entry bytes differ from the chosen word", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
