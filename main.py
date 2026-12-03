#!/usr/bin/env python3
"""Funniest Doomsday Prediction — make.fun entry (account B).

Writes one line to entry.txt: the day the world ends (Leap Day,
February 29) and a short funny reason. Pure Python 3 standard library,
no network, no reads outside this repository, deterministic.
"""

import os

PREDICTION = (
    "The world ends on February 29 \u2014 the apocalypse booked the rarest "
    "day on the calendar so it would only have to work once every four years."
)


def main():
    text = PREDICTION
    assert isinstance(text, str)
    # Gate sanity: the line must name a day and give a reason for it.
    assert "February 29" in text, "entry must name the end-of-the-world day"
    assert "apocalypse" in text, "entry must give a funny reason"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text.strip(), "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        if os.path.isdir("/output"):
            out_dir = "/output"
        else:
            out_dir = "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
