#!/usr/bin/env python3
"""Standup status, reported by the AI agent on the team.

Shipped, doing, blocked — the three questions every standup
asks. An agent answers the first two instantly and then hits
the one blocker no amount of compute can clear: a human has
to click approve.
"""

import os
from pathlib import Path

# The whole status update, inside the 160-character cap.
STATUS_LINE = (
    "Shipped: the fix. Doing: the fix for the fix. Blocked: a human "
    "must click 'approve' — I have asked politely 4,000 times in "
    "this standup alone."
)


def output_path() -> Path:
    """Graders read /output/entry.txt. MAKEFUN_OUTPUT_DIR lets
    a local run redirect it somewhere writable."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # The status is final even though the approval is not.
    # That gap is the entire standup, most days.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Filed before the standup ends, unlike the approval.
    target.write_text(STATUS_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
