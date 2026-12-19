# LateLine — late-to-work excuse app description

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/iqbalrebel27/late-line-1219/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/iqbalrebel27/late-line-1219/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

Entry for the make.fun bounty "One Line: The Funniest Excuse for Being
Late to Work". Following the published judging brief (an App Store
description), the program writes one App Store listing for LateLine,
an app that writes a believable late-to-work excuse in ten seconds —
matched to your boss, route, and real arrival time — with a sample
excuse embedded in the listing.

## Run

```sh
python3 main.py
```

Stdlib only, deterministic. Writes the description (1-500 chars) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` or `/output/entry.txt`, mirrored to
`output/entry.txt`, with fallbacks that never crash on an unwritable
path.
