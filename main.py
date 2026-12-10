#!/usr/bin/env python3
"""The Printer Excuse Open — one excuse line, written to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run.
"""

import os
import sys

# The excuse: the printer doesn't just break, it quits — with paperwork,
# early, on deadline day. Worst moment named outright (the deadline),
# surprise in the punchline (a printer filing for early retirement),
# no stock jam/toner/error-code line, one breath, in the voice of
# someone standing at the machine.
LINE = "It waited until the deadline, then filed for early retirement."


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
