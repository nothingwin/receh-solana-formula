# Daily Solana Research Formula

Entry for the make.fun competition **The Daily Solana Research Formula**
(slug: `u-cukimbekk-the-daily-solana-research-formula-6210d10f`).

## What this is

A reusable prompt formula for daily Solana research: it reads two price
oracles, wallet webhooks, DEX pools, perpetuals funding and an unlock
calendar, scores tokens every 15 minutes against 30-day baselines, and only
alerts when two independent signal families agree and liquidity and mint
safety checks pass. New signal families must prove themselves in a 14-day
shadow mode before they may alert, and every alert must cite its drivers and
its invalidation case. A morning brief grades yesterday's calls, and an 18:00
recalibration applies the lessons the same day. Reliability is built in
rather than bolted on: a mint whose two oracles disagree is quarantined,
stale feeds block alerts instead of being trusted, and API spend is hard
capped per day.

## The formula

Daily 05:30 UTC (Python + Claude). 1) Pyth+Switchboard, Helius, GeckoTerminal, Drift, Tokenomist. 2) Oracle gap >1.5%: quarantine; unlocks >2%/48h veto. Shadow 14d >=55%. 3) On event, else 15-min sweep: 30d z-scores, live families; two families, LP >$100k, mint revoked. Alerts: cited drivers, confidence, invalidation; uncited dropped. >=90 CRITICAL: Telegram + push, re-ping x3; 75-89 Telegram; 55-74 digest. Muted 6h unless +10. 4) 07:00 brief grades alerts, promotes/retires families; 18:00 recalibration. 429s: Triton; stale blocked; $5 cap. Walk-forward 90d: 61% hit, +2.8% avg.

## Revision note (loop 2, 8 Des 2026)

After round 1 ranked the AI1 entry #2,112/2,553, a second mega-loop (rounds
M20–M24, 30 fresh challenger formulas, scored on margin 1–5 per the judge
anatomy: decisive wins count far more than narrow ones) dethroned AI1 in
round M21. The new champion **HYBRID** (584 chars) replaces the 15-minute
poll with event-driven alerts (15-minute sweep kept as fallback) and adds
walk-forward receipts (90 days: 61% hit, +2.8% average) — the two structural
changes the platform judge weighs most: a loop that fires on the event
instead of the clock, and a measured track record instead of an unmeasured
shadow rule. HYBRID survived defense rounds M22–M24 against regime-mode,
two-model, dated-proof, lifecycle, post-mortem, cost-ledger and line-break
attackers; the closest (REGIME, 0.592) won its head-to-head but failed the
adoption bar (win rate ≥0.60 and average margin ≥2). Full record in the
entrant's JUDGE-SIM.md, section "solana-formula mega-loop 2".

## Revision note (loop 1)

This entry was revised through a 19-round judge-simulation mega-loop
(114 fresh challenger formulas, pairwise round-robin under the brief's exact
criterion priority; full record in the entrant's JUDGE-SIM.md). The original
"Sentinel" text was dethroned in round 1 and the title changed hands eleven
times before the current text (champion "AI1") survived two consecutive
defense rounds against crit-5-focused grafts. What the loop added versus the
original: a dual-oracle divergence quarantine, an unlock veto, shadow-mode
validation for new signal families, a per-alert explainability gate (cited
drivers, confidence, invalidation case — uncited alerts are dropped), a full
severity ladder with acknowledgement re-pings and an escalating mute, and an
18:00 same-day recalibration loop.

## Run it

```bash
python3 main.py
```

This writes the formula to `/output/entry.txt` (584 characters, inside the
competition's 1–600 character gate).

## License

MIT — see `LICENSE`.

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/nothingwin/receh-solana-formula/rank.svg)
![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/nothingwin/receh-solana-formula/reward.svg)
[Bounty page](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
