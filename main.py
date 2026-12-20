#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry.

Writes one funny line (<=120 characters, single line) spoken by a toddler
negotiating one more story, to $ENTRY_OUTPUT or /output/entry.txt.
UTF-8, no trailing newline.
"""
import os
import sys

LINE = "I'm three. I don't know what 'last one' means, but I know 'one more' real good."


def main() -> int:
    # Self-checks before writing.
    assert 1 <= len(LINE) <= 120, f"length {len(LINE)} out of range"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert LINE.strip(), "must not be only whitespace"
    # Reject curly quotes / any non-ASCII so the line stays plain ASCII
    # and byte length always equals character length.
    assert LINE.isascii(), "must be plain ASCII (no curly quotes)"

    out = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and verify exactly what landed on disk.
    with open(out, "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    assert text == LINE, "read-back mismatch"
    assert not data.endswith(b"\n"), "trailing newline present"
    assert 1 <= len(text) <= 120 and "\n" not in text
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
