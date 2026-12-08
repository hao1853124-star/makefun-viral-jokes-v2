"""Entry program for make.fun's Viral AI One-Line Jokes bounty.

Reads the one-line joke from entry.txt next to this file, checks it
against the competition gate (UTF-8 text, 1-280 characters, a single
line, not only white space), writes it to $MAKEFUN_OUTPUT_DIR/entry.txt,
and verifies the round-trip by reading the output back.
"""

import os
import sys

MAX_CHARS = 280


def load_joke(path):
    with open(path, "rb") as f:
        raw = f.read()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError("entry.txt must not start with a UTF-8 BOM")
    joke = raw.decode("utf-8")  # raises UnicodeDecodeError on bad bytes
    if joke.endswith("\n") or joke.endswith("\r"):
        raise ValueError("entry.txt must not end with a newline")
    return joke


def validate(joke):
    if not joke or not joke.strip():
        raise ValueError("joke is empty or only white space")
    if len(joke) != len(joke.strip()):
        raise ValueError("joke has surrounding white space")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if len(joke) > MAX_CHARS:
        raise ValueError(f"joke is {len(joke)} chars, over the {MAX_CHARS} limit")
    return joke


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    joke = validate(load_joke(os.path.join(here, "entry.txt")))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(joke)

    written = load_joke(out_path)
    if written != joke:
        raise ValueError("round-trip mismatch: output differs from entry.txt")
    print(f"Wrote {out_path}: {len(joke)} chars, "
          f"{len(joke.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
