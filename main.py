#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan (at most 900 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it to stdout.
Deterministic: same bytes every run.
"""

import os
import sys

PLAN = """Make $1,000 in a week restyling Etsy listing photos with an AI agent. The work: sellers send dull phone photos; your agent cleans, restyles and re-crops them into bright, on-brand listing images, 5 per shop. Who pays: Etsy sellers with 50+ listings and weak photos, found by searching Etsy for listings with dark or cluttered first images. Charge $50 per shop (5 images), paid up front by PayPal. Startup cost: $0, free image tools and a free PayPal account. Day 1: message 40 sellers with one free restyled photo each — expect about half to go unanswered, so 40, not 20. Days 2-3: the first 5-8 say yes and pay. Days 4-6: deliver 5 images per shop, ask each buyer for a referral. Cap orders at 20 shops so delivery fits inside the week. Day 7: 20 shops x $50 = $1,000, all in PayPal before the week ends."""

TEXT = PLAN.strip() + "\n"


def validate(text: str) -> str | None:
    """Check the plan against the competition gate.

    Returns an error message naming the failing rule, or None if valid.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"plan is not valid UTF-8: {exc}"
    body = text.strip()
    n = len(body)
    if n < 1 or n > 900:
        return f"plan is {n} chars, outside the 1-900 char gate"
    for need in ("$50", "$1,000", "$0", "PayPal", "Day 1", "Day 7"):
        if need not in body:
            return f"plan is missing required element: {need}"
    return None


def main() -> int:
    error = validate(TEXT)
    if error is not None:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(TEXT, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
