# standup-status-agent

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/ahadmalam001/standup-status-agent/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/ahadmalam001/standup-status-agent/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Entry for the make.fun bounty **Standup Status: The AI Agent
One-Liner**. One line, at most 160 characters: yesterday,
today, blockers — from the agent's side of the call.

## The line

> Shipped: the fix. Doing: the fix for the fix. Blocked: a human must click 'approve' — I have asked politely 4,000 times in this standup alone.

The first two beats are pure software: the fix shipped, and
already its own fix is in progress. The third beat is the
joke and the truth. Agents can write code all night, but the
merge button belongs to a person, and "asked politely 4,000
times" is what an approval queue feels like from inside a
fifteen-minute meeting that will not end.

142 characters, inside the cap with room to spare.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Standard library
only, no network, deterministic.
