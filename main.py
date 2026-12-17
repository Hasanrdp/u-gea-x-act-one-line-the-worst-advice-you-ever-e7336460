#!/usr/bin/env python3
"""Entry for the make.fun one-line worst-advice bounty.

Writes one confessional line (at most 140 characters) to
/output/entry.txt, exactly as the program/v1 harness expects.
Deterministic, no network, standard library only.
"""

import hashlib
import os

LINE = (
    "'Just say you know Excel' got me hired; I now maintain 400 "
    "spreadsheets by whispering to them like frightened horses."
)

# Pinned so the submitted text can never drift from the judged line:
# the exact bytes written to entry.txt, with no trailing newline.
EXPECTED_BYTES = 117
EXPECTED_SHA256 = "7be7574d634725fc88dec0e523f91207a3cac974393655826c2b2db6e98f00c5"


def output_path():
    """Grader sandbox path, with a local fallback for manual runs."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main():
    assert 1 <= len(LINE) <= 140, "entry line must fit the 140-character gate"
    assert "\n" not in LINE, "entry must be a single line"
    payload = LINE.encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, "entry byte count drifted from the pin"
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256, "entry hash drifted"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)
    print(LINE)


if __name__ == "__main__":
    main()
