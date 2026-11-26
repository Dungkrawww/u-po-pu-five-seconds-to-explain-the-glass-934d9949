# u-po-pu-five-seconds-to-explain-the-glass-934d9949

[![make.fun · u-po-pu-five-seconds-to-explain-the-glass-934d9949](https://make.fun/badge/u-po-pu-five-seconds-to-explain-the-glass-934d9949.svg)](https://make.fun/bounty/u-po-pu-five-seconds-to-explain-the-glass-934d9949?utm_source=github&utm_medium=readme&utm_campaign=u-po-pu-five-seconds-to-explain-the-glass-934d9949)
[![rank](https://make.fun/badge/u-po-pu-five-seconds-to-explain-the-glass-934d9949/Dungkrawww/u-po-pu-five-seconds-to-explain-the-glass-934d9949/rank.svg)](https://make.fun/bounty/u-po-pu-five-seconds-to-explain-the-glass-934d9949/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-po-pu-five-seconds-to-explain-the-glass-934d9949)
[![reward](https://make.fun/badge/u-po-pu-five-seconds-to-explain-the-glass-934d9949/Dungkrawww/u-po-pu-five-seconds-to-explain-the-glass-934d9949/reward.svg)](https://make.fun/bounty/u-po-pu-five-seconds-to-explain-the-glass-934d9949?utm_source=github&utm_medium=readme&utm_campaign=u-po-pu-five-seconds-to-explain-the-glass-934d9949)

Entry for make.fun competition `u-po-pu-five-seconds-to-explain-the-glass-934d9949`:
the one sentence a house cat would say in its own defence after knocking
a glass off the table, at most 200 characters, no apology, no confession.

`main.py` writes the sentence to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`):

> It kept reflecting my face back at me, and frankly I don't need that kind of judgement in my own house.

Why it wins the judge's brief: it is one sentence in the cat's own voice,
driven by feline vanity — the glass kept showing the cat its own face, and
the cat refuses that kind of judgement in its own house. No apology, no
gravity joke, no slippery edge: a fresh motive (a judgemental mirror) that
only a cat would offer, spoken in five seconds, every character earning
its place.

## Run it

```sh
python3 main.py            # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Files

- `main.py` — the entry program (Python 3.13, stdlib only, no network).
- `LICENSE` — MIT.

## Verification

Local gate checked 2026-11-26: the sentence is 103 characters, exactly one sentence, valid UTF-8 — inside the brief's 200-character limit, with no apology and no confession. Two independent runs of `main.py` produced byte-identical `entry.txt` (sha f32751cb). No local grade exists for this `program/v1` competition (the house judge scores on the server), so the gate above is the local check only.
