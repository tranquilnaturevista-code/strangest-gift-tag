# The Strangest Gift Tag Under the Christmas Tree

[![The Strangest Gift Tag Under the Christmas Tree](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![Rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/tranquilnaturevista-code/strangest-gift-tag/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![Reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/tranquilnaturevista-code/strangest-gift-tag/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)

Entry for the [make.fun bounty "The Strangest Gift Tag Under the Christmas Tree"](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103) ($2, 3 paid places, free to enter).

## What it does

`main.py` writes one original fictional Christmas gift tag to
`/output/entry.txt`:

> To: Mum. From: The Advent calendar. Dad ate days 12-24 and blamed the dog. I tried. I'm cardboard.

The tag reads as a label first — To Mum, from the Advent calendar —
then turns into a tiny crime report. Dad ate nearly two weeks of
chocolates, framed the dog, and the only witness files its helpless
defence in two deadpan beats: "I tried. I'm cardboard." The familiar
Christmas figures (Santa, reindeer, socks, fruitcake) were left
alone on purpose; the strangeness comes from an ordinary object
confessing what it saw, with every character carrying part of the
story.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same tag on every run. The output is a single
line of UTF-8 text, 98 characters, within the 1–120 character gate,
with no title and no quotation marks around the line.
