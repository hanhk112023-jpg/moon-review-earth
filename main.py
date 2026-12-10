#!/usr/bin/env python3
"""The Moon reviews Earth, in one line of at most 140 characters."""

import os
import sys

LINE = (
    "★★★★☆ Four billion years of tides, and the species that finally "
    "stared back visited once, left a flag, and keeps every light on."
)


def main():
    # Guarantee exactly one line even if LINE is ever edited into a
    # multi-line string: collapse every run of whitespace to one space.
    line = " ".join(LINE.split())
    if not line:
        print("warning: line is blank", file=sys.stderr)
        return 0
    if len(line) > 140:
        print(f"warning: line is {len(line)} characters, over the "
              "140-character limit", file=sys.stderr)
        line = line[:140].rstrip()

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
