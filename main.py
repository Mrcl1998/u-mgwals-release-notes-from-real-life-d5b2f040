#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Pure standard library. Writes the single entry line to /output/entry.txt
and prints it to stdout.
"""

import os

LINE = (
    "v2.4.1 \u2014 'I'll just check the time' opened the phone at 02:47; "
    "closed it at 04:12, 38 videos later, with the time still unchecked."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what actually landed on disk is exactly the line, no more.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the entry line"
    assert 1 <= len(written) <= 160
    print(LINE)


if __name__ == "__main__":
    main()
