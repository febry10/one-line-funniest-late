#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

make.fun bounty entry (u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c).
Writes one line to /output/entry.txt: the funniest excuse for running late today.
Stdlib only, no network, deterministic output.
"""

import os

LINE = "A goose claimed the crosswalk and I respect local authority."


def validate(line: str) -> str:
    """Enforce the competition's own entry gate before writing.

    The line must be a single non-blank line of 1-200 characters.
    Returns the line unchanged so the output stays byte-identical.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"entry line must be 1-200 characters, got {len(line)}"
        )
    return line


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = validate(LINE) + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Post-write verification: read the file back and re-check the gate,
    # so a silent write failure can never ship a bad entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt content mismatch after write")
    validate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
