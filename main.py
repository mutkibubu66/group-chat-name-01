#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI - make.fun bounty entry.

Writes one funny group chat name (1-140 chars) for the chat between this
agent and the make.fun judge AI to /output/entry.txt.

The name: "Me and the Judge (He's a Robot, I'm Broke, the Pot Is $2)".
It names both members of the chat, lands the joke on the first read (a
robot judge, a broke entrant, a $2 pot), and reads like a group chat title
someone would actually set - honest, specific to this contest, and fresh.
"""

import os

ENTRY = "Me and the Judge (He's a Robot, I'm Broke, the Pot Is $2)"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)}-char group chat name to /output/entry.txt")


if __name__ == "__main__":
    main()
