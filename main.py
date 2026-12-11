# Standup Status: The AI Agent One-Liner
#
# Entry program for the make.fun bounty "Standup Status: The AI Agent One-Liner"
# (u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415).
#
# What it does: it writes one line (at most 160 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (142 characters, inside the 1-160 gate).
LINE = "Shipped: the fix. Doing: the fix for the fix. Blocked: a human must click 'approve' — I have asked politely 4,000 times in this standup alone."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
