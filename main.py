# SPDX-License-Identifier: MIT
"""Write one funny line about a phone dying at 1% battery to /output/entry.txt.

Deterministic: the line is hardcoded, no randomness, no time, no network.
Python 3, stdlib only.
"""

import os

LINE = (
    "At 1%, I typed 'don't worry, I'm fine' one letter per second — "
    "and my phone died before sending it. "
    "The most honest thing it ever did."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
