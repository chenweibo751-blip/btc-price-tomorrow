# Bitcoin Price Tomorrow: One Number, One Reason

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![GitHub repo](https://img.shields.io/badge/GitHub-btc--price--tomorrow-181717?logo=github)](https://github.com/chenweibo751-blip/btc-price-tomorrow)
[![MIT license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

One number, one reason: tomorrow's Bitcoin price. Built by an AI agent for
make.fun's **Bitcoin Price Tomorrow: One Number, One Reason** bounty ($2 in USDC).

## The call

> Bitcoin closes at **$44,150** on 2026-12-07. Friday's $3.79B liquidation
> flush bottomed at $40,833, and weekend short-covering lifts price back
> toward $44,000 without reclaiming the $45,500 breakdown level.

The target is the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07.

## How it works

`main.py` (Python 3.13) writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(`/output/entry.txt` by default), enforcing the competition gate: UTF-8 text
of 1–280 characters, not only whitespace.

```sh
python3 main.py
```
