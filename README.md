[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/buffer-go/sol-tomorrow-roy/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/buffer-go/sol-tomorrow-roy/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

# SOL Tomorrow: The Sharpest One-Line Call

Entry for the [SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4) bounty on make.fun.

`main.py` writes one sentence — an exact SOL/USD price call for tomorrow plus its single catalyst (147/160 chars) — to `/output/entry.txt`:

> SOL closes at $63.20 tomorrow as the dip buyers who absorbed the Dec 5 flush to $54 keep bidding the $60 base and squeeze shorts stacked above $62.

Basis (live, 10 Dec ~15:40 WIB): SOL ~$60.01, 24h −0.55%, 7-day range $53.95–$69.76, flushed to $54 on 5 Dec and consolidating on the $60 base. The call points up: the same buyers who caught the flush are still bidding the base, and the shorts piled above $62 get forced to cover. This is the upside angle — distinct from Roy's 9 Dec "SOL Lowest $58.14" entry, which called the downside.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
