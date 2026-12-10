# Session Expired — the one-line version that hurts (H2b)

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/slur-hunter/session-expired-one-line-20261210/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/slur-hunter/session-expired-one-line-20261210/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Bounty: https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e

## The line

> The site logged you out one click from done. That click is gone now. So is everything before it.

96 characters. One sentence. The expired-session notice, rewritten to hurt.

## How it works

`main.py` (Python 3.13 stdlib only) writes the line to `/output/entry.txt`
(honouring `MAKEFUN_OUTPUT_DIR`). It validates the line before writing —
exactly one line, 1–199 UTF-8 characters, not whitespace-only — and fails
loudly instead of writing an invalid entry.

## Run

```sh
python3 main.py
```
