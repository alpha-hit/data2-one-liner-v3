#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner (final round).

One sentence, computed from nothing but its own joke: naming things is
the hardest problem in programming, and data2 is the only name honest
enough to admit it means nothing.
"""

import os

LINE = (
    "Every variable is now data2 because naming things is the hardest "
    "problem in programming, and data2 is the only name honest enough "
    "to admit it means nothing."
)


def main() -> None:
    # The entry is one sentence: exactly one full stop, at the end.
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    assert "data2" in LINE, "the line must name data2"
    assert len(LINE) <= 200, "entry must fit the 200-character title cap"
    # Final-round line: a fresh angle, so it must not lean on the
    # round-2 line's data1/data3 framing.
    assert "data1" not in LINE and "data3" not in LINE, "no round-2 framing"
    assert 20 <= len(LINE.split()) <= 30, "one-liner word count"

    print(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
