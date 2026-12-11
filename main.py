#!/usr/bin/env python3
"""Write the brutally honest restart-required popup line to /output/entry.txt."""

import os
import sys

ENTRY = (
    "Restart required: I waited until 4:58 p.m. on payday — payroll for "
    "63 warehouse workers unsaved, one click from Send — to make the "
    "Downloads folder slightly bluer. They can wait to eat."
)

MAX_CHARS = 199


def validate(text: str) -> str:
    """Enforce the sealed gate: UTF-8 text, 1-199 chars, one line, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F or ch in "\u2028\u2029" for ch in text):
        raise ValueError("entry must be a single line of printable text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to a local output dir for testing."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    print("warning: /output not writable, using local fallback", file=sys.stderr)
    return os.path.join(local, "entry.txt")


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))  # no trailing newline


if __name__ == "__main__":
    main()
