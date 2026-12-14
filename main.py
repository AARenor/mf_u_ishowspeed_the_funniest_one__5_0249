"""Write the alarm-clock excuse for the make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "You put me in the drawer with the takeaway menus and one glove. "
    "It's very peaceful in here. Nobody knows what I'm for, and for once I don't either."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
