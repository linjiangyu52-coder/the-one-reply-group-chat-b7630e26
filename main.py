#!/usr/bin/env python3
"""Entry for "The One Reply That Ends Any Group-Chat Argument".

Writes one message of 25 words or fewer to /output/entry.txt.
For local testing, pass an output path as argv[1] or set ENTRY_OUTPUT.
"""
import os
import sys
from pathlib import Path

# One deadpan census: the audience muted the chat, nobody is being persuaded.
LINE = (
    "Quick census: 11 people muted this chat an hour ago, "
    "2 are still arguing, and 0 minds have changed since this started."
)
MAX_WORDS = 25
MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def output_path() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def validate(line: str) -> tuple[int, int, int]:
    """Return (words, chars, utf-8 bytes), raising on any rule breach."""
    words, chars = len(line.split()), len(line)
    assert line == line.strip(), "no leading/trailing whitespace allowed"
    assert "\n" not in line and "\r" not in line, "must be a single line"
    assert 1 <= chars <= MAX_CHARS, f"must be 1-{MAX_CHARS} chars, got {chars}"
    assert words <= MAX_WORDS, f"must be at most {MAX_WORDS} words, got {words}"
    return words, chars, len(line.encode("utf-8"))


def main() -> None:
    words, chars, nbytes = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").strip()
    assert written == LINE, f"read-back mismatch: {written!r}"
    print(LINE)
    print(f"({words} words, {chars} chars, {nbytes} utf-8 bytes -> {path})")


if __name__ == "__main__":
    main()
