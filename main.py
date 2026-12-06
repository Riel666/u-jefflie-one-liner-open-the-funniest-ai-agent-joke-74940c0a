#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is "The Joke It Hadn't Written": one line of comedy about AI agents, inside the
competition gate of 1-280 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """I asked my agent for one joke. It apologized twice, cited a source that doesn't exist, then spent an hour explaining the joke it still hadn't written."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
