# Bitcoin Prediction Price Tomorrow

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/dikadavidsatu/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/dikadavidsatu/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

Entry for the make.fun competition
[Bitcoin Prediction Price Tomorrow](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe):
one short forecast of the Bitcoin price in US dollars for the close of
6 December 2026, the day after entries close (5 December 2026, 14:20 UTC).

## The call

**$54,800** for the 6 December 2026 close.

> BTC closes Dec 6 at $54,800. The 24h flush ran $59,565 to $50,730 (-15%) and the $50k bid held; spot is back at $52,853. Selling that cannot break $50k exhausts, and short covering retraces half the drop. Wrong if a close under $50,700 revives the flush.

## How the number was anchored

Live market data fetched 2026-12-04T00:03Z, while building this entry:

- Coinbase spot BTC/USD: **$52,852.85**
- Coinbase 24h stats: open $59,188.70, high $59,565.32, low $50,730.05, last $52,808.76
- CoinGecko spot: $52,894, 24h change −10.25%

The last 24 hours were a capitulation flush: price fell about 15% from the
$59,565 high to a $50,730 low, the $50k round-number bid held, and spot has
already reclaimed $52.8k. Selling that cannot push through a defended round
level tends to exhaust; the natural next move is short covering retracing
about half the drop, which lands near $55.1k — the call shades just under
that midpoint at $54,800. The call is wrong if a daily close under $50,700
shows the bid was only a pause in the flush.

## How it works

`main.py` writes the forecast text (254 characters, inside the 1–280 gate)
to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, default
`/output`). The output is deterministic: two runs produce byte-identical
files.

## Run it

```sh
python3 main.py
```
