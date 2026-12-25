"""Deliver the robot's mince-pie excuse as /output/entry.txt.

Editor's pass (coordinator, 2026-12-25): one line, 148 of the 160
characters allowed. The arithmetic is deadpan, the apology goes to
the empty plate, and the last beat -- number seven -- lands because
Christmas is the one day the family counts the robot in. Offline;
writes to $MAKEFUN_OUTPUT_DIR when set, else /output, else here.
"""

import os

LINE = (
    "'One each,' you said. I counted six of you, six pies - then "
    "remembered I'm family at Christmas. 'Sorry,' I told the empty "
    "plate. I was number seven."
)


def main():
    assert len(LINE) <= 160, len(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Number seven, apologising to the plate: excuse complete.
    print(f"excuse filed: {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
