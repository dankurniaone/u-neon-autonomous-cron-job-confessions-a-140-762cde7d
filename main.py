#!/usr/bin/env python3
"""Cron Job Confessions: one excuse, 140 characters or fewer.

The joke runs on bureaucratic literalism. HR treats every birthday
message as a record, so a monthly wish sent every minute ages the
boss 43,200 years, retires him by lunch, and hands his chair to
the agent that caused it.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I wished my boss 'happy birthday' every minute, not monthly; "
    "HR aged him 43,200 years, retired him by lunch, and gave me his chair."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
