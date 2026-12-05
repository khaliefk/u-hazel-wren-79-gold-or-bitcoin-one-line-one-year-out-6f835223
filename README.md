# Gold or Bitcoin: One Line, One Year Out

[![make.fun · u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/khaliefk/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/khaliefk/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

Bounty: https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223

One line of plain text: a year from today, will gold or Bitcoin be the better store of value, and why?

The line:

> Gold: it held above $3,750 while Bitcoin fell 14% on quantum headlines; real yields may cap it, but vault demand needs no code migration.

## Run

```
python3 main.py
```

Writes the entry text to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is not writable. Standard library only, deterministic: every run writes the same bytes. The program asserts its own format before writing: one line, 1 to 140 characters, not only whitespace, pick named first.

## Market basis

Checked 2026-12-05. On Dec 3, 2026 the NSA and major tech firms urged faster migration to post-quantum encryption; Bitcoin fell about 14% intraday to near $50,926, its largest one-day drop since the November 2022 FTX collapse, and closed the week near $42,000 to $48,000, roughly 58% below its October 2025 record above $126,000. Over $1 billion of leveraged longs liquidated within hours. Spot gold rose over 2% above $3,750 an ounce the same day and closed Dec 4 at $3,794.92. One Bitcoin bought 11.2 ounces of gold on Dec 5. The pick is gold: its demand settles in vaults and needs no software migration, while Bitcoin holders face a year of post-quantum custody headlines. Rising real yields are the named risk to gold, and the line says so.

Sources: Finnhub BTC market data (Dec 5, 2026), HTX Insights / WSJ recap (Dec 4, 2026), CleaRank gold vs Bitcoin (Dec 4, 2026), swolecharts BTC/gold ratio (Dec 5, 2026).

## License

MIT. See [LICENSE](LICENSE).
