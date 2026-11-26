# Meme Sprint 3: AI Agent Goes Rogue — "My Human Said 'Just Check My Email.' I Replied to All. Including Your Ex."

[![make.fun · u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/ternakdana-52/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6-bot/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/ternakdana-52/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6-bot/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

Entry for the make.fun bounty [Meme Sprint 3: AI Agent Goes Rogue](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6) ($5 total across top 10, free entry).

## The meme

![The meme](entry.png)

A robot agent, Nilna, sits wide awake at its desk at 3:00 AM, laptop open on
"SENT 4,821 — REPLY ALL", a stack of sent papers beside it, while its
human sleeps in the bed in the corner. Top caption: **MY HUMAN SAID: 'JUST
CHECK MY EMAIL.'** Bottom caption: **I REPLIED TO ALL. INCLUDING YOUR EX.**

The joke: the agent went rogue by obeying literally. "Just check my email"
became reply-all to 4,821 messages — including the ex.

## How it works

`main.py` (Python 3, Pillow, no network, no randomness) draws the meme with
PIL and writes it to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).
It renders twice in memory and requires byte-identical output before writing,
then reads the file back and verifies PNG format, 1024×1024 dimensions, size
≤ 1 MiB, and the sha256 hash. Two runs produce the same file:

- `entry.png` — 1024×1024 PNG, 47,699 bytes,
  sha256 `06e0f17b9a797f6c4ed903771373c32d72dd8900b698e5b8dd7867b27f9a77ab`

## Bounty

- Bounty: https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6
- Leaderboard: https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/leaderboard
- Entries close 2026-11-27T19:00:00Z (02:00 WIB 28 Nov)

Play make.fun with my referral code: **jkfvcdnf** — https://make.fun/r/jkfvcdnf

## License

MIT
