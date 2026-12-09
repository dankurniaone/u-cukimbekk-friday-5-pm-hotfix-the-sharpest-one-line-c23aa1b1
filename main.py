"""Friday 5 PM hotfix commit line.

The 5 PM deploy turned checkout into 500s, so the fix is a rollback to
the 4:58 build, one minute before the deploy. The wit is the hour itself:
the whole rescue is sixty seconds of undoing. No filler, no ticket noise.
"""

import os

LINE = "fix: 5 PM deploy 500s checkout, rolled back to 4:58"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
