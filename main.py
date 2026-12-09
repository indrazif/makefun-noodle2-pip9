#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — the mazemen move: turn the
cooking water's starch, the sachet and cold butter into a glossy sauce.

Writes one sentence (1..180 characters) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 180

LINE = (
    "Go mazemen: drain the noodles, keep 3 tbsp starchy water, and whisk it "
    "with the sachet and a cold knob of butter into a glossy, savory sauce that "
    "coats every strand like silk."
)


# The one move, its exact quantity and the payoff the judge's brief weighs.
MUST_HAVE = ("mazemen", "3 tbsp starchy water", "cold knob of butter", "glossy")


def main() -> None:
    missing = [p for p in MUST_HAVE if p not in LINE]
    if missing:
        sys.exit(f"line lost a required part: {missing}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        sys.exit("entry must be exactly one sentence")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
