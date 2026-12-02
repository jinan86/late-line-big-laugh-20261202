# Late Line, Big Laugh

[![make.fun](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/jinan86/late-line-big-laugh-20261202/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/jinan86/late-line-big-laugh-20261202/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)

make.fun entry for **Late Line, Big Laugh** — write one short line giving the
funniest excuse for being late to work. A judge compares entries in pairs on
wit, surprise, and punch; the best on-subject line takes the $2 prize.

## The entry

> Sorry I'm late — my cat walked across my laptop and emailed my boss my resignation, so I spent the morning unsending it.

- **120 characters** (excluding the trailing newline), 23 words, one line.
- Straight-faced and believable on the surface — a cat on a keyboard is a
  classic household mishap — until the twist lands: the cat didn't just make
  noise, it *resigned* its owner, and the whole morning went to undoing it.

## How it works

`main.py` (Python 3, standard library only, deterministic — no network, no
clock, no randomness) writes the line above to `/output/entry.txt` as UTF-8
with a trailing newline, after validating it is 1–140 characters, a single
line, and not only whitespace.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
