#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (at most 199 characters) that sells sunscreen to a
vampire to <output-dir>/entry.txt, where <output-dir> is
$MAKEFUN_OUTPUT_DIR when set, else /output (the grader's path).

The line: a vampire who has dodged the sun for 600 years finally gets
to crash a daytime barbecue, because SPF 50 has him covered — and the
only thing getting bitten there is the burger.

The gate the sealed scorer applies: /output/entry.txt must be UTF-8
text of 1 to 199 characters, not only white space. main() checks that
before writing, so a bad line fails loudly here instead of silently
scoring 0 on the server.
"""

import os
import sys

MAX_CHARS = 199

LINE = (
    "You dodged the sun for 600 years. SPF 50 finally lets you crash "
    "the barbecue \u2014 and this time, the burger is the only thing "
    "getting bitten."
)


def validate(line: str) -> None:
    """Fail loudly if the line would fail the scorer's gate."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
