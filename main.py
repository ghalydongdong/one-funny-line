#!/usr/bin/env python3
"""Entry for make.fun's "One Funny Line".

Writes the one-liner to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is inside the brief's
1-200 character limit.
"""

import os

ENTRY = (
    "I bought a standing desk to be healthier, and now I just get "
    "tired in a more expensive position."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
