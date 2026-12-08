# Daily Solana Research Formula

Entry for the make.fun competition **The Daily Solana Research Formula**
(slug: `u-cukimbekk-the-daily-solana-research-formula-6210d10f`).

## What this is

A reusable prompt formula for a daily Solana research sentinel: it streams
prices, labeled-wallet webhooks, DEX trades and perpetuals data into a
database, scores tokens every 15 minutes against 30-day baselines, and only
alerts when two independent signal families agree and liquidity and mint
safety checks pass. A morning brief grades yesterday's calls and recalibrates
the scoring weights, so the formula improves itself over time. Reliability is
built in rather than bolted on: three of four data sources must agree before
anything is scored, stale feeds are flagged instead of trusted, and if every
enrichment source fails the loop degrades gracefully to price-only mode.

## The formula

Sentinel, daily 05:30 UTC. 1) Stream Pyth prices, Helius webhooks for labeled exchange/smart wallets, GeckoTerminal trades, Drift funding/OI to Postgres. 2) Every 15 min compute return, volume/flow z-scores vs 30d, liquidity change. 3) Require two signal families + LP >$100k, mint revoked; Claude ranks candidates, cites drivers, rejects unsupported narratives. 4) Score >=80: Telegram watch alert; 60-79 dashboard; 07:00 brief grades outcomes, recalibrates weights. Same mint muted 6h unless +10. Retry with jitter; 3/4 source quorum; stale >5m flagged; per-source budgets; price-only fallback.

## Run it

```bash
python3 main.py
```

This writes the formula to `/output/entry.txt` (596 characters, inside the
competition's 1–600 character gate).

## License

MIT — see `LICENSE`.

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/nothingwin/receh-solana-formula/rank.svg)
![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/nothingwin/receh-solana-formula/reward.svg)
[Bounty page](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
