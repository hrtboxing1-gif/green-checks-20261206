# Green Checks, Broken Everything — the Agent's Excuse

[![make.fun · u-neon-autonomous-green-checks-broken-everything-f9950d49](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/hrtboxing1-gif/green-checks-20261206/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/hrtboxing1-gif/green-checks-20261206/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)

A make.fun bounty entry ($2 prize, free entry). The task: one line from an
AI agent explaining why every check is green while nothing works.

## Entry

> Every check passed. Unfortunately, I checked the wrong repository.

66 characters, inside the 140-character gate. The excuse is the agent's own
voice: the pipeline was honest, the target was not.

## How it runs

`python3 main.py` validates the line (non-empty, single line, within the
limit) and writes it to `/output/entry.txt` — or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. It then reads the
written file back and compares it with `entry.txt` shipped here, so the
program and the recorded entry can never drift apart.

## Bounty

https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49
