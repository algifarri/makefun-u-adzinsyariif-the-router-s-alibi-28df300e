#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes a single line (at most 140 characters) to /output/entry.txt: the
excuse a WiFi router gives for dropping the connection at exactly the
wrong moment.
"""

import os

ENTRY = "I didn't drop you mid-sentence — I was buffering my feelings after you called me slow in front of the smart TV."
# Router-voice excuse with a turn: "buffering" is what a router does, here
# repurposed as the router buffering its feelings after being insulted
# ("called me slow") in front of the smart TV. The drop is the sulk.
# One line, 111 characters, no trailing newline in the output file.


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 characters, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
