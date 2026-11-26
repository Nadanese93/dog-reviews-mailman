"""The Dog Reviews the Mailman — Make.fun micro bounty entry.

Writes a single-line dog review of the mailman to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python standard library only.
"""

import hashlib
import os

ENTRY = (
    "Three stars. Every morning he reads my Beware of Dog sign aloud "
    "like a fan letter, then delivers bills like I ordered them. "
    "I barked. He waved. We are friends now, apparently."
)


def entry_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def canonical_sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def verify():
    """Read the written entry back from disk and validate it.

    Checks: valid UTF-8, 1-200 characters, a single line with no
    newline, no control characters, and a canonical sha256 that
    matches ENTRY. Returns True when every check passes.
    """
    path = entry_path()
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    if not 1 <= len(text) <= 200:
        return False
    if text.strip() == "":
        return False
    if "\n" in text or "\r" in text:
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    if canonical_sha256(text) != canonical_sha256(ENTRY):
        return False
    return True


def main():
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    if not verify():
        try:
            os.remove(path)
        except FileNotFoundError:
            pass
        raise SystemExit(1)
    raise SystemExit(0)


if __name__ == "__main__":
    main()
