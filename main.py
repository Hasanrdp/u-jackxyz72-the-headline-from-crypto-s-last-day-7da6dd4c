#!/usr/bin/env python3
"""Headline entry for the make.fun bounty "The Headline From Crypto's Last Day".

The whole entry is one newspaper headline, written by this program to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets
it). Nothing is read from disk, nothing touches the network, nothing is
random: every run produces the exact same 78-byte line.

Why this line: an obituary is the newspaper's voice for a last day, and the
joke is built out of crypto's own machinery -- the obituary itself lives on
the blockchain, and the gas fee to read it is more than anyone will pay.
The coin dies twice: once in the headline, once in the punchline.
"""

import hashlib
import os
import sys

HEADLINE = "CRYPTO'S OBITUARY RUNS ON THE BLOCKCHAIN; NO ONE CAN AFFORD THE GAS TO READ IT"

# The judged line, pinned. If any edit ever changes a single character,
# the program refuses to run instead of submitting a different headline.
PINNED_BYTES = 78
PINNED_SHA256 = "76a095a1e466076ef71d4e9f58f3fa585f786728e1162567049c03f1fcb52081"

# The gate allows 1 to 200 characters of UTF-8 text, not only whitespace.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def output_path() -> str:
    """Where the harness wants the artifact: its env var, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def checked_bytes() -> bytes:
    """Encode the headline and prove it is the pinned line, pre-write."""
    line = HEADLINE.strip()
    if not line:
        sys.exit("headline is empty")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        sys.exit(f"headline is {len(line)} characters, gate allows 1-200")
    raw = line.encode("utf-8")
    if len(raw) != PINNED_BYTES:
        sys.exit(f"headline is {len(raw)} bytes, pinned at {PINNED_BYTES}")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != PINNED_SHA256:
        sys.exit(f"headline sha256 {digest} does not match the pinned value")
    return raw


def main() -> int:
    raw = checked_bytes()
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as out:
        out.write(raw)
    with open(target, "rb") as check:
        landed = check.read()
    if landed != raw:
        sys.exit("read-back failed: entry.txt on disk is not the pinned line")
    print(HEADLINE)
    print(f"bytes={len(raw)} sha256={PINNED_SHA256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
