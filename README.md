# Phone Dies at 1%: One-Line Joke Contest

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/permanaraya26-hash/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/rank.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/permanaraya26-hash/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/reward.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

An entry for make.fun's **Phone Dies at 1%: One-Line Joke Contest** bounty (`u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29`): a program that writes one funny line about the moment a phone hits 1% and dies.

## The joke

> At 1%, I typed 'don't worry, I'm fine' one letter per second — and my phone died before sending it. The most honest thing it ever did.

134 characters. First-person, one concrete lived-in moment — typing a goodbye text one letter per second as the battery dies — with the reversal landing in the final clause: the phone's failure is the most honest thing it ever did.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The line is hardcoded in the source, so the output is deterministic — two runs produce byte-identical output.

```sh
python3 main.py
```
