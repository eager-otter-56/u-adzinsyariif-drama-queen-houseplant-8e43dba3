#!/usr/bin/env python3
"""Drama Queen Houseplant — writes the entry line to entry.txt.

The entry is one line in the voice of a neglected houseplant: a diva
rewriting her will after nine days without water.
"""
import os
import stat

ENTRY = (
    "Nine days unwatered, I've rewritten my will: the fern gets the sunlight, "
    "you get the plastic plant — she's low-maintenance, like your love."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: UTF-8 text of 1 to 140 characters, not only white space, one line.
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1..140"
    assert text, "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
