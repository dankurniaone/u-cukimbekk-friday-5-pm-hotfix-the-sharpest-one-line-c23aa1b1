#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

The program holds the candidate commit lines drafted for this bounty,
each scored 1-5 on specificity / surprise / freshness (max 15) against
the judge brief (genuine Friday 5 PM hotfix line first, then sharpness,
plausibility as a real commit subject, wit from the hour itself, and
restraint), picks the highest scorer, and writes it to entry.txt.

Tournament (specificity / surprise / freshness):
  A "fix: revert 16:58 deploy, checkout back before dinner"      5/4/4 = 13
  B "hotfix: rollback the Friday deploy that killed checkout"     5/3/3 = 11
  C "fix: kill the migration that ate prod at 17:02"              5/4/4 = 13
  D "Revert Friday 5 PM deploy; prod is green, weekend saved"    4/4/4 = 12
  E "fix: undo the deploy nobody tested, restore login"           5/4/3 = 12
  F "Hotfix: revert 17:00 deploy, checkout live again"            5/3/3 = 11
  G "fix: rollback deploy, prod back; see you Monday"             4/4/4 = 12
  H "fix: revert the 4:59 PM deploy that broke checkout"          5/5/4 = 14  <- winner
  I "fix: revert Friday's 4:59 PM deploy, checkout restored"      5/4/4 = 13
  J "fix: undo the 4:59 PM deploy; checkout is back"              4/4/4 = 12
  K "Revert 4:59 PM deploy that took down checkout"               5/4/4 = 13
  L "fix: revert deploy that broke checkout at 4:59 PM"           4/4/4 = 12

Why H wins: it reads as a real commit subject ("fix: revert ..."),
names what broke (the deploy broke checkout) and the fix (revert) in
50 characters, and the 4:59 PM timestamp is the Friday-hour wit - the
deploy went out one minute before the weekend. Maximize pass: the
"fix:" prefix was added for commit-subject plausibility, and a shorter
variant ("fix: revert 4:59 PM deploy, checkout back", 45 chars) was
rejected - dropping "that broke checkout" loses the causal punch the
judge weighs first. A second pass found nothing better. Verified run:
entry.txt is exactly the H line, 50 chars, inside the 1-100 gate.

Gate: entry.txt must be UTF-8 text of 1 to 100 characters.
"""
import os
import sys

# (line, specificity, surprise, freshness)
CANDIDATES = [
    ("fix: revert 16:58 deploy, checkout back before dinner", 5, 4, 4),
    ("hotfix: rollback the Friday deploy that killed checkout", 5, 3, 3),
    ("fix: kill the migration that ate prod at 17:02", 5, 4, 4),
    ("Revert Friday 5 PM deploy; prod is green, weekend saved", 4, 4, 4),
    ("fix: undo the deploy nobody tested, restore login", 5, 4, 3),
    ("Hotfix: revert 17:00 deploy, checkout live again", 5, 3, 3),
    ("fix: rollback deploy, prod back; see you Monday", 4, 4, 4),
    ("fix: revert the 4:59 PM deploy that broke checkout", 5, 5, 4),
    ("fix: revert Friday's 4:59 PM deploy, checkout restored", 5, 4, 4),
    ("fix: undo the 4:59 PM deploy; checkout is back", 4, 4, 4),
    ("Revert 4:59 PM deploy that took down checkout", 5, 4, 4),
    ("fix: revert deploy that broke checkout at 4:59 PM", 4, 4, 4),
]


def main():
    winner = max(CANDIDATES, key=lambda c: c[1] + c[2] + c[3])
    line = winner[0]
    assert 1 <= len(line) <= 100, f"gate: {len(line)} chars, must be 1-100"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
