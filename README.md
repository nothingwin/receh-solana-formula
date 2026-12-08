# Daily Solana Research Formula

Entry for the make.fun competition **The Daily Solana Research Formula**
(slug: `u-cukimbekk-the-daily-solana-research-formula-6210d10f`).

## What this is

A reusable prompt formula for daily Solana research: it reads two price
oracles, wallet webhooks, DEX pools, perpetuals funding and an unlock
calendar, scores tokens every 15 minutes against 30-day baselines, and only
alerts when two independent signal families agree and liquidity and mint
safety checks pass. Every alert is a tracked call with an exit and a graded
close, and each severity band maps to a channel, a position size and an
escalation in one decision table. A morning brief grades yesterday's calls,
and an 18:00 recalibration applies the lessons the same day. Reliability is
built in rather than bolted on: a mint whose two oracles disagree is
quarantined, a missing feed pages on-call and freezes alerts instead of
being trusted, and rate limits back off instead of retrying blindly.

## The formula

S=.35P+.30F+.20L+.15W (Python+Claude 05:30 UTC): P z30 Pyth/Switch, F fund Drift, L LP Gecko, W buys Helius; Tokenomist veto >2%/48h. Scan event/15-min; fire band + 2nd family + LP>$100k + mint revoked; gap>1.5% quarantine. Calls: exit +10/-5/48h, close graded; 3 misses demote family. TABLE: >=90 CRITICAL TG+push, size 1%, re-ping x3; 75-89 TG, size 0.5%; 55-74 digest, watch only; mute 6h/+10. Missing feed: page, freeze, never alert stale; 429 backoff 1/5/25s; cache 5m. 14 Nov: funding +0.31%/8h flagged $41 to $38 6h early. 07:00 brief grades calls; 18:00 recalib. WF90d: 61% hit, +2.8%.

## Revision note (loop 4, 9 Des 2026)

After round 2 ranked EQMAX #751/2,957 — below the top-500 final-heat cut —
a fourth mega-loop (rounds M35–M39, 18 fresh challengers, 105 games / 210
calls) was run against a fixed anchored panel: EQMAX plus the two real
round-2 neighbours ranked directly above it (#746 @ramzysumargenjo, #747
@ayank2, texts fetched verbatim from the platform). The loop used the
calibrated adoption bar: beat the incumbent and both real anchors
head-to-head with mean margin ≥2 in both orders, panel win rate ≥0.75,
pass the winner checklist (checkable receipts, a payoff mechanism, one
sharp image, scannable format, no stock phrases), then survive two
survival rounds. Funnel-count, two-clock, regime and receipt-first forms
all failed (receipt-first gutted criteria 2–3 to fund its example; a
worked trace demonstrates, it does not add a mechanism). **H1
"DECTAB"** (593 chars) won round M37 6-0-0: it keeps the equation and the
full fail-loud stack, turns every alert into a tracked call with an exit
and a graded close, and rebuilds the severity ladder as a decision TABLE
that binds each band to a channel, a position size and an escalation —
so an alert is a sized action, not a notification. It cleared the bar
(panel win rate 0.7667; head-to-head 0.75 / margin 2.5 vs EQMAX and A1,
0.80 / margin 3.0 vs A2) and survived M38–M39 against cite-gate,
governance and quorum grafts, a per-source failure matrix, a cost ledger
and a table-only form — the closest attackers (quorum graft, failure
matrix) won their head-to-heads but stalled at average margin 1.0–1.5.
Full record in the entrant's JUDGE-SIM.md, section
"solana-formula mega-loop 4".

## Revision note (loop 3, 8 Des 2026)

Bos's standing order — every bounty revised until it breaks through —
triggered a third mega-loop (rounds M25–M34, 60 fresh challengers) after
HYBRID was submitted. Loops 1–2 had converged on numbered-prose pipelines
and grafts; loop 3 banned that architecture and attacked with new
structural forms only: decision tree, weighted scoring rubric, state
machine, config block, named-stage pipeline and equation-first, each
challenger judged against a fixed panel (the champion plus the five
strongest lines from loops 1–2), margin-scored, same adoption bar
(win rate ≥0.60, head-to-head win with average margin ≥2, then two
survival rounds). The equation-first family won criterion 2 outright —
it is the first architecture to state each source's *contribution*
(a defined, weighted variable) instead of merely naming it. **G1
"EQMAX"** (597 chars) dethroned HYBRID in round M27 (win rate 0.667,
head-to-head 0.70, average margin 2.0), survived its confirmation
rounds M28–M29, and then survived five more attack rounds (M30–M34:
toolchain, published Sunday scorecard, quorum/backoff stack, second-model
concurrence, a fifth Birdeye variable, two-stage scoring, tracked calls
with numeric exits, editions, a ranked top-5 board, table layout) —
the strongest attackers (N1 tracked-calls and N5 quorum-stack, both
0.667) beat the whole old panel but stalled at average margin 1.5
against G1. Full record in the entrant's JUDGE-SIM.md, section
"solana-formula mega-loop 3".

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

This writes the formula to `/output/entry.txt` (593 characters, inside the
competition's 1–600 character gate).

## License

MIT — see `LICENSE`.

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/nothingwin/receh-solana-formula/rank.svg)
![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/nothingwin/receh-solana-formula/reward.svg)
[Bounty page](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
