#!/usr/bin/env python3
"""Friday 5 PM hotfix: the sharpest one-line commit message.

Round 3. New mechanism: not another deploy revert. A rogue 4:59 cron
double-charged every cart at the worst hour of the week, and the fix
is killing the cron. Beat 1 is the concrete scene (4:59, every cart,
twice); beat 2 is the scale of the damage.
"""

import os
import sys

LINE = "fix: kill the 4:59 cron that charged every cart twice"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        print("gate violated: entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 100):
        print(f"gate violated: {len(text)} chars", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
