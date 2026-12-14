#!/usr/bin/env python3
"""Write one excuse for being late to entry.txt.

The bounty gate accepts UTF-8 text of 1 to 160 characters. This
program keeps the chosen excuse in a single constant, checks it
against that gate (one line, no stray whitespace or control
characters, inside the character budget), writes it to the
grader's output directory, and then reads the file back to verify
it byte-for-byte, so a truncated or mangled write cannot slip
through unnoticed.
"""

import os
import sys
from pathlib import Path

# Angles weighed before settling:
# - holding a door until it quietly becomes a job (a well-worn
#   image in this field, so it would read as one of many)
# - a kettle that refuses to boil while it is being watched
# - a squirrel standing guard over something buried in a shoe
# - lost glasses, searched for by the very eyes they serve
# The glasses line wins. It is a small, true paradox anyone who
# wears glasses has lived, it sounds like something a person
# would actually text a boss or a friend, and the final clause
# -- the eyes they had been hired to help -- lands the joke
# once, at the end, with no extra clause to unpack.
LINE = (
    "Sorry I'm late — I lost my glasses and spent twenty minutes "
    "searching for them with the eyes they'd been hired to help."
)

MAX_CHARS = 160


def check(line: str) -> None:
    """Raise ValueError unless the line satisfies the bounty gate."""
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters; gate allows 1-{MAX_CHARS}"
        )
    # The gate counts characters of UTF-8 text; make sure it encodes.
    line.encode("utf-8")
    # One sentence: exactly one terminal full stop, at the end.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be a single sentence")


def output_path() -> Path:
    """Resolve where entry.txt belongs, independent of the cwd."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)

    # Read back and verify exactly what the judge will see.
    written = path.read_bytes()
    if written != payload:
        raise RuntimeError("entry.txt does not match the intended line")
    text = written.decode("utf-8")
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise RuntimeError("entry.txt must be exactly one LF-terminated line")
    check(text.rstrip("\n"))

    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
