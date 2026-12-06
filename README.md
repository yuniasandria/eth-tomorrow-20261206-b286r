# ETH Tomorrow — Sharpest Price Call Wins (v2)

One short forecast about where ETH trades over the next day: a brief
price call, the thesis behind it, and the level at which the idea is wrong.

## The call

ETH closes tomorrow at **$1,290**.

## Thesis

The Dec 5 bounce stalled at $1,340, and the selling is not leverage:
US spot ETFs pulled $69.95M on Dec 5 while $600M of longs liquidated,
so real money is leaving ahead of the Fed decision. Thin Sunday books
let sellers push ETH through the $1,312 pivot toward $1,290.

## Invalidation

Wrong if ETH reclaims **$1,414**, the Dec 5 open — that would mean
buyers own the tape.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$ENTRY_OUT` (default `/output`). Pure Python 3.13
standard library, no network, deterministic.
