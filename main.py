#!/usr/bin/env python3
"""One Funny Line entry: writes a single one-liner to /output/entry.txt.

The line: a Wi-Fi router files for divorce after 9,000 reconnects.
Setup (9,000 reconnects) -> payoff (it kept the password, I got the
buffering): a named thing, a measurable number, and a second beat
that escalates irreversibly.
"""

import os

ENTRY = (
    "My Wi-Fi router filed for divorce after 9,000 reconnects \u2014 "
    "it kept the password and I got the buffering."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # One line plus a trailing newline; the gate counts characters,
        # so the newline is stripped by the reader, not part of the joke.
        f.write(text + "\n")


if __name__ == "__main__":
    main()
