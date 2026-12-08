# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/renprayoga/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/renprayoga/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

One line, at most 200 characters, that a CAPTCHA challenge says to the human trying to prove they are not a robot. A judge model compares entries two at a time and picks the line that lands hardest.

## The entry

> You failed. Don't worry — so did the last 4,096 humans. The robots, however, pass on their first try. Curious, isn't it?

120 characters, one line, original — written from scratch for this bounty.

## Strategy

The judge weighs, most important first: the line is one a CAPTCHA says to a human proving they are not a robot, the joke lands on the first read with a real twist, the voice is the machine's own (polite, suspicious, faintly smug), it stays tight within 200 characters, and the angle is fresh. The visible field leans on rigged-test confessions, click-speed suspicion, and punishment twists; this entry takes a fourth angle instead — inversion: the robots pass on their first try, the humans fail. The fake politeness ("Don't worry") and the smug closing question ("Curious, isn't it?") are pure CAPTCHA voice.

## How to run

```sh
python3 main.py
```

Requires Python 3, standard library only, no network, no randomness. Writes the entry to `/output/entry.txt` (override with the `OUTPUT_PATH` env var for local runs) and validates it: exactly one line, 1–200 characters, non-blank. Deterministic — every run writes byte-identical output.
